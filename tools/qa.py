"""Build one QA contact sheet per category: each row is a clip, showing 5 frames across its length.

Usage: .venv/bin/python3 tools/qa.py   -> work/qa/<category>.jpg
"""
import json
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, LABEL = 192, 108, 210
POS = [0.02, 0.25, 0.5, 0.75, 0.98]
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 16)

data = json.loads((ROOT / "tools" / "exercises.json").read_text())
(ROOT / "work" / "qa").mkdir(parents=True, exist_ok=True)
for cat in data["categories"]:
    exs = cat["exercises"]
    sheet = Image.new("RGB", (LABEL + W * len(POS), H * len(exs)), "black")
    d = ImageDraw.Draw(sheet)
    for r, ex in enumerate(exs):
        clip = ROOT / "clips" / cat["key"] / f"{ex['id']}.mp4"
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                             "-of", "csv=p=0", str(clip)]).decode())
        d.text((6, r * H + 8), f"{r + 1}. {ex['name']}", fill="yellow", font=font)
        d.text((6, r * H + 30), f"{dur:.1f}s", fill="white", font=font)
        for c, p in enumerate(POS):
            with tempfile.NamedTemporaryFile(suffix=".jpg", dir=ROOT / "work" / "qa") as tmp:
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{dur * p:.2f}", "-i", str(clip),
                                "-frames:v", "1", "-vf", f"scale={W}:{H}", tmp.name], check=True)
                sheet.paste(Image.open(tmp.name).copy(), (LABEL + c * W, r * H))
    sheet.save(ROOT / "work" / "qa" / f"{cat['key']}.jpg", quality=75)
    print("wrote", cat["key"])
