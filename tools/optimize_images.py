"""Normalise vehicle photos: trim transparent margins, scale to one visual height, align wheels to one ground line,
and save on a common 800x600 (4:3) transparent canvas. Originals are backed up to assets/images/originals/.
Usage: pip install pillow && python tools/optimize_images.py"""
from pathlib import Path
import shutil
from PIL import Image
D = Path(__file__).resolve().parent.parent / "assets" / "images"; O = D / "originals"; O.mkdir(exist_ok=True)
W, H, TARGET_H, MAX_W, GROUND = 800, 600, 510, 720, 560
for f in ["volt-s1", "volt-cargo", "volt-s1-lite", "volt-s2-pro"]:
    src = D / f"{f}.png"; bak = O / f"{f}.png"
    if not src.exists(): print("missing:", src.name); continue
    if not bak.exists(): shutil.copy2(src, bak)          # never overwrite the first backup
    im = Image.open(bak).convert("RGBA")
    box = im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
    im = im.crop(box); w, h = im.size
    k = min(TARGET_H / h, MAX_W / w); im = im.resize((round(w * k), round(h * k)), Image.LANCZOS)
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.paste(im, ((W - im.width) // 2, GROUND - im.height), im)
    c.save(src, optimize=True)
    if src.stat().st_size > 250_000:                    # palette PNG keeps alpha, much smaller
        c.quantize(256, method=Image.FASTOCTREE, dither=Image.NONE).save(src, optimize=True)
    print(f"{src.name}: content {w}x{h} -> {im.width}x{im.height} on {W}x{H}, {src.stat().st_size//1024} KB")
