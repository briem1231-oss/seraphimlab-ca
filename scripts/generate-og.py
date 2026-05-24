#!/usr/bin/env python3
"""Generate the 1200x630 OG social-preview image."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK_SRC = ROOT / "assets" / "seraphim-mark.webp"
OUT = ROOT / "assets" / "og-image.png"

W, H = 1200, 630
BG = (10, 10, 10)
TEXT = (245, 245, 245)
MUTED = (163, 163, 163)
ACCENT = (201, 161, 74)

img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img)

mark = Image.open(MARK_SRC).convert("RGBA").resize((220, 220), Image.LANCZOS)
img.paste(mark, ((W - mark.width) // 2, 100), mark)

def load_font(size):
    for path in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/mnt/c/Windows/Fonts/segoeuib.ttf",
        "/mnt/c/Windows/Fonts/arialbd.ttf",
    ]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()

wordmark_font = load_font(48)
tagline_font  = load_font(32)

wm = "SERAPHIM LABS"
wm_bbox = draw.textbbox((0, 0), wm, font=wordmark_font)
wm_w = wm_bbox[2] - wm_bbox[0]
draw.text(((W - wm_w) // 2, 360), wm, font=wordmark_font, fill=TEXT)

tag = "Research lab building on Flare"
tag_bbox = draw.textbbox((0, 0), tag, font=tagline_font)
tag_w = tag_bbox[2] - tag_bbox[0]
draw.text(((W - tag_w) // 2, 440), tag, font=tagline_font, fill=MUTED)

draw.rectangle([(W // 2 - 60, 510), (W // 2 + 60, 514)], fill=ACCENT)

img.save(OUT, "PNG", optimize=True)
print(f"Wrote {OUT}  ({OUT.stat().st_size} bytes)")
