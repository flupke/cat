from character import frame
from section import clear, fascia, fat, move, section, z
from studio import D, c, camera, ease, lamp, render, s

s.view_settings.exposure = -0.08
c.transparent_max_bounces = 64
# Remove both the strands and their support on the camera side of the cut.
values = []


def mask(tree, hair):
    new = tree.nodes.new
    link = tree.links.new
    pos = new("GeometryNodeInputPosition" if hair else "ShaderNodeNewGeometry").outputs[
        "Position"
    ]

    def plane(direction, limit):
        dot = new("ShaderNodeVectorMath")
        dot.operation = "DOT_PRODUCT"
        link(pos, dot.inputs[0])
        dot.inputs[1].default_value = direction
        return op("GREATER_THAN", dot.outputs["Value"], limit)

    def op(key, a, b):
        f = new("ShaderNodeMath")
        f.operation = key
        link(a, f.inputs[0])
        if isinstance(b, (float, int)):
            f.inputs[1].default_value = b
        else:
            link(b, f.inputs[1])
        return f.outputs[0]

    val = new("ShaderNodeValue").outputs[0]
    values.append(val)
    keep = plane((1, 0, 0), 0.04)
    for normal, limit in [
        ((0, 1, -0.38), -1.715),
        ((0, -1, 0), val),
        ((0, 0, -1), -2.27),
        ((0, 0, 1), 0.93),
    ]:
        keep = op("MULTIPLY", keep, plane(normal, limit))
    if hair:
        delete = new("GeometryNodeDeleteGeometry")
        delete.domain = "CURVE"
        link(keep, delete.inputs["Selection"])
        link(new("NodeGroupInput").outputs["Geometry"], delete.inputs["Geometry"])
        link(delete.outputs["Geometry"], new("NodeGroupOutput").inputs["Geometry"])
        return
    out = next(
        n for n in tree.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output
    )
    original = out.inputs["Surface"].links[0].from_socket
    mix = new("ShaderNodeMixShader")
    link(keep, mix.inputs[0])
    link(original, mix.inputs[1])
    link(new("ShaderNodeBsdfTransparent").outputs[0], mix.inputs[2])
    link(mix.outputs[0], out.inputs["Surface"])


for mat in D.objects["Pepper | Skin"].data.materials:
    mask(mat.node_tree, False)
group = D.node_groups.new("Cut coat", "GeometryNodeTree")
for io in ["INPUT", "OUTPUT"]:
    group.interface.new_socket(
        name="Geometry", in_out=io, socket_type="NodeSocketGeometry"
    )
mask(group, True)
for ob in s.objects:
    if ob.type == "CURVES":
        mod = ob.modifiers.new("Cut coat", "NODES")
        mod.node_group = group
lamp("Window", (3, 0.2, 1.9), (0, 0, 1.6), (1, 0.8, 0.93), 105, 1.5)


def pose(k, i):
    clear()
    t = ease(i / 63)
    j = i * 2
    frame(27 + j / 4)
    move(j, "M")
    end = -1.52 + 2.86 * min(1, t * 1.35)
    for v in values:
        v.default_value = -end
    x, y, h = z["outer"][j].T
    import numpy as np

    distance = np.minimum.reduce(
        [x - 0.04, y - 0.38 * h + 1.715, end - y, h - 0.93, 2.27 - h]
    )
    if end > -1.26:
        # Narrow cut edges expose the connective envelope inside the coat.
        section(j, distance, 0.14, 0, fascia)
        section(j, distance, 0.068, 0.8, fat)
    camera((1, -0.15 + 0.4 * t, 0.085), (0, 0.03, 1.94), 7.78 - 0.19 * t, 82)
    render(k, i)
