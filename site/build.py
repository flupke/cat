"""Build the standalone GitHub Pages tree from Pepper's local media and measurements."""

import csv
import json
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
OUT = ROOT / "renders" / "pages"
TICKETS = ROOT / "tickets" / "done"


def encode(src):
    dst = OUT / "video" / src.name
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
        return
    temp = dst.with_suffix(".tmp.mp4")
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-threads",
            "4",
            "-i",
            src,
            "-c:v",
            "libx264",
            "-threads",
            "6",
            "-preset",
            "medium",
            "-crf",
            "21",
            "-pix_fmt",
            "yuv420p",
            "-g",
            "48",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            temp,
        ],
        check=True,
    )
    temp.replace(dst)


def videos():
    files = sorted(TICKETS.glob("*/*.mp4"))
    # The paw and gait studies share the same S2 recording.
    files.remove(TICKETS / "004/walk-extended-s2.mp4")
    return [ROOT / "media/Inside-Pepper.mp4", *files]


def read_csv(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def measurements():
    series = {}
    for key, name in (
        ("original", "01-strain"),
        ("sliding", "18-strain"),
        ("mm", "18-track"),
    ):
        data = {}
        for row in read_csv(TICKETS / "005" / (name + ".csv")):
            if (
                row.get("patch", "axilla") != "axilla"
                or row.get("source", "18") != "18"
            ):
                continue
            if key == "mm":
                value = float(row["blade_mm"])
            else:
                value = 100 * float(row["ratio"])
            data[float(row["frame"])] = round(value, 2)
        series[key] = [data[i] for i in range(27, 59)]
    return series


def still(src, t, name, width, crop=""):
    filters = ([f"crop={crop}"] if crop else []) + [f"scale={width}:-2"]
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-threads",
            "2",
            "-ss",
            str(t),
            "-i",
            src,
            "-frames:v",
            "1",
            "-vf",
            ",".join(filters),
            "-quality",
            "88",
            OUT / "images" / (name + ".webp"),
        ],
        check=True,
    )


def build():
    (OUT / "video").mkdir(parents=True, exist_ok=True)
    (OUT / "images").mkdir(exist_ok=True)
    for pattern in ("*.js", "*.css", "*.woff2", "*.html", "*.svg", "OFL.txt"):
        for path in SITE.glob(pattern):
            shutil.copyfile(path, OUT / path.name)

    film, *research = videos()
    files = {path.stem: path for path in research}
    clips = read_csv(SITE / "clips.csv")
    if len(clips) != len(research) or {c["id"] for c in clips} != files.keys():
        raise ValueError("Check clips.csv against the research videos")

    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(encode, [film, *research]))
        jobs = []
        for clip in clips:
            path = files[clip["id"]]
            if not (TICKETS / (clip["notes"] + ".md")).exists():
                raise FileNotFoundError(clip["notes"])
            duration = subprocess.check_output(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration",
                    "-of",
                    "csv=p=0",
                    path,
                ]
            )
            clip["duration"] = float(duration)
            jobs.append(
                pool.submit(
                    still, path, clip.pop("time"), path.stem, 640, clip.pop("crop")
                )
            )
        jobs.append(pool.submit(still, film, 2.92, "cover", 1920))
        # The edit holds pose 37 for an additional 64 frames.
        for i in range(32):
            time = (1216 + i * 4 + (64 if i > 10 else 0)) / 24
            jobs.append(
                pool.submit(still, film, time, str(i + 27), 1040, "1760:582:80:164")
            )
        for job in jobs:
            job.result()
    data = {"clips": clips, "stride": measurements()}
    (OUT / "data.js").write_text(
        "const archive = " + json.dumps(data, ensure_ascii=False) + ";\n"
    )


if __name__ == "__main__":
    build()
