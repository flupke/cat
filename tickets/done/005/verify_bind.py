"""Blender background audit for the 005.11 saved fixture. No scene save.
Run with --disable-autoexec. Add -- --full for every key and midpoint.
"""
from pathlib import Path
import bpy,sys,numpy as np,hashlib,json
from mathutils.bvhtree import BVHTree
assert bpy.app.background
folder=Path(__file__).resolve().parent
reference=folder if (folder/'01-bindings.json').exists() else folder.parent/'01'
baseline=json.loads((reference/'01-bindings.json').read_text())
patches=dict(np.load(reference/'01-patches.npz'))
lib=bpy.data.texts['Tissue / library.py'].as_module()
bind=lib.load('bind')
bake=bind.bake
read=bind.read
body=bpy.data.objects['Pepper | Skin']
rig=bpy.data.objects['Pepper Rig']
scene=bpy.context.scene
handle=dict(name='Left shoulder',settings={})
control=bake.control(handle)
group=bpy.data.node_groups[control['Active']]
samples=bpy.data.objects[json.loads(group['assets'])[1]]
stored=bake.read_inputs(handle)
ids=stored['ids']
weights=stored['weights']
core=stored['input:bind.core']
seam=stored['input:bind.seam']
rest=stored['input:bind.rest']
frames=stored['frames']
def sha(a):return hashlib.sha256(a.tobytes()).hexdigest()
def norm(a):return np.linalg.norm(a,axis=-1)
def ev(o):return o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
def playing(value):
    control['Playback']=float(value)
    control.update_tag()
    bpy.context.view_layer.update()
    assert abs(control['Valid']-int(value))<1e-5
def pose(f):
    scene.frame_set(int(f),subframe=float(f)%1)
    assert control['Valid']>.5,(f,control['Status'])
def geometry():
    p=read(ev(body).vertices)
    assert p.shape==neutral.shape
    return p
def expected_driver():
    values=read(ev(samples).vertices)
    return values+np.array(rig.pose.bones['Root'].head)
def quiet():
    playing(False)
    old=geometry()
    playing(True)
    return old
def check(old,p):
    expected=old.copy()
    expected[ids]+=weights[:,None]*(expected_driver()-old[ids])
    error=norm(expected-p)
    assert error.max()<3e-6,error.max()
    assert np.array_equal(old[~interior],p[~interior])
    return error.max()
def seam_crossings(x):
    # Test the original groom triangles. Include all their direct neighbours.
    tree=BVHTree.FromPolygons(x.tolist(),faces.tolist(),all_triangles=True)
    pairs=np.asarray(tree.overlap(tree),int).reshape(-1,2)
    a,b=pairs[pairs[:,0]<pairs[:,1]].T
    return int(np.sum((active[a]|active[b])&(faces[a,:,None]!=faces[b,None,:]).all((1,2))))
def memberships():
    bindings={}
    for name,i in baseline['groom'].items():
        ob=bpy.data.objects[name]
        data=ob.data
        a=data.attributes
        records=[read(a[k].data,'value',1,'i') for k in ('A','B','C')]
        offsets=read(data.curve_offset_data,'value',1,'i')
        uv=read(a['Skin coordinates'].data,'vector')
        h=hashlib.sha256()
        for v in [*records,offsets,uv]:h.update(v.tobytes())
        assert len(data.curves)==i['count'] and h.hexdigest()==i['sha256']
        assert [m.node_group.name for m in ob.modifiers if m.type=='NODES']==i['modifiers']
        r=offsets.ravel()[:-1]
        bindings[name]=(ob,r,np.column_stack(records),uv[r])
        print('BIND',name,len(r),h.hexdigest(),flush=True)
    return bindings
def roots(x,label):
    error=[]
    for name,(ob,idx,tri,uv) in groom.items():
        a,b,c=x[tri].transpose(1,0,2)
        n=np.cross(b-a,c-a)
        n/=np.maximum(norm(n)[:,None],1e-12)
        expected=a+uv[:,0:1]*(b-a)+uv[:,1:2]*(c-a)+uv[:,2:3]*n
        real=read(ev(ob).points,'position')[idx]
        err=norm(real-expected)
        assert err.max()<3e-6,(name,err.max())
        error.append(err.max())
    print('ROOT',label,np.array(error),flush=True)

