"""Render Inside Pepper from the two saved Blender revisions and the measured walk."""

import argparse
import hashlib
import os
import subprocess
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
CURRENT = Path("src/Pepper.blend")
BEFORE = Path("film/Pepper-before.blend")
LENGTH = 1664


def sources(n):
    if n < 96:
        return [("hero", n)]
    if n < 160:
        return [("profile", n % 32)]
    if n < 288:
        return [("profile", (n - 160) // 4)]
    if n < 384:
        return [("toes", n - 288)]
    if n < 448:
        return [("reveal", n - 384)]
    if n < 1088:
        part, i = divmod(n - 448, 128)
        return [("slice" + ["bones", "muscles", "peel", "macro", "window"][part], i)]
    if n < 1216:
        return [("slice" + k, n - 1088) for k in ("blade", "flex", "shell")]
    if n < 1408:
        j = n - 1216
        return [
            (k, (j if j < 40 else max(40, j - 64)) // 4) for k in ("beforefold", "fold")
        ]
    if n < 1536:
        return [(k, (n - 1408) // 4) for k in ("beforehip", "hip")]
    if n < 1600:
        return [("face", n - 1536)]
    return [("out", n - 1600)]


def complete(p, w, h):
    if not p.exists() or p.stat().st_size < 32:
        return False
    with p.open("rb") as f:
        f.seek(16)
        dims = (int.from_bytes(f.read(4), "big"), int.from_bytes(f.read(4), "big"))
        f.seek(-8, 2)
        return dims == (w, h) and f.read(4) == b"IEND"


def size(key, height):
    w, h = (
        (1120, 1056)
        if key in ["beforefold", "beforehip", "fold", "hip"]
        else (1080, 1080)
        if key in ["sliceblade", "sliceflex", "sliceshell"]
        else (1920, 1080)
    )
    return round(w * height / 1080), round(h * height / 1080)


def inputs(height, device):
    digest = hashlib.sha256(f"{height}/{device}".encode())
    for item in [
        CURRENT,
        BEFORE,
        Path("tickets/done/005/left-axilla.csv"),
        *(
            HERE / name
            for name in [
                "anatomy.py",
                "blender_pass.py",
                "studio.py",
                "character.py",
                "section.py",
                "reveal.py",
            ]
        ),
    ]:
        if item.suffix == ".blend" and item.stat().st_size < 1024:
            raise SystemExit(f"Fetch {item} with Git LFS first.")
        with item.open("rb") as f:
            digest.update(hashlib.file_digest(f, "sha256").digest())
    return digest.hexdigest()[:16]


def run():
    os.chdir(PROJECT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--height",
        type=int,
        default=1080,
        help="16:9 output height, e.g. 720, 1080 or 2160",
    )
    parser.add_argument(
        "--frame", type=int, help="Render one zero-based film frame to a PNG"
    )
    parser.add_argument(
        "--device", choices=["OPTIX", "CUDA", "METAL", "HIP", "CPU"], default="OPTIX"
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="MP4 or still PNG destination, relative to project root",
    )
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Also make the looping GIF and the cutaway still",
    )
    args = parser.parse_args()
    height = args.height
    if height < 180 or height % 18:
        parser.error("Use a positive multiple of 18 for even 16:9 dimensions.")
    if args.frame is not None and not 0 <= args.frame < LENGTH:
        parser.error(f"Frame must be in [0, {LENGTH - 1}].")
    suffix = ".mp4" if args.frame is None else ".png"
    dest = args.output or Path("renders") / (
        "Inside-Pepper-"
        + str(height)
        + "p"
        + ("" if args.frame is None else "-" + str(args.frame))
        + suffix
    )
    if dest.suffix.lower() != suffix:
        parser.error("Output must end in " + suffix)
    work = Path("renders/film") / inputs(height, args.device)
    work.mkdir(parents=True, exist_ok=True)
    env = dict(
        os.environ,
        PEPPER_WORK=str(work.resolve()),
        PEPPER_DEVICE=args.device,
        PEPPER_HEIGHT=str(height),
    )
    print("Frame cache", work, flush=True)
    frames = range(LENGTH) if args.frame is None else [args.frame]
    requests = defaultdict(set)
    for n in frames:
        for shot, i in sources(n):
            requests[shot].add(i)

    def blender(source, kind, *shots):
        subprocess.run(
            [
                "blender",
                "-b",
                str(source),
                "-noaudio",
                "-Y",
                "--python-exit-code",
                "1",
                "-P",
                str(HERE / "blender_pass.py"),
                "--",
                kind,
                *shots,
            ],
            env=env,
            check=True,
        )

    if (
        any(key.startswith("slice") or key == "reveal" for key in requests)
        and not (work / "layers.npz").exists()
    ):
        blender(CURRENT, "export")
    jobs = defaultdict(list)
    for key, ids in requests.items():
        missing = [
            i
            for i in sorted(ids)
            if not complete(work / f"frames/{key}/{i:04d}.png", *size(key, height))
        ]
        if not missing:
            continue
        kind = (
            "section"
            if key.startswith("slice")
            else "before"
            if key.startswith("before")
            else "reveal"
            if key == "reveal"
            else "character"
        )
        jobs[kind].append(
            key.removeprefix("slice").removeprefix("before")
            + "="
            + ",".join(map(str, missing))
        )
    for kind, shots in jobs.items():
        source = {"section": "--factory-startup", "before": BEFORE}.get(kind, CURRENT)
        blender(source, kind, *shots)
    from edit import Film

    film = Film(work, height)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if args.frame is not None:
        film.draw(args.frame, sources(args.frame)).save(dest)
    else:
        from music import score

        score(work / "music.wav")
        film.encode(dest, frames, sources, args.preview)
    print(dest.resolve())


if __name__ == "__main__":
    run()
