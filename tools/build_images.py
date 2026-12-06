"""One-off asset script: copies and optimises the art the site uses.

Not a build step: the site works without it. Re-run it only when the source art changes.
Needs Python 3 with Pillow 11+ (WebP and AVIF support).

    python tools/build_images.py

Reads from ../TinyConquerors_Art (read-only) and writes into assets/img/.
"""
from pathlib import Path
from PIL import Image

SITE = Path(__file__).resolve().parent.parent
ART = SITE.parent / "TinyConquerors_Art"
R4K = ART / "marketing" / "renders" / "4k"
SHOTS = ART / "marketing" / "screenshots"
LOGO = ART / "Tiny Conquerors Logo" / "Tiny Conquerors Logo" / "PNG"
END = ART / "marketing" / "endshot" / "_v1"
OUT = SITE / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)

# name: (source, crop box in source pixels or None, widths)
PHOTOS = {
    "hero-colony-wide": (R4K / "hero_colony_logo.png", None, [960, 1600, 2400]),
    "hero-colony": (R4K / "hero_colony.png", None, [800, 1600]),
    "colony-from-above": (R4K / "hero_base.png", None, [800, 1600]),
    "captain-meets-patrol": (R4K / "hero_patrol.png", None, [800, 1600]),
    "colony-at-dusk": (R4K / "hero_postcard.png", None, [800, 1600]),
    "ant-captain": (R4K / "hero_captain.png", None, [800, 1600]),
    # gameplay: the full 4K frames are wide; crop to the action (16:9 crops)
    "gameplay-lines-meet": (SHOTS / "K1_lines_meet_clean.png", (400, 200, 2960, 1640), [800, 1600]),
    "gameplay-meadow-fight": (SHOTS / "meadow_meadow_fight_clean.png", (1120, 566, 2720, 1466), [800, 1600]),
    "colony-video-poster": (ART / "marketing" / "endshot" / "endshot_still_landscape_3840x2160.png", None, [1280]),
}


def save_all(im, stem, alpha=False):
    if alpha:
        im.save(OUT / f"{stem}.webp", "WEBP", quality=82, method=6)
        im.save(OUT / f"{stem}.png", "PNG", optimize=True)
    else:
        im = im.convert("RGB")
        im.save(OUT / f"{stem}.avif", "AVIF", quality=55, speed=4)
        im.save(OUT / f"{stem}.webp", "WEBP", quality=78, method=6)
        im.save(OUT / f"{stem}.jpg", "JPEG", quality=80, optimize=True, progressive=True)


def resize_w(im, w):
    h = round(im.height * w / im.width)
    return im.resize((w, h), Image.LANCZOS)


for name, (src, box, widths) in PHOTOS.items():
    im = Image.open(src)
    if box:
        im = im.crop(box)
    for w in widths:
        save_all(resize_w(im, w), f"{name}-{w}")
    print("done", name)

# Game logo (TC_02), transparent
logo = Image.open(LOGO / "TC_02large.png").convert("RGBA")
for w in (480, 960):
    save_all(resize_w(logo, w), f"tc-logo-{w}", alpha=True)

# Ant Captain cut-out, transparent; trim to his bounding box first
cut = Image.open(R4K / "hero_captain_cutout.png").convert("RGBA")
cut = cut.crop(cut.getbbox())
for w in (360, 720):
    save_all(resize_w(cut, w), f"captain-cutout-{w}", alpha=True)

# Social preview card (Open Graph), 1200x630
og = Image.open(R4K / "hero_colony_logo.png").convert("RGB")
og = og.crop((0, 0, og.width, round(og.width * 630 / 1200)))
og = og.resize((1200, 630), Image.LANCZOS)
lg = resize_w(logo, 560)
og.paste(lg, ((1200 - lg.width) // 2, 40), lg)
og.save(OUT / "og-card.jpg", "JPEG", quality=82, optimize=True, progressive=True)

# Favicon: the logo's "t" area is too fine at 32 px, so use the whole logo on a cream square
fav = Image.new("RGBA", (512, 512), (253, 248, 236, 255))
fl = resize_w(logo, 480)
fav.paste(fl, ((512 - fl.width) // 2, (512 - fl.height) // 2), fl)
fav.resize((180, 180), Image.LANCZOS).save(SITE / "apple-touch-icon.png", optimize=True)
fav.resize((32, 32), Image.LANCZOS).save(SITE / "favicon.png", optimize=True)
print("all done")
