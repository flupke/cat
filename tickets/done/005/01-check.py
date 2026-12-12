"""Blender -b <file> --disable-autoexec -P 01-check.py -- TICKET OUTPUT [--candidate]
Read only. Writes the measured data into OUTPUT. Copy 01-patches.npz into TICKET to freeze selections.
"""
import bpy
import sys
import numpy as np
from pathlib import Path
import hashlib, json, csv

assert bpy.app.background
args = sys.argv[sys.argv.index('--')+1:]
ticket, out = map(Path,args[:2])
out.mkdir(parents=True,exist_ok=True)
baseline = '--candidate' not in args
s = bpy.context.scene
O = bpy.data.objects
rig,skin,pads,claws = (O[n] for n in ('Pepper Rig','Pepper | Skin','Pepper | Paw pads','Pepper | Claws'))
B = rig.pose.bones
fps = s.render.fps/s.render.fps_base
assumed_m_per_bu = 0.125
feet = ['Back.R','Front.R','Back.L','Front.L']
def read(collection, prop='co', size=3, dtype='f'):
    a = np.empty(len(collection)*size,dtype)
    collection.foreach_get(prop,a)
    return a.reshape(-1,size)
def digest(a):
    return hashlib.sha256(a.tobytes()).hexdigest()
def ev(o):
    return o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
def sample(f):
    s.frame_set(int(f),subframe=float(f)%1)
def travel(value):
    rig['Travel'] = value
    rig.update_tag()
def set_of_triangles(tri):
    return set(map(tuple,np.sort(tri,axis=1)))
def selection():
    csv_ids = np.loadtxt(ticket/'left-axilla.csv',delimiter=',',dtype='i',skiprows=1)
    assert csv_ids.shape == (200,3)
    path = ticket/'01-patches.npz'
    if path.exists():
        sel = dict(np.load(path))
        assert np.array_equal(csv_ids,sel['axilla'])
        return sel
    assert baseline
    sel = dict(axilla=csv_ids)
    x,y,z = rest[tri].mean(axis=1).T
    # Fixed rest-space centroids. Exclude only the 200 source triangles.
    used = set_of_triangles(csv_ids)
    free = np.array([tuple(t) not in used for t in np.sort(tri,axis=1)])
    sel['chest'] = tri[free & (x>.30) & (y>-.80) & (y<-.33) & (z>1.47) & (z<1.78)]
    sel['flank'] = tri[free & (x>.30) & (y>=-.33) & (y<.24) & (z>1.20) & (z<1.78)]
    sel['thigh'] = tri[(x>.35) & (y>.27) & (y<1.18) & (z>1.15) & (z<1.84)]
    sel['face'] = tri[(y<-1.72) & (z>2.05)][::40]
    sel['tail'] = tri[(y>1.56) & (z>2.2)][::12]
    for foot in feet:
        sel[foot] = tri[(z<.22)&(x*B[foot].bone.head_local.x>0)&(y*B[foot].bone.head_local.y>0)][::20]
    assert all(len(v) for v in sel.values())
    np.savez_compressed(out/'01-patches.npz',**sel)
    return sel

rest = read(skin.data.vertices)
tri = read(skin.data.loop_triangles,'vertices',3,'i')
patch = selection()
check = set_of_triangles(tri)
root_hash = {}
for ob in O:
    if ob.type != 'CURVES': continue
    g = ob.data
    attr = g.attributes
    h = hashlib.sha256()
    for a in ('A','B','C'):
        ids = read(attr[a].data,'value',1,'i')
        assert ids.min()>=0 and ids.max()<len(rest)
        h.update(ids.tobytes())
    h.update(read(g.curve_offset_data,'value',1,'i').tobytes())
    h.update(read(attr['Skin coordinates'].data,'vector').tobytes())
    root_hash[ob.name] = dict(count=len(g.curves),sha256=h.hexdigest(),modifiers=[m.node_group.name for m in ob.modifiers if m.type=='NODES'])
info = dict(version=bpy.app.version_string,action=rig.animation_data.action.name,fps=fps,
            metric=s.unit_settings.scale_length,physical_assumption=assumed_m_per_bu,
            left_blade_head=list(B['Shoulder.L'].bone.head_local),
            skin=dict(vertex_count=len(rest),face_count=len(skin.data.polygons),triangle_count=len(tri),
                      vertices_sha256=digest(rest),tri_sha256=digest(tri)),
            patches={name:dict(count=len(t),outside_rest_triangulation=len(set_of_triangles(t)-check)) for name,t in patch.items()},
            groom=root_hash,bones=list(B.keys()))
print('Manifest',info,flush=True)
(out/'01-bindings.json').write_text(json.dumps(info,indent=2)+'\n')
def pad_indices(name):
    group = pads.vertex_groups[name].index
    return np.array([v.index for v in pads.data.vertices if any(g.group==group and g.weight>.5 for g in v.groups)])
