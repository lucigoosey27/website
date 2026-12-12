"""One-off: the press page's studio logo downloads and game screenshots (Pillow).

    python tools/build_press.py <'Rubbish Games Branding' folder> <game project's Docs/Itch/Art folder> <itch.io main menu screenshot>

Logos are the brand's own files, only scaled down. Screenshots are Unity Import's 1920x1080 captures (12 Dec 2026).
"""
import shutil
import sys
from pathlib import Path

from PIL import Image

brand, shots, menu = (Path(a) for a in sys.argv[1:4])
out = Path(__file__).resolve().parent.parent / "assets/img/press"
out.mkdir(parents=True, exist_ok=True)

LOGOS = {  # file name: (folder in Logos/, asset number, PNG width)
    "rubbish-games-logo": ("Primary/Sticker Style", 12, 1600),
    "rubbish-games-logo-horizontal": ("Secondary 02/Regular", 37, 1600),
    "rubbish-games-logo-stacked": ("Secondary 01/Sticker Style", 25, 1200),
    "rubbish-games-bin": ("Brandmark/Sticker Style", 59, 900),
}
for name, (folder, n, w) in LOGOS.items():
    im = Image.open(brand / "Logos" / folder / "PNG" / f"Asset {n}.png").convert("RGBA")
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(out / f"{name}.png", optimize=True)
    shutil.copyfile(brand / "Logos" / folder / "SVG" / f"Asset {n}.svg", out / f"{name}.svg")

SHOTS = {
    "main-menu": menu,
    "walled-colony-hud": shots / "shot_07_hud_c.png",
    "gate-attack": shots / "shot_05_gate_attack.png",
}
for name, src in SHOTS.items():
    im = Image.open(src).convert("RGB")
    im.save(out / f"tc-{name}-1920.jpg", quality=88, optimize=True, progressive=True)
    im.resize((800, 450), Image.LANCZOS).save(out / f"tc-{name}-800.jpg", quality=80, optimize=True, progressive=True)

for f in sorted(out.iterdir()):
    print(f.name, Image.open(f).size if f.suffix != ".svg" else "", f.stat().st_size // 1024, "KB")
