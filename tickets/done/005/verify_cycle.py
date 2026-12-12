import bpy,numpy as np,sys,json
assert bpy.app.background
if '--draft' in sys.argv:
    from pathlib import Path
    t=bpy.data.texts.new('Tissue / cycle.py')
    t.from_string(Path('renders/005/07c/cycle.py').read_text())
lib=bpy.data.texts['Tissue / library.py'].as_module()
ex=lib.load("bake_example")
cycle=lib.load("cycle")
s=bpy.context.scene
rig=bpy.data.objects['Pepper Rig']
for o in bpy.data.objects:
    if o.type=='CURVES':o.hide_viewport=True
spec=ex.example()
spec['frames']=np.arange(1.,97.01,.25)
spec['modules'].append('cycle')
c=ex.bake.control(spec)
if '--saved' not in sys.argv:
    ex.bake.rebuild(spec)
    assert cycle.repeat(spec)
assert ex.bake.manifest(spec)['period']==96
assert cycle.repeat(spec)
assert not cycle.repeat(dict(spec,frames=[33.5,36.5]))
try: cycle.closed([[1.1],[1.11]])
except ValueError:pass
else:raise AssertionError
a=ex.bake.read_inputs(spec)
values=ex.solve(a['frames'],{n:a['bone:'+n] for n in spec['bones']},ex.bake._settings(spec),spec['inputs'])
def sample(f):
    s.frame_set(int(f),subframe=f%1)
    p=spec['target'].evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices
    return np.array([v.co[:] for v in p])
for travel in [False,True]:
    rig['Travel']=travel
    rig.update_tag()
    peak=(0.,0.)
    for f in [1.,360.,193.,96.875,97.,97.125,120.25,242.,289.625,148.5,192.9375,193.0625,259.25,209.875,33.]:
        u=sample(f)
        assert c['Valid']==1,(f,c['Valid'])
        j=(f-1)%96*4
        p=int(j)
        ref=values[p]+(j-p)*(values[p+1]-values[p])+np.array(rig.pose.bones['Root'].head)
        err=np.linalg.norm(u-ref,axis=1).max()
        peak=max(peak,(float(err),f))
        print(f,travel,err)
        assert err<5e-6
    print('peak',travel,peak,flush=True)
fc=next(fc for fc in rig.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if 'Front.L' in fc.data_path and fc.data_path.endswith('location') and fc.array_index==0)
v=fc.keyframe_points[34].co.y
for val,valid in [(v+.008,0.),(v,1.)]:
    fc.keyframe_points[34].co.y=val
    fc.update()
    rig.animation_data.action.update_tag()
    sample(360.)
    print('Edit at 35, playback at 360',val,c['Valid'])
    assert c['Valid']==valid
print('PASS')