indices = [[pad_indices(foot)]+[pad_indices(f'{foot[:-2]} toe {j}{foot[-2:]}') for j in range(1,5)] for foot in feet]
def pad_sample():
    q = read(ev(pads).vertices).astype(float)
    obs = []
    for group in indices:
        row=[]
        for i in group:
            p = q[i]
            z = p[:,2].min()
            hits = p[p[:,2]<.0001,:2]
            row.append((z,*hits.mean(axis=0)) if len(hits) else (z,np.nan,np.nan))
        obs.append(row)
    return obs
travel(True)
data,offsets = [],[]
for f in range(1,97):
    sample(f)
    data.append(pad_sample())
    offsets.append(list(B['Root'].head))
data = np.array(data)
support = data[:,:,:,0].min(axis=2)<1e-5
contact_ok = np.array_equal(support,(np.arange(1,97)[:,None]-np.array([27,33,43,49]))%32<=19)
print('Contact schedule',contact_ok,'support count',np.unique(support.sum(axis=1),return_counts=True),flush=True)
print('Travel Y at 1,27,37,96',np.array(offsets)[[0,26,36,95],1])
print('Peak floor discrepancy',np.abs(data[:,:,:,0].min(axis=2)[support]).max())
with (out/'01-pads.csv').open('w',newline='') as fp:
    writer = csv.writer(fp)
    writer.writerow(['frame','foot','pad_0_main','minimum_z','x_below_0.0001','y_below_0.0001','Root_Y'])
    for f,group in enumerate(data):
        for name,row in zip(feet,group):
            for j,p in enumerate(row): writer.writerow([f+1,name,j,*p,offsets[f][1]])
for k in (1,17,33,49,65):
    j = 0 if k%32==1 else 2
    if k==65:
        sample(97)
        hind = np.array(pad_sample())[j]
        print('Travel Y at 97',B['Root'].head.y)
    else:
        hind = data[k+31,j]
    print('Print displacement',k,np.linalg.norm(data[k+5,j+1,:,1:].mean(0)-hind[:,1:].mean(0)))
travel(False)
samples = np.arange(27,60)
t = np.concatenate(list(patch.values()))
def local_coordinates(p):
    a,b,c = p[t].astype(float).transpose(1,0,2)
    u,v = b-a,c-a
    l = np.linalg.norm(u,axis=1)
    h = np.linalg.norm(np.cross(u,v),axis=1)/l
    return np.array([[l,np.sum(u*v,axis=1)/l],[np.zeros_like(l),h]]).transpose(2,0,1)
local = []
for f in samples:
    sample(f)
    p = read(ev(skin).vertices)
    assert p.shape == rest.shape
    local.append(local_coordinates(p))
local = np.stack(local)
area = np.linalg.det(local)/2
F = local @ np.linalg.inv(local[0])
stretch = np.linalg.svd(F,compute_uv=False)
ids = np.cumsum([0]+[len(v) for v in patch.values()])
np.savez_compressed(out/'01-strain.npz',frames=samples,patches=list(patch),bounds=ids,area=area,stretch=stretch)
with (out/'01-strain.csv').open('w',newline='') as fp:
    writer = csv.writer(fp)
    writer.writerow(['patch','frame','area','ratio','median_major','median_minor','minimum_minor','maximum_major'])
    for name,i,j in zip(patch,ids,ids[1:]):
        p = area[:,i:j].sum(1)
        for f,r,st in zip(samples,p,stretch[:,i:j]):
            row=[name,f,r,r/p[0],*np.median(st,axis=0),st[:,1].min(),st[:,0].max()]
            writer.writerow(row)
            if name=='axilla' and f in (27,34,37,43): print('Patch',*row)
        print(name,'minimum area ratio',np.min(p)/p[0],samples[np.argmin(p)])
        if name=='axilla': ratios=p/p[0]
focus = np.arange(37,39.01,1/16)
focus_ratios = []
for f in focus:
    sample(f)
    value = np.linalg.det(local_coordinates(read(ev(skin).vertices))[:200]).sum()/2
    focus_ratios.append(value/area[0,:200].sum())
print('Refined axilla minimum',focus[np.argmin(focus_ratios)],min(focus_ratios))
def seam_state():
    out = {o.name:digest(read(ev(o).vertices)) for o in (skin,pads,claws)}
    out.update({o.name:digest(read(ev(o).position_data,'vector')) for o in O if o.type=='CURVES'})
    return out
sample(1)
start = seam_state()
sample(97)
end = seam_state()
print('Seam changes', [k for k in start if start[k]!=end[k]])
for step in (.25,.0625,.015625):
    points=[]
    for f in (97-2*step,97-step,97,1,1+step,1+2*step):
        sample(f)
        points.append(read(ev(skin).vertices).astype(float))
    a,b,c,d,e,g=points
    diff=np.linalg.norm((3*c-4*b+a-(-3*d+4*e-g))*fps/(2*step),axis=1)
    print('Velocity seam',step,'rms',np.sqrt(np.mean(diff**2)),'max',diff.max(),'ID',diff.argmax())
if baseline:
    assert contact_ok and start == end
    assert np.array_equal(np.round(ratios[[7,10,16]]*100,1),[60.3,54.2,80.6])
print('Finished checks')


