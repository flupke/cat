"""Blender background audit of the accepted deep samples, no blend writes."""

import os
from pathlib import Path

import bpy
import numpy as np

assert bpy.app.background
d = Path(os.environ["PEPPER_WORK"])
lib = bpy.data.texts["Tissue / library.py"].as_module()
S = lib.load("body")
spec = S.specification()
P = S.bake.read_inputs(spec)
D = S.job.outputs(spec)
regions = S.regions()
C = S.junction.BodyColumns(spec["target"], regions)
sl = slice(104, 233)
frames = D["frame"][sl]
assert np.array_equal(frames, np.arange(27.0, 59.01, 0.25))
ids = P["input:column_ids"]
tri = P["input:column_faces"]
patch = np.loadtxt(
    "tickets/done/005/left-axilla.csv", delimiter=",", dtype=int, skiprows=1
)


def local(patch):
    order = ids.argsort()
    ix = order[np.searchsorted(ids[order], patch)]
    assert np.array_equal(ids[ix], patch)
    return ix


ix = local(patch)
outer = D["outer"][sl].astype(float)
data = {
    "frame": frames,
    "skin": outer,
    "outer": outer,
    "inner": D["inner"][sl],
    "faces": tri,
    "ids": ids,
    "patch": ix,
    "act": P["input:activation"][sl],
}
X = D["positions"][sl]
names = []
for region, groups in zip(regions, C.groups):
    for g, (name, count, t) in zip(region.B, groups):
        names.append(name)
        tendon = np.zeros(count, bool)
        tendon[g.tets[g.tendon].ravel()] = 1
        data[name + "-tendon"] = tendon
        print(len(names) - 1, name, count, tendon.sum(), flush=True)
for j, f in enumerate(frames):
    plates = [P["bone:" + k][104 + j] for k in S.PARTS]
    R = C.geometry(
        plates, [{"positions": x} for x in np.split(X[j], P["input:node_cuts"])]
    )
    for name, (v, t) in R.items():
        data.setdefault(name, []).append(v)
        data[name + "-tri"] = t
for name in R:
    data[name] = np.stack(data[name])
data["muscles"] = names
data["rigids"] = [k for k in R if k not in names]
print(
    data["rigids"], data["act"].shape, outer.min((0, 1)), outer.max((0, 1)), flush=True
)
centroid = outer[:, ix.ravel()].mean(1)


def distance(x):
    return np.linalg.norm(x, axis=-1)


tracked = np.stack(
    [
        S.junction.bones.apply(
            P["bone:armL"][round((f - 1) * 4), 1]
            @ np.linalg.inv(P["bone:armL"][104, 1]),
            centroid[0],
        )
        for f in frames
    ]
)
data["blade-change"] = distance(centroid - tracked)
data["blade-prediction"] = tracked
data["track"] = centroid
print("Blade slip in mm", data["blade-change"].max() * 125)
np.savez(d / "layers.tmp.npz", **data)
(d / "layers.tmp.npz").replace(d / "layers.npz")
