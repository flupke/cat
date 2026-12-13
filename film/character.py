from studio import D, Vector, camera, cos, ease, floor, lamp, render, s, sin

rig = D.objects["Pepper Rig"]
rig["Travel"] = False
rig.update_tag()
ctrl = D.objects.get("Tissue | Body")
floor()
lamp("Softbox", (3.8, -5.7, 6), (0, -1, 1.65), (1, 0.81, 0.62), 720, 3.8, 2.4)
lamp("Jade", (-3, 1, 4.2), (0, 0, 1.9), (0.25, 0.78, 1), 1050, 1.4, 4.8)
lamp("Apricot", (1.2, 3.4, 5.5), (0, 0, 1.6), (1, 0.48, 0.21), 1100, 2.9, 1.3)
lamp("Bounce", (-2.2, -4, 2.5), (0, -1, 1.8), (0.55, 0.74, 1), 150, 2.5)
lamp("Paw light", (3, -1.7, 1), (0, 0, 0.4), (0.76, 0.94, 1), 160, 2.7, 0.45)
lamp("Overhead", (-0.4, 0.1, 7), (0, 0, 0), (0.66, 0.88, 1), 410, 3.1)
lamp("Silk", (5.6, 1, 2.8), (0, 0, 1.3), (0.77, 0.85, 1), 420, 4.2, 3.8)
lamp("Foot", (-3, -0.6, 1.8), (0, 0, 0.4), (1, 0.7, 0.52), 180, 2.2, 1.4)


def frame(f):
    s.frame_set(int(f), subframe=f % 1)
    if ctrl:
        assert ctrl["Valid"] == 1, f


def do(shot, i):
    if shot == "hero":
        t = ease(i / 95)
        frame(1 + i)
        a = -0.42 + 1.57 * t
        camera(
            (sin(a), -cos(a), 0.04 + 0.23 * t),
            (0, -0.8 + 0.8 * t, 1.95),
            8.98 - 0.5 * t,
            62,
        )
    elif shot == "profile":
        frame(27 + i)
        camera((1, 0, 0.04), (0, 0, 1.99), 7.75)
    elif shot == "face":
        frame(1 + i / 2)
        t = ease(i / 63)
        camera(
            (0.62 - 0.87 * t, -1, 0.012 + 0.085 * t),
            (0, -2.14, 2.42),
            2.52 + 1.78 * t,
            78,
            4,
        )
    elif shot == "toes":
        frame(33 + i / 4)
        t = ease(i / 95)
        d = Vector((-0.9, -0.6 + 0.27 * t, 0.16 + 0.12 * t)).normalized()
        aimpoint = rig.pose.bones["Front.R"].head.copy()
        aimpoint.y -= 0.13
        aimpoint.z = 0.30 + 0.08 * ease(max(0, (i - 74) / 21))
        camera(d, aimpoint, 1.53, 78, 5)
    elif shot in ("hip", "fold"):
        frame(27 + i)
        if shot == "fold":
            camera((1, -0.12, -0.03), (0, -0.65, 1.4), 1.85)
        else:
            camera((1, 0.22, 0.11), (0, 1.01, 1.60), 2.14)
    elif shot == "out":
        frame(32 + i)
        t = ease(i / 63)
        camera(
            (-0.9 + 0.76 * t, -1, 0.17 - 0.22 * t), (0, -0.7, 1.93), 8.9 - 0.5 * t, 72
        )
    else:
        raise ValueError(shot)
    if shot in ("fold", "hip"):
        render(shot if ctrl else "before" + shot, i, 1120, 1056)
    else:
        render(shot, i)
