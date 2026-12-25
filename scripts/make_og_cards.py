#!/usr/bin/env python3
"""Render 1200x630 share cards (og:image) in the site's corporate-glass system.

Background: assets/axiom-zeta-hero.jpg (geometric hero), darkened with a
midnight gradient; frosted-glass panel, gold primary / violet secondary,
zeta mark, exact text. Run from repo root: python3 scripts/make_og_cards.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "og"
W, H = 1200, 630
GOLD = (217, 180, 92)
VIOLET = (154, 134, 242)
WHITE = (245, 247, 252)
MUTED = (196, 203, 220)
NAVY = (6, 10, 24)

F = "/usr/share/fonts/truetype/noto/"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def font(name, size):
    return ImageFont.truetype(F + name, size)

def tracked(draw, xy, text, fnt, fill, tracking=6):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x - tracking

def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    return lines

def background():
    hero = Image.open(ROOT / "assets" / "axiom-zeta-hero.jpg").convert("RGB")
    # cover-crop to 1200x630, bias right so the manifold stays visible
    scale = max(W / hero.width, H / hero.height)
    hero = hero.resize((round(hero.width * scale), round(hero.height * scale)), Image.LANCZOS)
    x = int((hero.width - W) * 0.72)
    y = (hero.height - H) // 2
    img = hero.crop((x, y, x + W, y + H))
    # midnight gradient: darker left/bottom for text legibility
    grad = Image.new("L", (W, H))
    px = grad.load()
    for j in range(H):
        for i in range(0, W, 4):
            v = int(215 - 130 * (i / W) + 45 * (j / H))
            for k in range(4):
                px[min(i + k, W - 1), j] = max(40, min(235, v))
    img = Image.composite(Image.new("RGB", (W, H), NAVY), img, grad)
    return img

def card(filename, title, subtitle, eyebrow="AXIOM ZETA INNOVATIONS"):
    img = background()
    # frosted glass panel
    panel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    box = (64, 64, W - 64, H - 64)
    pd.rounded_rectangle(box, radius=28, fill=(10, 16, 36, 118),
                         outline=(217, 180, 92, 150), width=2)
    img = Image.alpha_composite(img.convert("RGBA"), panel).convert("RGB")
    d = ImageDraw.Draw(img)
    x = 120
    # zeta mark in gold ring
    cx, cy, r = x + 34, 158, 34
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(7, 17, 31), outline=GOLD, width=2)
    zf = ImageFont.truetype(SERIF, 42)
    zw = d.textlength("ζ", font=zf)
    d.text((cx - zw / 2, cy - 30), "ζ", font=zf, fill=GOLD)
    tracked(d, (x + 92, 140), eyebrow, font("NotoSans-SemiBold.ttf", 25), GOLD, tracking=7)
    tracked(d, (x + 92, 176), "FROM THEORY TO REAL-WORLD IMPACT",
            font("NotoSans-Regular.ttf", 17), MUTED, tracking=4)
    # title (shrink to fit <=2 lines)
    size = 84
    while size > 44:
        tf = font("NotoSans-Bold.ttf", size)
        lines = wrap(d, title, tf, W - 240)
        if len(lines) <= 2 and max(d.textlength(l, font=tf) for l in lines) <= W - 240:
            break
        size -= 6
    y = 232
    for line in lines:
        d.text((x, y), line, font=tf, fill=WHITE)
        y += int(size * 1.16)
    # gold-to-violet rule
    for i in range(180):
        t = i / 179
        col = tuple(int(GOLD[c] + (VIOLET[c] - GOLD[c]) * t) for c in range(3))
        d.line((x + i, y + 14, x + i, y + 18), fill=col)
    sf = font("NotoSans-Regular.ttf", 31)
    sy = y + 40
    for line in wrap(d, subtitle, sf, W - 280)[:2]:
        d.text((x, sy), line, font=sf, fill=MUTED)
        sy += 42
    tracked(d, (x, H - 104), "axiomzeta-innovations.com",
            font("NotoSans-Medium.ttf", 23), GOLD, tracking=2)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / filename
    img.save(path, "JPEG", quality=86, optimize=True, progressive=True)
    print(filename, path.stat().st_size)

CARDS = [
    ("og-home.jpg", "Foundational Research. Sovereign Intelligence. Advanced Engineering.",
     "Eight core research pillars — from theory to real-world impact."),
    ("og-ift.jpg", "IFT", "Interplayed Field Theory"),
    ("og-hrm.jpg", "HRM", "Helical Recursive Manifold"),
    ("og-pvram-brmo.jpg", "pVRAM & BRMO", "Memory & Compression Research"),
    ("og-crp.jpg", "Chaos Reduction Process", "CRP — adaptive stabilization of complex systems"),
    ("og-qagle.jpg", "QAGLE", "Quantum-Adaptive Geometric Lattice Emergence"),
    ("og-phase-recursion-ontology.jpg", "Phase Recursion Ontology",
     "Recursive organization across scales"),
    ("og-wfb.jpg", "WFB", "Waveform Bridging Physics"),
    ("og-murmm.jpg", "MURMM", "Manifold-Unified Resonance Matter Modulation"),
]

if __name__ == "__main__":
    for args in CARDS:
        card(*args)
