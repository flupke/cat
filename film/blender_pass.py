"""One read-only Blender process per set of cameras."""

import sys
from pathlib import Path

import bpy

assert bpy.app.background
sys.path.insert(0, str(Path(__file__).parent))
kind, *shots = sys.argv[sys.argv.index("--") + 1 :]
if kind == "export":
    import runpy

    runpy.run_module("anatomy")
elif kind == "section":
    from section import pose as draw
elif kind == "reveal":
    from reveal import pose as draw
else:
    from character import do as draw
for shot in shots:
    name, indices = shot.split("=")
    for i in map(int, indices.split(",")):
        draw(name, i)
