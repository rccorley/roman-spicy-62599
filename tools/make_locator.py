"""Locator figure -> figures/where_in_image.jpg: NASA's released Roman Galactic-centre image in three zoom steps.
Inputs (figures/locator_src/): full.jpg (whole released image, downsampled), mid.jpg and close.jpg (900 px crops
of the released image at 1/32 and full display resolution, centred on the A/B star pair), meta.json (pixel bookkeeping).
The panels are display images for orientation only; no measurement uses them.
Run from the repo root: python -I tools/make_locator.py
"""
import json, pathlib
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parents[1]; SRC = ROOT / "figures/locator_src"
CAPTION_H = 64        # height in pixels of the credit strip at the bottom (tools/make_infographic.py crops it off)
CREDIT = ("Image: NASA, STScI, Caltech/IPAC; Image Processing: Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert Hurt (Caltech/IPAC), "
          "Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC).", "Crops, boxes and labels added by the author. Yellow boxes show where each zoom sits; ticks end just short of the object they point to.")

def font(size, bold=False):
    for name in (("Arial Bold.ttf", "DejaVuSans-Bold.ttf") if bold else ("Arial.ttf", "DejaVuSans.ttf")):
        for base in ("/System/Library/Fonts/Supplemental/", "/usr/share/fonts/truetype/dejavu/", ""):
            try: return ImageFont.truetype(base + name, size)
            except OSError: pass
    return ImageFont.load_default()

m = json.load(open(SRC / "meta.json")); W, H, nat = m["W"], m["H"], m["arcsec_per_px"]
full = Image.open(SRC / "full.jpg"); mid = Image.open(SRC / "mid.jpg")
close = Image.open(SRC / "close.jpg").crop((195, 230, 645, 680)).resize((900, 900), Image.LANCZOS)
Hh, G, TOP = 900, 24, 44
cv = Image.new("RGB", (full.width + 1800 + 2 * G, Hh + TOP + CAPTION_H), (18, 18, 22)); d = ImageDraw.Draw(cv)
x1, x2 = 0, full.width + G; x3 = x2 + 900 + G
cv.paste(full, (x1, TOP)); cv.paste(mid, (x2, TOP)); cv.paste(close, (x3, TOP))
Y, C = (255, 220, 40), (120, 230, 255)
midnat = 900 * 32; hw = midnat / W * full.width / 2; hh = midnat / H * Hh / 2; fx, fy = m["fx"], m["fy"] + TOP
d.rectangle((fx - hw, fy - hh, fx + hw, fy + hh), outline=Y, width=3)
d.line((fx + hw, fy - hh, x2, TOP), fill=Y, width=2); d.line((fx + hw, fy + hh, x2, TOP + Hh), fill=Y, width=2)
b = 450 / 32 / 2; my = TOP + 450 + (455 - 450) / 32; mx = x2 + 450 + (420 - 450) / 32
d.rectangle((mx - b, my - b, mx + b, my + b), outline=Y, width=2)
d.line((mx + b, my - b, x3, TOP), fill=Y, width=2); d.line((mx + b, my + b, x3, TOP + Hh), fill=Y, width=2)
ax, ay = x3 + 445, TOP + 455; d.line((ax, ay + 22, ax, ay + 80), fill=Y, width=3)
t = "curved red filament"; w = d.textlength(t, font=font(24, True)); d.text((ax - w / 2, ay + 86), t, font=font(24, True), fill=Y)
sx, sy = x3 + 484, TOP + 446; d.line((sx, sy - 20, sx, sy - 80), fill=C, width=3)
d.text((sx - 20, sy - 112), "star SPICY 62599", font=font(24, True), fill=C)
for x, t in ((x1, f"1. NASA's released image ({W * nat / 3600:.1f}° wide)"), (x2, f"2. Zoom: {midnat * nat / 60:.0f} arcminutes across"), (x3, f"3. Zoom: {450 * nat:.0f} arcseconds across")):
    d.text((x + 6, 10), t, font=font(24, True), fill=(240, 240, 240))
for i, line in enumerate(CREDIT): d.text((6, TOP + Hh + 8 + 26 * i), line, font=font(19), fill=(190, 190, 190))
cv.save(ROOT / "figures/where_in_image.jpg", quality=88); print("saved figures/where_in_image.jpg", cv.size)
