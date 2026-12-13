import os
import pathlib
import time
from math import cos, pi, sin

import bpy
from mathutils import Vector

D = bpy.data
s = bpy.context.scene
assert bpy.app.background
base = pathlib.Path(os.environ["PEPPER_WORK"])
scale = int(os.environ["PEPPER_HEIGHT"]) / 1080
perf = time.time()
prefs = bpy.context.preferences.addons["cycles"].preferences
gpu_type = os.environ["PEPPER_DEVICE"]
if gpu_type != "CPU":
    prefs.compute_device_type = gpu_type
    prefs.refresh_devices()
for gpu in prefs.devices:
    gpu.use = gpu.type == gpu_type
if gpu_type != "CPU" and not any(o.use for o in prefs.devices):
    raise RuntimeError("No " + gpu_type + " device available")
s.render.engine = "CYCLES"
c = s.cycles
c.device = "CPU" if gpu_type == "CPU" else "GPU"
c.samples = 160
c.use_adaptive_sampling = True
c.adaptive_min_samples = 32
c.adaptive_threshold = 0.006
c.use_denoising = True
c.max_bounces = 10
c.diffuse_bounces = 4
c.glossy_bounces = 5
c.seed = 983
c.use_animated_seed = False
r = s.render
r.use_persistent_data = True
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGB"
r.image_settings.color_depth = "8"
r.image_settings.compression = 8
r.use_sequencer = r.use_compositing = False
r.resolution_percentage = 100
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
s.view_settings.exposure = 0
for ob in s.objects:
    if ob.type in ("LIGHT", "FONT") or ob.name == "Studio sweep":
        ob.hide_render = True
s.timeline_markers.clear()


def obj(name, data):
    ob = D.objects.new(name, data)
    s.collection.objects.link(ob)
    return ob


def aim(o, pt):
    o.rotation_euler = (Vector(pt) - o.location).to_track_quat("-Z", "Y").to_euler()


def lamp(name, loc, at, color, w, size, sy=None):
    light = D.lights.new(name, "AREA")
    light.energy = w
    light.size = size
    light.color = color
    if sy:
        light.shape = "RECTANGLE"
        light.size_y = sy
    ob = obj(name, light)
    ob.location = loc
    aim(ob, at)
    return ob


s.world = D.worlds.new("Night")
s.world.color = (0.055, 0.084, 0.11)
cam = obj("Cinema", D.cameras.new("Cinema"))
s.camera = cam


def camera(d, at, scale, lens=0, ap=0):
    cam.data.type = "PERSP" if lens else "ORTHO"
    cam.data.ortho_scale = scale
    cam.data.lens = lens or 65
    dist = scale * lens / 36 if lens else 13
    cam.location = Vector(at) + Vector(d).normalized() * dist
    aim(cam, at)
    cam.data.dof.use_dof = ap > 0
    if ap:
        cam.data.dof.focus_distance = dist
        cam.data.dof.aperture_fstop = ap


def material(name, color, rough=0.44, metal=0.0):
    m = D.materials.new(name)
    sh = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    sh.inputs["Base Color"].default_value = (*color, 1)
    sh.inputs["Roughness"].default_value = rough
    sh.inputs["Metallic"].default_value = metal
    return m


def floor():
    me = D.meshes.new("Dais")
    rings = (
        [(18, 0)]
        + [(25 + 7 * sin(i * pi / 64), 7 - 7 * cos(i * pi / 64)) for i in range(33)]
        + [(32, 40)]
    )
    n = 128
    me.from_pydata(
        [
            (u * cos(i * 2 * pi / n), u * sin(i * 2 * pi / n), z)
            for u, z in rings
            for i in range(n)
        ],
        [],
        [tuple(range(n))]
        + [
            (k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i)
            for k in range(len(rings) - 1)
            for i in range(n)
        ],
    )
    for p in me.polygons:
        if p.index:
            p.flip()
        p.use_smooth = bool(p.index)
    me.update()
    me.materials.append(material("Ink", (0.035, 0.082, 0.095), 0.39, 0.24))
    return obj("Stage", me)


def render(folder, i, w=1920, h=1080):
    dest = base / "frames" / folder / f"{i:04d}.png"
    dest.parent.mkdir(parents=True, exist_ok=True)
    r.filepath = str(dest)
    r.resolution_x = round(w * scale)
    r.resolution_y = round(h * scale)
    bpy.ops.render.render(write_still=True)
    print("FRAME", folder, i, round(time.time() - perf, 1), flush=True)


def ease(t):
    return t * t * (3 - 2 * t)
