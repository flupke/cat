"""005.01 sampling example for a reopened Blender file in background mode."""
import bpy
import numpy as np
from mathutils import Matrix

METRES_PER_UNIT = 0.125
FPS = 24
scene = bpy.context.scene
rig = bpy.data.objects["Pepper Rig"]
skin = bpy.data.objects["Pepper | Skin"]
assert bpy.app.background
assert scene.render.fps / scene.render.fps_base == FPS
assert rig.matrix_world == skin.matrix_world == Matrix.Identity(4)
def sample(frame,travel):
    rig["Travel"] = travel
    rig.update_tag()
    scene.frame_set(int(frame),subframe=frame % 1)
    deps = bpy.context.evaluated_depsgraph_get()
    mesh = skin.evaluated_get(deps).data
    v = np.empty(3*len(mesh.vertices),np.float32)
    mesh.vertices.foreach_get("co", v)
    matrices = {b.name: b.matrix @ b.bone.matrix_local.inverted() for b in rig.pose.bones}
    return (frame - 1)/FPS, matrices, v.reshape(-1,3)
for f in [1,27,34,37.75,43,59,97]:
    t,local,p = sample(f,False)
    _,world,q = sample(f,True)
    # This file implements Travel on Root. Apply only to solver output computed with Travel off.
    travel = world["Root"] @ local["Root"].inverted()
    assert travel.to_3x3() == Matrix.Identity(3)
    rig_error = max(np.abs(np.array(world[b])-np.array(travel@local[b])).max() for b in local)
    skin_error = np.linalg.norm(q-p-np.array(travel.translation),axis=1).max()
    print(f,t,tuple(travel.translation),rig_error,skin_error)

