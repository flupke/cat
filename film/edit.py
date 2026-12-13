"""Compose the 16:9 master. All design coordinates are in 1080p units."""

import csv
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PAPER = "#fff4db"
MINT = "#75e6cd"
GOLD = "#ffb572"
INK = "#07171b"
GRAY = "#b0c5c6"
LINE = "#284549"


@lru_cache(None)
def font(style, size):
    family, detail = {
        "title": ("Noto Serif Display", "Bold Italic"),
        "body": ("Noto Sans", "Regular"),
        "strong": ("Noto Sans", "Bold"),
        "mono": ("Inconsolata", "Bold"),
    }[style]
    path = subprocess.check_output(
        ["fc-match", "-f", "%{file}", f"{family}:style={detail}"], text=True
    )
    return ImageFont.truetype(path, size)


def ratios(name):
    with open(Path("tickets/done/005") / name) as f:
        return {
            int(float(r["frame"])): float(r["ratio"])
            for r in csv.DictReader(f)
            if r["patch"] == "axilla"
            and float(r["frame"]).is_integer()
            and r.get("source", "18") == "18"
        }


def smooth(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


class Film:
    def __init__(self, work, height):
        self.frame = lru_cache(6)(self.frame)
        self.work = work
        self.scale = height / 1080
        self.size = (height * 16 // 9, height)
        self.stats = [ratios("01-strain.csv"), ratios("18-strain.csv")]
        if (work / "layers.npz").exists():
            with np.load(work / "layers.npz") as z:
                self.data = {
                    k: z[k]
                    for k in ["act", "track", "blade-change", "blade-prediction"]
                }

    def u(self, x):
        return round(x * self.scale)

    def txt(self, x, y, label, size=36, color=PAPER, style="body", anchor="lm"):
        loc = (self.u(x), self.u(y))
        f = font(style, self.u(size))
        x0, y0, x1, y1 = self.pen.textbbox(loc, label, font=f, anchor=anchor)
        if x0 < 0 or y0 < 0 or x1 > self.size[0] or y1 > self.size[1]:
            raise ValueError(f"Text outside frame: {label}")
        self.pen.text(loc, label, font=f, anchor=anchor, fill=color)

    def line(self, x, y, u, v, col=LINE, width=2):
        self.pen.line(
            tuple(self.u(t) for t in (x, y, u, v)),
            fill=col,
            width=max(1, self.u(width)),
        )

    def dot(self, x, y, color, r=8):
        self.pen.ellipse(
            tuple(self.u(t) for t in (x - r, y - r, x + r, y + r)), fill=color
        )

    def chart(self, values, i, x, y, w, h):
        pts = [
            (self.u(x + j * w / (len(values) - 1)), self.u(y + h * (1 - v)))
            for j, v in enumerate(values)
        ]
        self.pen.line(pts, LINE, max(1, self.u(4)), joint="curve")
        if i:
            self.pen.line(pts[: i + 1], MINT, max(1, self.u(5)), joint="curve")
        px, py = pts[i]
        self.dot(px / self.scale, py / self.scale, MINT)

    def frame(self, shot, i):
        with Image.open(self.work / f"frames/{shot}/{i:04d}.png") as im:
            return im.convert("RGB")

    def place(self, image, x=0, y=0, w=1920, h=1080):
        dims = self.u(w), self.u(h)
        if image.size != dims:
            image = image.resize(dims, Image.Resampling.LANCZOS)
        self.canvas.paste(image, (self.u(x), self.u(y)))

    def top(self, title, detail):
        self.txt(74, 70, title, 52, PAPER, "title")
        self.txt(1840, 72, detail, 32, MINT, "mono", "rm")
        self.line(76, 132, 1844, 132)

    def shade(self, depth=260, top=False):
        a = Image.linear_gradient("L").resize((self.size[0], self.u(depth)))
        if top:
            a = a.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        self.canvas.paste(
            INK,
            (
                0,
                0 if top else self.size[1] - a.height,
                a.width,
                a.height if top else self.size[1],
            ),
            a,
        )

    def draw(self, n, refs):
        self.canvas = Image.new("RGB", self.size, INK)
        self.pen = ImageDraw.Draw(self.canvas)
        imgs = [self.frame(*ref) for ref in refs]
        im = imgs[0]
        _, i = refs[0]
        txt = self.txt
        if n < 96:
            self.place(im)
            if n < 12:
                self.canvas = Image.blend(
                    Image.new("RGB", self.size, INK), self.canvas, smooth(n / 12)
                )
        elif n < 160:
            self.place(im, 716, 165, 1250, 703)
            txt(82, 181, "A   B L E N D E R   S T U D Y", 30, GOLD, "mono")
            txt(76, 388, "Inside", 146, PAPER, "title")
            txt(70, 570, "Pepper", 176, PAPER, "title")
            self.line(80, 752, 80 + int(550 * smooth((n - 96) / 16)), 752, MINT, 4)
            txt(80, 850, "One stride in 32 frames", 48)
            txt(80, 951, "MOTION    /    CONTACT    /    TISSUE", 29, GRAY, "mono")
        elif n < 288:
            self.top("Who carries the weight?", "STROLL     /     ¼ SPEED")
            self.place(im, 0, 180, 1280, 720)
            txt(1330, 237, "PAWS ON THE FLOOR", 28, GRAY, "mono")
            starts = (0, 6, 16, 22)
            active = [(i - j) % 32 < 19 for j in starts]
            txt(1320, 336, str(sum(active)) + " of 4", 96, PAPER, "title")
            for j, label in enumerate(
                ["Right hind", "Right front", "Left hind", "Left front"]
            ):
                y = 470 + j * 99
                txt(
                    1330,
                    y,
                    label,
                    32,
                    PAPER if active[j] else GRAY,
                    "strong" if active[j] else "body",
                )
                for p in range(32):
                    x = 1330 + p * 16
                    col = (
                        (MINT if active[j] else "#437b71")
                        if (p - starts[j]) % 32 < 19
                        else LINE
                    )
                    self.line(x, y + 41, x + 12, y + 41, col, 14)
                x = 1336 + i * 16
                self.line(x, y + 21, x, y + 61, GOLD, 4)
            txt(
                76,
                984,
                "The hind paw lands first. The front follows six frames later.",
                40,
            )
            txt(1840, 986, f"FRAME  {27 + i:02d}", 31, GOLD, "mono", "rm")
        elif n < 384:
            self.place(im)
            self.shade(412, True)
            txt(76, 77, "Watch the toes release", 62, PAPER, "title")
            txt(78, 158, "The outer toes lift first. The middle pair hold on.", 38)
            txt(1840, 78, "RIGHT FRONT    /    ¼ SPEED", 30, MINT, "mono", "rm")
        elif n < 448:
            self.place(im)
        elif n < 576:
            self.place(im)
            self.shade(190, True)
            txt(68, 76, "Under the coat", 52, PAPER, "title")
            txt(1850, 78, "25 RIGID SUPPORTS", 30, GOLD, "mono", "rm")
            self.shade(160)
            txt(68, 1010, "The gold shoulder blade glides over the ribs.", 38)
        elif n < 704:
            self.top(
                "Muscles pull through tendons",
                "40 MUSCLE GROUPS    /    TENDONS IN WHITE",
            )
            self.place(im, 0, 177, 1280, 720)
            txt(1325, 238, "Estimated activation", 41, PAPER, "strong")
            for j, (key, label) in enumerate(
                [(0, "Long triceps"), (4, "Serratus"), (29, "Quadriceps")]
            ):
                y = 355 + 187 * j
                txt(1325, y, label, 33)
                txt(1836, y, f"{self.data['act'][i, key]:.2f}", 33, MINT, "mono", "rm")
                self.chart(self.data["act"][:, key], i, 1327, y + 20, 506, 105)
            txt(
                76,
                983,
                "The rig sets the pose. The muscles press against each other.",
                37,
            )
            txt(1840, 983, "LEFT SIDE   /   0 TO 1", 28, GRAY, "mono", "rm")
        elif n < 1088:
            self.place(im)
            if n < 832:
                self.shade(190)
                for x, label, col in [
                    (80, "Skin", "#99bfe8"),
                    (385, "Fat", GOLD),
                    (682, "Fascia", MINT),
                    (1010, "Muscle", "#ff775c"),
                    (1410, "Bone", PAPER),
                ]:
                    self.dot(x, 1011, col, 11)
                    txt(x + 30, 1008, label, 37, PAPER, "strong")
            elif n < 960:
                self.shade(300)
                txt(74, 915, "Inside the shoulder", 64, PAPER, "title")
                txt(
                    76,
                    1000,
                    "Teal fascia bridges the muscles. A thin layer of fat cushions the skin.",
                    37,
                )
            else:
                self.shade(198, True)
                txt(74, 79, "A moving cross section", 57, PAPER, "title")
                txt(1840, 82, "SHOULDER TO HIP    /    ¼ SPEED", 31, MINT, "mono", "rm")
        elif n < 1216:
            self.top("Follow one patch of skin", "200 TRIANGLES    /    LEFT SHOULDER")

            def xy(p):
                return (
                    (0.5 + (p[1] + 0.48) / 1.85) * 592,
                    (0.5 - (p[2] - 1.52) / 1.85) * 592,
                )

            dx, dy = xy(self.data["track"][i])
            for j, a in enumerate(imgs):
                x = 52 + 612 * j
                self.place(a, x, 175, 592, 592)
                if j == 0:
                    u, v = xy(self.data["blade-prediction"][i])
                    self.line(x + u, 175 + v, x + dx, 175 + dy, PAPER, 4)
                    self.dot(x + u, 175 + v, MINT, 11)
                self.dot(x + dx, 175 + dy, GOLD, 9)
                txt(
                    x + 296,
                    829,
                    ["Blade", "Triceps", "Skin"][j],
                    41,
                    PAPER,
                    "strong",
                    "mm",
                )
            self.line(76, 897, 1840, 897)
            txt(76, 979, "The orange patch moves relative to the blade.", 41)
            txt(
                1840,
                976,
                "%.1f mm" % (125 * self.data["blade-change"][i]),
                65,
                GOLD,
                "mono",
                "rm",
            )
        elif n < 1408:
            f = 27 + i
            self.top(
                "How much area survives the fold?", f"FRAME  {f}    /    RELATIVE TO 27"
            )
            for k, col in enumerate((GOLD, MINT)):
                x = 80 + 895 * k
                a = imgs[k]
                self.place(
                    a.crop(tuple(self.u(v) for v in (0, 145, 1120, 899))),
                    x,
                    164,
                    865,
                    582,
                )
                txt(x, 813, ["Original", "Sliding skin"][k], 42, PAPER, "strong")
                value = self.stats[k][f]
                txt(x + 865, 813, f"{100 * value:.1f}%", 65, col, "mono", "rm")
                self.line(x, 897, x + 865, 897, LINE, 16)
                self.line(x, 897, x + 570 * value, 897, col, 16)
                self.line(x + 570, 875, x + 570, 919, PAPER, 3)
            txt(80, 989, "We count the hidden triangles inside the crease, too.", 38)
            txt(1840, 989, "WHITE MARK  /  100%", 29, GRAY, "mono", "rm")
        elif n < 1536:
            self.top("Where the thigh meets the flank", "LEFT HIP    /    ¼ SPEED")
            for k, a in enumerate(imgs):
                x = 80 + 895 * k
                self.place(a, x, 159, 865, 816)
                txt(
                    x,
                    1021,
                    ["Original", "Sliding skin"][k],
                    35,
                    [GOLD, MINT][k],
                    "strong",
                )
        else:
            self.place(im)
            if n >= 1600:
                self.shade(225)
                txt(75, 977, "Pepper", 72, PAPER, "title")
                txt(
                    1840,
                    995,
                    "BLENDER    /    PYTHON    /    CODEX",
                    31,
                    MINT,
                    "mono",
                    "rm",
                )
                self.canvas = Image.blend(
                    self.canvas,
                    Image.new("RGB", self.size, INK),
                    smooth((n - 1645) / 18),
                )
        return self.canvas

    def encode(self, dest, frames, sources, preview):
        music = self.work / "music.wav"
        cmd = [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-s",
            f"{self.size[0]}x{self.size[1]}",
            "-pix_fmt",
            "rgb24",
            "-r",
            "24",
            "-i",
            "-",
            "-i",
            str(music),
            "-vf",
            "scale=out_color_matrix=bt709",
            "-colorspace",
            "bt709",
            "-color_trc",
            "bt709",
            "-color_primaries",
            "bt709",
            "-pix_fmt",
            "yuv420p",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "16",
            "-threads",
            "12",
            "-c:a",
            "aac",
            "-b:a",
            "224k",
            "-movflags",
            "+faststart",
            "-metadata",
            "title=Inside Pepper | One stride in 32 frames",
            str(dest),
        ]
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as p:
            for i in frames:
                p.stdin.write(self.draw(i, sources(i)).tobytes())
            p.stdin.close()
            if p.wait():
                raise RuntimeError("Film encoding failed")
        if preview:
            self.draw(425, sources(425)).save(
                dest.with_name(dest.stem + "-cutaway.png"), optimize=True
            )
            select = "+".join(
                f"between(n,{a},{b})"
                for a, b in [
                    (96, 143),
                    (384, 447),
                    (755, 787),
                    (851, 880),
                    (1550, 1587),
                ]
            )
            graph = f"[0:v]select='{select}',setpts=N/24/TB,fps=10,scale=720:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle"
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-i",
                    str(dest),
                    "-filter_complex",
                    graph,
                    "-loop",
                    "0",
                    "-y",
                    str(dest.with_suffix(".gif")),
                ],
                check=True,
            )
