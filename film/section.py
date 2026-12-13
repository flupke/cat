import numpy as np
from studio import (
    D,
    base,
    cam,
    camera,
    cos,
    ease,
    floor,
    lamp,
    material,
    obj,
    pi,
    render,
    s,
    sin,
)

s.view_settings.exposure = -0.56
whole = "Pepper Rig" in D.objects
if not whole:
    for o in s.objects:
        if o != cam:
            o.hide_render = True
z = dict(np.load(base / "layers.npz"))
if not whole:
    floor()
    lamp("Key", (3, -3.5, 4.7), (0, -0.3, 1.3), (1, 0.81, 0.65), 390, 2.1, 3.8)
    lamp("Cool rim", (-2.2, -1, 3.3), (0, 0, 1.3), (0.19, 0.7, 1), 430, 2, 1.7)
    lamp("Edge", (0.6, 3, 4), (0, 0, 1.3), (1, 0.48, 0.2), 560, 1, 3)
    lamp("Front", (5, 2, 0.8), (0, 0, 1.3), (0.66, 0.8, 1), 240, 2.9)
    lamp("Top", (0, -1, 6), (0, 0, 1.2), (0.85, 0.96, 1), 190, 3)


def resin(name, col, rough=0.39, metal=0.12, grain=0.12):
    m = material(name, col, rough, metal)
    nt = m.node_tree
    nd = nt.nodes
    sh = next(n for n in nd if n.type == "BSDF_PRINCIPLED")
    noise = nd.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 135
    noise.inputs["Detail"].default_value = 3
    bump = nd.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = grain
    bump.inputs["Distance"].default_value = 0.002
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs[0], sh.inputs["Normal"])
    return m


bone = resin("Porcelain", (0.96, 0.75, 0.46), 0.32, 0.19)
blade = resin("Scapula", (0.97, 0.51, 0.09), 0.34, 0.34)
rib = resin("Rib cage", (0.33, 0.216, 0.13), 0.44, 0.28)
tendon = resin("Tendon", (0.91, 0.814, 0.74))
fascia = resin("Fascia", (0.027, 0.42, 0.42), 0.34, 0.29)
fat = resin("Fat", (0.98, 0.44, 0.078), 0.34, 0.08)
wall = resin("Edge", (0.99, 0.69, 0.32))
skin = resin("Skin", (0.115, 0.19, 0.28), 0.48, 0.06)
marked = resin("Patch", (1, 0.35, 0.006), 0.33, 0.16)
colors = [
    (0.68, 0.056, 0.028),
    (0.29, 0.016, 0.034),
    (0.69, 0.115, 0.07),
    (0.39, 0.035, 0.025),
    (0.62, 0.085, 0.043),
    (0.55, 0.021, 0.022),
    (0.42, 0.098, 0.065),
    (0.7, 0.19, 0.082),
]
palette = [resin("Muscle", col, 0.35, 0.05, 0.22) for col in colors]


def mesh(name, vs, faces, m, sm=True):
    me = D.meshes.new(name)
    me.from_pydata(np.asarray(vs).tolist(), [], np.asarray(faces).tolist())
    me.update()
    me.materials.append(m)
    if sm:
        me.polygons.foreach_set("use_smooth", np.ones(len(faces), bool))
    return obj(name, me)


anatomy = []
for k in z["rigids"]:
    ob = mesh(
        k,
        z[k][0],
        z[k + "-tri"],
        rib if k == "ribs" else blade if k == "blade.L" else bone,
    )
    anatomy.append((ob, k, False))
for j, k in enumerate(z["muscles"]):
    tri = z[k + "-tri"]
    ob = mesh(k, z[k][0], tri, palette[j % len(palette)])
    me = ob.data
    me.materials.append(tendon)
    me.polygons.foreach_set(
        "material_index", np.all(z[k + "-tendon"][tri], axis=1).astype("i")
    )
    anatomy.append((ob, k, True))
tri = z["faces"].astype(int)
skinmesh = mesh("Outer layer", z["skin"][0], tri, skin)
skinmesh.data.materials.append(marked)
patch = {tuple(sorted(v)) for v in z["patch"]}
selected = np.array([tuple(sorted(v)) in patch for v in tri], dtype="i")
assert selected.sum() == 200
skinmesh.data.polygons.foreach_set("material_index", selected)


def update(ob, x):
    ob.data.vertices.foreach_set("co", np.ascontiguousarray(x, dtype="f").ravel())
    ob.data.update()


def move(i, show):
    for ob, k, is_muscle in anatomy:
        ob.hide_render = show == "S" or (show == "B" and is_muscle)
        if not ob.hide_render:
            update(ob, z[k][i])
    skinmesh.hide_render = show != "S"
    if show == "S":
        update(skinmesh, z["skin"][i])


parts = []


