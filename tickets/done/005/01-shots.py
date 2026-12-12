"""Blender background only. Supply -- output_directory [frames ...]. 0 means neutral."""
from pathlib import Path
import bpy, sys, json
from mathutils import Vector

assert bpy.app.background
args = sys.argv[sys.argv.index('--')+1:]
out = Path(args[0]).resolve()
out.mkdir(exist_ok=True, parents=True)
frames = sorted(map(int,args[1:]),key=lambda f:f or 1000) or [*range(27,60),0]
scene = bpy.context.scene
rig = bpy.data.objects['Pepper Rig']
rig['Travel'] = False
rig.update_tag()
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'OPTIX'
prefs.refresh_devices()
for d in prefs.devices: d.use = d.type == 'OPTIX'
assert any(d.use for d in prefs.devices)
scene.render.engine = 'CYCLES'
c = scene.cycles
c.device = 'GPU'
c.use_denoising = True
c.samples = 48
c.max_bounces = 5
c.use_adaptive_sampling = True
c.adaptive_threshold = .012
c.adaptive_min_samples = 12
c.seed = 5729
c.use_animated_seed = False
r = scene.render
r.use_persistent_data = True
r.resolution_percentage = 100
r.resolution_x, r.resolution_y = 1920,1080
r.image_settings.file_format = 'PNG'
r.image_settings.color_mode = 'RGB'
r.image_settings.color_depth = '8'
r.image_settings.compression = 15
r.use_sequencer = r.use_compositing = False
scene.view_settings.exposure = 0.7
cam = bpy.data.objects.new('005 | matched', bpy.data.cameras.new('005 | matched'))
scene.collection.objects.link(cam)
scene.camera = cam
cam.data.type = 'ORTHO'
views = dict(left=(12,0,0), right=(-12,0,0), front=(0,-12,0))
for sign in (-1,1):
    light = bpy.data.lights.new('005 | side fill', 'AREA')
    light.energy, light.size = 320, 2.8
    ob = bpy.data.objects.new(light.name,light)
    scene.collection.objects.link(ob)
    ob.location = (sign*3.1,1.9,2.1)
    ob.rotation_euler = (Vector((0,-.3,1.5))-ob.location).to_track_quat('-Z','Y').to_euler()
for f in frames:
    if not f:
        rig.animation_data_clear()
        for b in rig.pose.bones:
            b.matrix_basis.identity()
            if 'Load' in b: b['Load'] = 0.
        rig.update_tag()
    scene.frame_set(f or 81)
    lights = {o.name:dict(matrix=[list(v) for v in o.matrix_world],color=list(o.data.color),energy=o.data.energy,
                           size=o.data.size,size_y=o.data.size_y,shape=o.data.shape)
              for o in scene.objects if o.type=='LIGHT' and not o.hide_render}
    (out/f'lights-{f:02}.json').write_text(json.dumps(lights,indent=2))
    for layer in (['bare','coat'] if f%2 else ['coat','bare']):
        for o in scene.objects:
            if o.type=='CURVES': o.hide_render = layer == 'bare'
        for name,d in views.items():
            dest=out/f'{name}-{layer}-{f:02}.png'
            if dest.exists(): continue
            cam.location = Vector((0,0.10,1.44)) + Vector(d)
            cam.rotation_euler = (-Vector(d)).to_track_quat('-Z','Y').to_euler()
            cam.data.ortho_scale = 4.0 if name!='front' else 3.86
            r.filepath = str(dest)
            bpy.ops.render.render(write_still=True)