neutral=read(body.data.vertices)
faces=read(body.data.loop_triangles,'vertices',3,'i')
assert sha(neutral)==baseline['skin']['vertices_sha256'] and sha(faces)==baseline['skin']['tri_sha256']
interior=np.zeros(len(neutral),bool)
interior[ids[weights>0]]=True
active=interior[faces].any(1)
assert np.isin(patches['axilla'],ids[core]).all()
for k in ('face','tail','Front.L','Front.R','Back.L','Back.R'):
    assert not interior[patches[k]].any()
print('MAPPING',len(ids),core.sum(),seam.sum(),'groom triangles',len(faces),flush=True)
groom=memberships()
def isolate():
    rig['Travel']=False
    rig.update_tag()
    pose(37.)
    block=body.data.shape_keys.key_blocks['Infraspinatus.L']
    driver=next(fc for fc in body.data.shape_keys.animation_data.drivers if fc.data_path==block.path_from_id('value'))
    driver.mute=True
    poses=[]
    for value in (0.,1.):
        block.value=value
        body.data.shape_keys.update_tag()
        bpy.context.view_layer.update()
        old=quiet()
        x=geometry()
        check(old,x)
        roots(x,'legacy '+str(value))
        assert not seam_crossings(x)
        poses.append((old,x))
    a=norm(poses[1][0][ids]-poses[0][0][ids])
    b=norm(poses[1][1][ids]-poses[0][1][ids])
    print('LEGACY',a[core].max(),b[core].max(),b[seam].max(),'error',abs(b-(1-weights)*a).max(),flush=True)
    assert a[core].max()>.01 and b[core].max()<1e-6 and b[seam].max()>1e-5
    k=samples.data.shape_keys.key_blocks[int(np.flatnonzero(frames==37.)[0])]
    before=read(k.data)
    shift=np.exp(-np.sum(((rest-[.54,-.74,1.58])/[.26,.32,.28])**2,axis=1))*.026
    edited=before.copy()
    edited[:,0]+=shift
    k.data.foreach_set('co',edited.ravel())
    samples.data.shape_keys.update_tag()
    bpy.context.view_layer.update()
    x=geometry()
    old=quiet()
    assert norm(old-poses[1][0]).max()<2e-6
    check(old,x)
    roots(x,'tissue lift')
    assert not seam_crossings(x)
    a=norm(x[ids]-poses[1][1][ids])
    print('SOLVED',a[core].max(),a[seam].max(),'error',abs(a-shift*weights).max(),flush=True)
    assert abs(a-shift*weights).max()<2e-6
    k.data.foreach_set('co',before.ravel())
    samples.data.shape_keys.update_tag()
    driver.mute=False
    scene.frame_set(38)

def verify():
    isolate()
    worst=0.
    controls=[]
    for travel in (True,False):
        rig['Travel']=travel
        rig.update_tag()
        for f in (27.,49.,37.,38.125,59.,31.875):
            pose(f)
            old=quiet()
            p=geometry()
            worst=max(worst,check(old,p))
            roots(p,('Travel ' if travel else 'Local ')+str(f))
            assert not seam_crossings(p)
            if not travel and f in (27.,49.):controls.append(p)
    print('TRANSFER max BU',worst,flush=True)
    for k in ('face','tail','Front.L','Front.R','Back.L','Back.R'):
        moved=norm(controls[0][patches[k]]-controls[1][patches[k]]).max()
        print('LEGACY motion',k,moved,flush=True)
        assert moved>1e-4
    if '--full' in sys.argv:
        for name,(ob,*_) in groom.items():ob.hide_set(True)
        times=np.sort(np.r_[frames,.5*(frames[:-1]+frames[1:])])
        for f in times:
            pose(f)
            p=geometry()
            error=norm(p[ids[core]]-expected_driver()[core]).max()
            n=seam_crossings(p)
            if f%1==0:print('FRAME',f,n,error,flush=True)
            assert not n and error<3e-6,(f,n,error)
        print('FULL',len(times),'samples',flush=True)
    print('PASS 005.11',flush=True)

if __name__=='__main__':verify()