def piece(k, x, t, m, smooth=True):
    used, ids = np.unique(t, return_inverse=True)
    ob = mesh(k, x[used], ids.reshape(t.shape), m, smooth)
    parts.append(ob)


def clear():
    for ob in parts:
        data = ob.data
        D.objects.remove(ob, do_unlink=True)
        D.meshes.remove(data)
    parts.clear()


def section(i, level, limit, depth, mat):
    # Clip the moving triangular shell at a plane and interpolate both walls on the same edges.
    _, y, h = z["outer"][i].T
    # Trim the jagged interface to the head and tail, outside the marked fold.
    border = np.maximum.reduce(
        [
            0.42 * (h - 1.6) - 1.04 - y - 1.6 * np.maximum(0, 1.16 - h),
            h - 2.405,
            y - 1.35 - 1.4 * np.maximum(0, 1.45 - h),
        ]
    )
    level = np.maximum(level, limit + border)
    inside = level < limit
    mask = inside[tri]
    faces = tri[mask.all(1)]
    boundary = tri[mask.any(1) & ~mask.all(1)]
    if not len(faces):
        return
    u = z["inner"][i]
    v = z["outer"][i]
    surface = u + depth * (v - u)
    if not len(boundary):
        piece("membrane", surface, faces, mat)
        return
    n = len(u)
    pairs = []
    idx = {}
    add = []
    seam = []
    for face in boundary:
        row = []
        e = []
        for a, b in zip(face, [face[1], face[2], face[0]]):
            if inside[a]:
                row.append(a)
            if inside[a] != inside[b]:
                key = (min(a, b), max(a, b))
                if key not in idx:
                    idx[key] = len(pairs)
                    pairs.append(key)
                e.append(idx[key])
                row.append(n + e[-1])
        add.append(row[:3])
        if len(row) > 3:
            add.append([row[0], row[2], row[3]])
        seam.append(e)
    a, b = np.array(pairs).T
    t = ((limit - level[a]) / (level[b] - level[a]))[:, None]

    def lerp(A):
        return A[a] + t * (A[b] - A[a])

    edge = lerp(surface)
    piece("membrane", np.vstack((surface, edge)), np.vstack((faces, add)), mat)
    if depth > 0:
        m = len(pairs)
        p, q = np.array(seam).T
        if depth < 1:
            piece(
                "section",
                np.vstack((edge, lerp(u))),
                np.column_stack((p, q, q + m, p + m)),
                wall,
                False,
            )


def pose(k, i):
    clear()
    t = i / 127
    if k in ("bones", "muscles", "surface"):
        move(i, {"bones": "B", "muscles": "M", "surface": "S"}[k])
        camera((1, -0.28 + 0.5 * ease(t), 0.13), (0, -0.05, 1.5), 4.98, 69)
    elif k == "peel":
        move(i, "M")
        x, y, h = z["outer"][i].T
        level = h + 0.19 * y + 0.10 * x
        limit = 3.48 - 3.68 * ease(t)
        section(i, level, limit, 0, fascia)
        section(i, level, limit - 0.41, 0.91, fat)
        section(i, level, limit - 0.85, 1, skin)
        camera(
            (1, -0.32 + 0.8 * t, 0.155 + 0.34 * sin(pi * t)),
            (0, -0.05, 1.52),
            5.17 - 0.52 * sin(pi * t),
            68,
        )
    elif k == "macro":
        move(i, "M")
        x, y, h = z["outer"][i].T
        level = h + 0.22 * y + 0.12 * x
        limit = 1.69 + 0.06 * cos(2 * pi * t)
        section(i, level, limit, 0, fascia)
        section(i, level, limit - 0.19, 0.9, fat)
        section(i, level, limit - 0.38, 1, skin)
        camera(
            (1, 0.66 - 0.81 * ease(t), 0.38 - 0.2 * t),
            (0, -0.43, 1.65),
            2.40 + 0.1 * cos(2 * pi * t),
            83,
            8,
        )
    elif k == "window":
        move(i, "M")
        x, y, h = z["outer"][i].T
        level = x - 0.58 * (y + 0.17) + 0.18 * (h - 1.4)
        limit = 0.73 - 0.75 * ease(t)
        section(i, level, limit, 0, fascia)
        section(i, level, limit - 0.14, 0.89, fat)
        section(i, level, limit - 0.28, 1, skin)
        camera((1, -0.38 + 0.73 * ease(t), 0.20), (0, -0.04, 1.49), 4.74, 78)
    elif k in ("blade", "flex", "shell"):
        move(i, {"blade": "B", "flex": "M", "shell": "S"}[k])
        camera((1, 0, 0), (0, -0.48, 1.52), 1.85)
        render("slice" + k, i, 1080, 1080)
        return
    else:
        raise ValueError(k)
    render("slice" + k, i)
