"""Run in a background Blender process with scripts disabled. Never writes a blend file."""
import bpy,sys,time,json
import numpy as np
from pathlib import Path
if '--draft' in sys.argv:
    d=Path(__file__).parent
    for ob in bpy.context.scene.objects:
        if ob.type=='CURVES': ob.hide_viewport=True
    for mod in ['library','bake','bake_example']:
        path=(d.parent if mod=='library' else d)/(mod+'.py')
        txt=bpy.data.texts.get('Tissue / '+mod+'.py') or bpy.data.texts.new('Tissue / '+mod+'.py')
        txt.clear()
        txt.write(path.read_text())
assert bpy.app.background
ns={}
exec(bpy.data.texts['Tissue / library.py'].as_string(),ns)
example=ns['load']('bake_example')
bake=example.bake
spec=example.example()
c=bake.control(spec)
r=bpy.data.objects['Pepper Rig']
s=bpy.context.scene
o=spec['target']
if '--draft' in sys.argv:
    bake.rebuild(spec)
info=bake.manifest(spec)
assert info
print('meta',info,flush=True)
def groundtruth(f,travel):
    a=bake.read_inputs(spec)
    p=example.solve(a['frames'],{n:a['bone:'+n] for n in spec['bones']},bake._settings(spec),spec['inputs'])
    j=np.searchsorted(a['frames'],f)
    if f!=a['frames'][j]:
        w=(f-a['frames'][j-1])/(a['frames'][j]-a['frames'][j-1])
        q=(1-w)*p[j-1]+w*p[j]
    else: q=p[j]
    return q+(np.array(r.pose.bones['Root'].head) if travel else 0)
def current(valid=True):
    dg=bpy.context.evaluated_depsgraph_get()
    xyz=np.array([v.co[:] for v in o.evaluated_get(dg).data.vertices])
    if c['Valid']!=float(valid):
        ref=bpy.data.objects[bpy.data.node_groups[c['Active']]['reference']]
        print('unexpected',[(k,v) for k,v in ref.items() if k.startswith('check_') and v<.5][:20])
    assert c['Valid']==float(valid), (s.frame_current,c['Valid'],valid)
    if not valid:
        np.testing.assert_allclose(xyz,spec['inputs']['rest'],atol=1e-6)
    return xyz
def sample(f,valid=True):
    s.frame_set(int(f),subframe=f%1)
    return current(valid)
def check():
    for travel in [False,True]:
        r['Travel']=travel
        r.update_tag()
        errors=[]
        for f in [27,38,38.125,57.5,31.25,28.75,50,59,27,42.375]:
            xyz=sample(f)
            errors.append(np.max(np.abs(xyz-groundtruth(f,travel))))
        print('jump max error',travel,max(errors),flush=True)
        assert max(errors)<2e-6
    r['Travel']=False
    r.update_tag()
    sample(60,False)
    return sample(35)
old=check()
# Ensure current-frame comparisons detect unkeyed transform changes independent of earlier keys.
from mathutils import Matrix
for field in ('location','rotation'):
    b=r.pose.bones['Wrist.L']
    original=b.matrix_basis.copy()
    initial_pose=np.array(b.matrix)
    if field=='location': b.location.x+=.1
    else: b.matrix_basis=original@Matrix.Rotation(.1,4,'X')
    r.update_tag()
    bpy.context.view_layer.update()
    print(field,b.rotation_mode,np.max(abs(initial_pose-np.array(b.matrix))),flush=True)
    current(False)
    b.matrix_basis=original
    r.update_tag()
    bpy.context.view_layer.update()
    current()
    print('current pose rejected',field,flush=True)
action=r.animation_data.action
fc=next(fc for fc in action.layers[0].strips[0].channelbags[0].fcurves if 'Front.L' in fc.data_path and fc.data_path.endswith('location') and fc.array_index==0)
p=fc.keyframe_points[34]
before=p.co.y
def edit(y):
    fc.keyframe_points[34].co.y=y
    fc.update()
    print('key',y,fc.keyframe_points[34].co.y,bake._action(r),flush=True)
    action.update_tag()
edit(before+.024)
sample(54.25,False)
sample(35,False)
print('earlier key rejected',flush=True)
edit(before)
np.testing.assert_equal(sample(35),old)
assert bake.rebuild(spec)['digest']==info['digest']
edit(before+.024)
changed=bake.rebuild(spec)
assert changed['digest']!=info['digest']
new=sample(35)
print('pose difference',np.max(abs(new-old)),flush=True)
assert np.max(abs(new-old))>.005
assert c['Pressure']==.04
c['Pressure']=.08
c.update_tag()
sample(35,False)
rebuilt=bake.rebuild(spec)
third=sample(35)
assert abs(np.max(abs(third-new))-.04)<1e-6
print('material difference',np.max(abs(third-new)),flush=True)
assert len([g for g in bpy.data.node_groups if g.name.startswith('Bake Strip ')])==2
assert len([g for g in bpy.data.objects if g.name.startswith('Bake Strip ')])==6
try:
    bake.rebuild(dict(spec,solve=lambda *a: np.array([np.nan])),force=True)
except ValueError as ex:
    print('retained after failure', c['Status'],flush=True)
    assert rebuilt['digest'][:12] in c['Status']
else: raise AssertionError('Expected failure')
np.testing.assert_equal(sample(35),third)
assert bake.restore(spec)['digest']==changed['digest']
np.testing.assert_equal(sample(35),new)
print('restored previous valid result',flush=True)
bad=[(x.name,fc.data_path) for x in [*bpy.data.objects,*bpy.data.node_groups] if x.animation_data for fc in x.animation_data.drivers if not fc.driver.is_valid]
assert not bad,bad
print('PASS',flush=True)

