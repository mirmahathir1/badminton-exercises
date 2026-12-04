"""Grid of small timer-region crops with timestamps. Usage: timer_sheet.py <dir> <start_sec> <out>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
d, start, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
files = sorted(os.listdir(d)); cols = 20; S = 72; LH = 16
rows = (len(files) + cols - 1) // cols
img = Image.new("RGB", (cols * S, rows * (S + LH)), "black"); dr = ImageDraw.Draw(img)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 13)
for i, f in enumerate(files):
    t = start + i; x, y = (i % cols) * S, (i // cols) * (S + LH)
    img.paste(Image.open(os.path.join(d, f)), (x, y + LH))
    dr.text((x + 2, y), f"{t // 60}:{t % 60:02d}", fill="yellow", font=font)
img.save(out)
