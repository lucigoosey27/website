"""One-off: copy the studio's fonts and logos from the branding folder into the site, and make the tab icons and share card.

    python tools/build_branding.py "<path to the 'Rubbish Games Branding' folder>"

Logos are copied unaltered; only their file names change. Needs Pillow.
"""
import shutil
import sys
from pathlib import Path

from PIL import Image

src = Path(sys.argv[1])
site = Path(__file__).resolve().parent.parent
out = site / "assets/img/studio"
fonts = site / "assets/fonts"
out.mkdir(parents=True, exist_ok=True)

VIOLET = "#bd97ef"

COPIES = {
    "Logos/Secondary 02/Regular/SVG/Asset 37.svg": out / "logo-horizontal-violet.svg",      # header
    "Logos/Secondary 02/Regular/SVG/Asset 29.svg": out / "logo-horizontal-green-ant.svg",   # footer
    "Logos/Secondary 01/Sticker Style/SVG/Asset 25.svg": out / "logo-stacked-sticker.svg",  # home
    "Logos/Brandmark/Sticker Style/SVG/Asset 59.svg": out / "brandmark-sticker.svg",        # About, 404
    "Logos/Submark/Sticker Style/SVG/Asset 73.svg": out / "icon.svg",                       # browser tab
    "Fonts/Darumadrop One/DarumadropOne-Regular.ttf": fonts / "DarumadropOne-Regular.ttf",
    "Fonts/Darumadrop One/OFL.txt": fonts / "OFL_DarumadropOne.txt",
    "Fonts/Silkscreen/Silkscreen-Regular.ttf": fonts / "Silkscreen-Regular.ttf",
    "Fonts/Silkscreen/OFL.txt": fonts / "OFL_Silkscreen.txt",
    "Fonts/Jost/Jost-Regular.ttf": fonts / "Jost-Regular.ttf",
    "Fonts/Jost/Jost-Medium.ttf": fonts / "Jost-Medium.ttf",
    "Fonts/Jost/OFL.txt": fonts / "OFL_Jost.txt",
}
for a, b in COPIES.items():
    shutil.copyfile(src / a, b)


def place(logo, size, width, background=None):
    """The logo, scaled to `width`, centred on a plain canvas."""
    im = Image.open(src / logo).convert("RGBA")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    canvas = Image.new("RGBA", size, background or (0, 0, 0, 0))
    canvas.alpha_composite(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2))
    return canvas


place("Logos/Submark/Sticker Style/PNG/Asset 73.png", (48, 48), 48).save(out / "icon-48.png", optimize=True)
place("Logos/Submark/Regular/PNG/Asset 66.png", (180, 180), 124, VIOLET).convert("RGB").save(out / "apple-touch-icon.png", optimize=True)
# The share card follows the top panel of the style sheet: the green ant sticker logo on violet.
place("Logos/Primary/Sticker Style/PNG/Asset 12.png", (1200, 630), 760, VIOLET).convert("RGB").save(out / "og-card.png", optimize=True)

for f in sorted(out.iterdir()):
    print(f.name, f.stat().st_size)
