"""Cut exercise clips from the source videos and write the site's data file.

Usage (from the project folder):
    python3 tools/cut.py            # cut missing clips, rewrite data.js
    python3 tools/cut.py --force    # re-cut every clip
    python3 tools/cut.py core/v-sits legs/calf-jumps   # re-cut specific clips

Reads tools/exercises.json. Source videos are expected in work/source/<videoId>.mp4.
Writes clips/<category>/<id>.mp4 (+ .jpg poster) and data.js.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "work" / "source"
OUT = ROOT / "clips"
WIDTH, FPS, CRF = 854, 30, 26


def secs(t):
    t = str(t)
    if ":" not in t:
        return float(t)
    m, s = t.split(":")
    return int(m) * 60 + float(s)


def cut(src, segments, dst):
    """Encode one clip (concatenating segments if more than one) and a poster frame."""
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for a, b in segments:
        cmd += ["-ss", f"{a:.2f}", "-to", f"{b:.2f}", "-i", str(src)]
    chains = [f"[{i}:v]fps={FPS},scale={WIDTH}:-2,setsar=1,setpts=PTS-STARTPTS[v{i}]" for i in range(len(segments))]
    joins = "".join(f"[v{i}]" for i in range(len(segments)))
    graph = ";".join(chains) + f";{joins}concat=n={len(segments)}:v=1:a=0[out]"
    cmd += ["-filter_complex", graph, "-map", "[out]", "-an",
            "-c:v", "libx264", "-preset", "slow", "-crf", str(CRF), "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(dst)]
    subprocess.run(cmd, check=True)
    total = sum(b - a for a, b in segments)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{total * 0.4:.2f}", "-i", str(dst),
                    "-frames:v", "1", "-q:v", "4", str(dst.with_suffix(".jpg"))], check=True)
    return dst, total


def main(argv):
    data = json.loads((ROOT / "tools" / "exercises.json").read_text())
    force = "--force" in argv
    only = {a for a in argv if not a.startswith("--")}
    jobs = []
    for cat in data["categories"]:
        src = SRC / f"{cat['video']}.mp4"
        (OUT / cat["key"]).mkdir(parents=True, exist_ok=True)
        for ex in cat["exercises"]:
            segs = [(secs(a), secs(b)) for a, b in ex["segments"]]
            ex["start"] = int(segs[0][0])
            ex["duration"] = round(sum(b - a for a, b in segs), 1)
            ex["clip"] = f"clips/{cat['key']}/{ex['id']}.mp4"
            ex["poster"] = f"clips/{cat['key']}/{ex['id']}.jpg"
            dst = ROOT / ex["clip"]
            key = f"{cat['key']}/{ex['id']}"
            if (only and key in only) or (not only and (force or not dst.exists())):
                jobs.append((src, segs, dst))
    with ThreadPoolExecutor(max_workers=4) as pool:
        for dst, total in pool.map(lambda j: cut(*j), jobs):
            print(f"cut {dst.relative_to(ROOT)} ({total:.1f}s, {dst.stat().st_size / 1e6:.1f} MB)")
    (ROOT / "data.js").write_text("window.EXERCISE_DATA = " + json.dumps(data, indent=1, ensure_ascii=False) + ";\n")
    print(f"{len(jobs)} clips cut; data.js written")


if __name__ == "__main__":
    main(sys.argv[1:])
