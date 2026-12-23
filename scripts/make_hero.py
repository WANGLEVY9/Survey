#!/usr/bin/env python3

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets" / "art"
OUT = ROOT / "assets" / "figures"
PUBLIC = ROOT / "docs" / "assets" / "figures"

W, H = 2400, 1000
INK = (239, 246, 243)
MUTED = (164, 190, 183)
TEAL = (108, 214, 188)
BLUE = (120, 176, 230)
AMBER = (240, 197, 112)


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(size, stops):
    w, h = size
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(h):
        ty = y / max(1, h - 1)
        for x in range(w):
            tx = x / max(1, w - 1)
            t = (tx * 0.72 + ty * 0.28)
            for i in range(len(stops) - 1):
                t0, c0 = stops[i]
                t1, c1 = stops[i + 1]
                if t0 <= t <= t1:
                    px[x, y] = lerp(c0, c1, (t - t0) / max(1e-9, t1 - t0))
                    break
            else:
                px[x, y] = stops[-1][1]
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)
    base = gradient((W, H), [
        (0.0, (10, 22, 34)),
        (0.45, (16, 48, 58)),
        (0.75, (14, 60, 56)),
        (1.0, (10, 34, 46)),
    ]).convert("RGBA")

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((W * 0.52, -H * 0.35, W * 1.12, H * 0.85), fill=(18, 150, 140, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(180))
    base = Image.alpha_composite(base, glow)

    dots = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dots)
    for gx in range(20, W, 46):
        for gy in range(20, H, 46):
            dd.ellipse((gx, gy, gx + 2, gy + 2), fill=(255, 255, 255, 14))
    base = Image.alpha_composite(base, dots)

    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle((1298, 168, 2362, 882), radius=26, fill=(6, 20, 26, 120))
    card = card.filter(ImageFilter.GaussianBlur(18))
    base = Image.alpha_composite(base, card)
    framed = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(framed)
    fd.rounded_rectangle((1310, 160, 2350, 870), radius=24, fill=(250, 252, 251, 255), outline=(255, 255, 255, 90), width=3)
    base = Image.alpha_composite(base, framed)

    art = Image.open(ART / "testing-core.png").convert("RGBA")
    art.thumbnail((1000, 640), Image.LANCZOS)
    base.alpha_composite(art, (1330, 190))
    cap = ImageDraw.Draw(base)
    cap.text((1330, 838), "Closed-loop testing: generate → execute → diagnose → repair", font=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 26), fill=(90, 110, 105))

    draw = ImageDraw.Draw(base)
    georgia = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
    georgia_r = "/System/Library/Fonts/Supplemental/Georgia.ttf"
    arial = "/System/Library/Fonts/Supplemental/Arial.ttf"
    arial_b = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

    x0 = 120
    draw.rounded_rectangle((x0, 150, x0 + 300, 198), radius=24, fill=(255, 255, 255, 26))
    draw.ellipse((x0 + 24, 168, x0 + 34, 178), fill=TEAL)
    draw.text((x0 + 50, 162), "LIVING SURVEY · 2026", font=font(arial_b, 26), fill=TEAL)

    draw.rectangle((x0, 246, x0 + 10, 402), fill=TEAL)
    draw.text((x0, 232), "Large Models for", font=font(georgia, 76), fill=INK)
    draw.text((x0, 336), "Unmanned Autonomous", font=font(georgia, 76), fill=INK)
    draw.text((x0, 440), "Systems Testing", font=font(georgia, 76), fill=INK)
    draw.text((x0, 578), "An evidence-grounded atlas of testing workflows, model techniques,", font=font(arial, 36), fill=MUTED)
    draw.text((x0, 632), "system domains, and research gaps — continuously maintained.", font=font(arial, 36), fill=MUTED)

    stats = [("135", "curated studies"), ("444", "classification links"), ("3", "system domains")]
    x = x0
    for value, label in stats:
        wbox = 280
        draw.rounded_rectangle((x, 726, x + wbox, 830), radius=20, fill=(255, 255, 255, 20), outline=(255, 255, 255, 40), width=2)
        draw.text((x + 26, 742), value, font=font(georgia, 56), fill=TEAL)
        draw.text((x + 26, 806), label, font=font(arial, 26), fill=MUTED)
        x += wbox + 28

    draw.text((x0, 902), "ADS · UAV · ROBOTICS   |   RQ1 workflow · RQ2 techniques · RQ3 reliability", font=font(arial, 28), fill=(126, 160, 152))

    hero = OUT / "repo-hero.png"
    base.convert("RGB").save(hero, optimize=True)
    base.convert("RGB").save(PUBLIC / "repo-hero.png", optimize=True)
    print("Wrote", hero)


if __name__ == "__main__":
    main()
