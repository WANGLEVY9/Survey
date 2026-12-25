#!/usr/bin/env python3
"""Compose flagship editorial SVG conceptual diagrams for the UAS Testing Living Survey."""

import base64
import html
import io
import json
import shutil
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets" / "art"
OUT = ROOT / "assets" / "figures"
PUBLIC = ROOT / "docs" / "assets" / "figures"
DATA = ROOT / "data"

SERIF = "Georgia,'Iowan Old Style','Palatino Linotype','Times New Roman','DejaVu Serif',serif"
SANS = "'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI','DejaVu Sans',Arial,Helvetica,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'DejaVu Sans Mono',monospace"

INK = "#132423"
INK_2 = "#415654"
INK_3 = "#6E827F"
BORDER = "#D6E1DF"
SURFACE = "#FFFFFF"
CANVAS = "#F6F9F8"

# Domain & Model Palettes
ADS_C, ADS_BG = "#0B6E99", "#E6F3F9"
UAV_C, UAV_BG = "#C9730B", "#FEF3DF"
ROB_C, ROB_BG = "#0D8A72", "#E3F6F1"
XDOM_C, XDOM_BG = "#9A4C80", "#F6EAF2"

TEAL_H, TEAL_B = "#0F766E", "#E2F3EF"
BLUE_H, BLUE_B = "#1B6B93", "#E6F2F8"
CERULEAN_H, CERULEAN_B = "#1D6FA5", "#E3F0FA"
INDIGO_H, INDIGO_B = "#36558F", "#E8EEF8"
AMBER_H, AMBER_B = "#C86D1F", "#FCECD9"
COPPER_H, COPPER_B = "#A84E18", "#F9DFCA"
GOLD_H, GOLD_B = "#B7791F", "#FDF4E3"
VIOLET_H, VIOLET_B = "#6347A6", "#EDE8F8"
EMERALD_H, EMERALD_B = "#16795F", "#E4F4EE"
CORAL = "#DF6450"


def esc(value):
    return html.escape(str(value), quote=True)


def webp_data(name, size=(640, 640)):
    path = ART / name
    image = Image.open(path).convert("RGBA")
    image.thumbnail(size, Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, format="WEBP", quality=92, method=6)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def rounded_photo(data, x, y, w, h, r, cid, stroke="#FFFFFF", sw=2.5, fit="slice"):
    return (
        f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
        f'<g clip-path="url(#{cid})"><image x="{x}" y="{y}" width="{w}" height="{h}" '
        f'preserveAspectRatio="xMidYMid {fit}" href="{data}"/></g>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>'
    )


def load_stats():
    papers = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))["papers"]
    assignments = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))["assignments"]
    table_sets = defaultdict(set)
    sub_sets = defaultdict(lambda: defaultdict(set))
    for item in assignments:
        title = item["table_title"]
        table_sets[title].add(item["paper_id"])
        top = item["category_path"][0] if item.get("category_path") else item["category"]
        sub_sets[title][top].add(item["paper_id"])
    domains = Counter(p["domain"] for p in papers)
    years = Counter(p["year"] for p in papers)
    fams = Counter()
    for p in papers:
        for f in p.get("model_families", []):
            fams[f] += 1
    return {
        "total": len(papers),
        "assignments": len(assignments),
        "domains": domains,
        "years": years,
        "families": fams,
        "tables": {k: len(v) for k, v in table_sets.items()},
        "subs": {k: {sk: len(sv) for sk, sv in v.items()} for k, v in sub_sets.items()},
    }


COMMON_DEFS = f"""
  <defs>
    <filter id="card-sh" x="-12%" y="-12%" width="124%" height="128%">
      <feDropShadow dx="0" dy="4" stdDeviation="7" flood-color="#102826" flood-opacity="0.07"/>
    </filter>
    <filter id="soft-sh" x="-10%" y="-10%" width="120%" height="124%">
      <feDropShadow dx="0" dy="2" stdDeviation="3.5" flood-color="#102826" flood-opacity="0.055"/>
    </filter>
    <linearGradient id="bg-editorial" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FAFDFC"/>
      <stop offset="55%" stop-color="#F4F8F7"/>
      <stop offset="100%" stop-color="#F8F9FB"/>
    </linearGradient>
    <linearGradient id="flow-grad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#E57A54"/>
      <stop offset="100%" stop-color="#D65545"/>
    </linearGradient>
    <linearGradient id="hero-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#081619"/>
      <stop offset="48%" stop-color="#0E282C"/>
      <stop offset="100%" stop-color="#123638"/>
    </linearGradient>
    <radialGradient id="hero-glow-1" cx="76%" cy="38%" r="48%">
      <stop offset="0%" stop-color="#2DD4BF" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#2DD4BF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="hero-glow-2" cx="22%" cy="14%" r="42%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dot-grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.1" fill="#132423" fill-opacity="0.055"/>
    </pattern>
    <pattern id="hero-grid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#99F6E4" stroke-opacity="0.055" stroke-width="1"/>
    </pattern>
    <style>
      .serif {{ font-family: {SERIF}; }}
      .sans {{ font-family: {SANS}; font-variant-numeric: tabular-nums; }}
      .mono {{ font-family: {MONO}; font-variant-numeric: tabular-nums; }}
    </style>
  </defs>
"""


def artboard_open(w, h, title, desc):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">'
        f"<title id=\"t\">{esc(title)}</title><desc id=\"d\">{esc(desc)}</desc>{COMMON_DEFS}"
        f'<rect width="{w}" height="{h}" rx="22" fill="url(#bg-editorial)"/>'
        f'<rect width="{w}" height="{h}" rx="22" fill="url(#dot-grid)"/>'
        f'<rect x="1.25" y="1.25" width="{w-2.5}" height="{h-2.5}" rx="21" fill="none" stroke="{BORDER}" stroke-width="2"/>'
    )


def header_block(kicker, title, subtitle, right_badge=None, w=1720):
    out = [
        f'<rect x="44" y="34" width="10" height="10" rx="3" fill="{TEAL_H}"/>',
        f'<text x="62" y="43" class="sans" font-size="12" font-weight="700" letter-spacing="1.4" fill="{TEAL_H}">{esc(kicker)}</text>',
        f'<text x="44" y="80" class="serif" font-size="33" font-weight="700" fill="{INK}">{esc(title)}</text>',
        f'<text x="44" y="106" class="sans" font-size="14.5" fill="{INK_2}">{esc(subtitle)}</text>',
    ]
    if right_badge:
        bw = len(right_badge) * 7.6 + 34
        bx = w - 44 - bw
        out.append(
            f'<rect x="{bx}" y="24" width="{bw}" height="30" rx="15" fill="{TEAL_B}" stroke="#B5DDD4" stroke-width="1.2"/>'
            f'<text x="{bx + bw/2}" y="44" text-anchor="middle" class="sans" font-size="12" font-weight="700" fill="{TEAL_H}">{esc(right_badge)}</text>'
        )
    return "".join(out)


def duotone_icon(kind, cx, cy, s, color, tint):
    """Rich multi-tone vector icon inside a soft badge or standalone."""
    h = s / 2.0
    sw = max(1.8, s * 0.082)
    out = [f'<circle cx="{cx}" cy="{cy}" r="{h*1.18}" fill="{tint}"/>']

    def P(d, fill="none", stroke=color, w=sw, op=1.0):
        return f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

    if kind == "doc":
        out.append(P(f"M{cx-h*0.58} {cy-h*0.76} H{cx+h*0.22} L{cx+h*0.58} {cy-h*0.4} V{cy+h*0.76} H{cx-h*0.58} Z", fill="#FFFFFF"))
        out.append(P(f"M{cx+h*0.22} {cy-h*0.76} V{cy-h*0.4} H{cx+h*0.58}", fill=tint))
        out.append(P(f"M{cx-h*0.32} {cy-h*0.14} H{cx+h*0.32} M{cx-h*0.32} {cy+h*0.16} H{cx+h*0.32} M{cx-h*0.32} {cy+h*0.46} H{cx+h*0.12}"))
    elif kind == "sensor":
        out.append(f'<rect x="{cx-h*0.74}" y="{cy-h*0.46}" width="{h*1.48}" height="{h*0.86}" rx="{h*0.24}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(f'<circle cx="{cx}" cy="{cy-h*0.03}" r="{h*0.26}" fill="{color}" fill-opacity="0.22" stroke="{color}" stroke-width="{sw}"/>')
        out.append(f'<circle cx="{cx}" cy="{cy-h*0.03}" r="{h*0.10}" fill="{color}"/>')
        out.append(P(f"M{cx-h*0.32} {cy+h*0.40} V{cy+h*0.72} M{cx+h*0.32} {cy+h*0.40} V{cy+h*0.72} M{cx-h*0.52} {cy+h*0.72} H{cx+h*0.52}"))
    elif kind == "video":
        out.append(f'<rect x="{cx-h*0.76}" y="{cy-h*0.48}" width="{h*1.12}" height="{h*0.96}" rx="{h*0.18}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx+h*0.36} {cy-h*0.18} L{cx+h*0.78} {cy-h*0.42} V{cy+h*0.42} L{cx+h*0.36} {cy+h*0.18} Z", fill=color, op=0.22))
        out.append(P(f"M{cx-h*0.34} {cy-h*0.22} L{cx+h*0.06} {cy} L{cx-h*0.34} {cy+h*0.22} Z", fill=color))
    elif kind == "logs":
        out.append(f'<rect x="{cx-h*0.68}" y="{cy-h*0.68}" width="{h*1.36}" height="{h*1.36}" rx="{h*0.2}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx-h*0.42} {cy+h*0.18} L{cx-h*0.14} {cy-h*0.18} L{cx+h*0.12} {cy+h*0.08} L{cx+h*0.42} {cy-h*0.32}"))
        out.append(P(f"M{cx-h*0.42} {cy+h*0.44} H{cx+h*0.42}", w=sw*0.8))
    elif kind == "map":
        out.append(P(f"M{cx-h*0.74} {cy-h*0.52} L{cx-h*0.24} {cy-h*0.74} L{cx+h*0.24} {cy-h*0.52} L{cx+h*0.74} {cy-h*0.74} V{cy+h*0.52} L{cx+h*0.24} {cy+h*0.74} L{cx-h*0.24} {cy+h*0.52} L{cx-h*0.74} {cy+h*0.74} Z", fill="#FFFFFF"))
        out.append(P(f"M{cx-h*0.24} {cy-h*0.74} V{cy+h*0.52} M{cx+h*0.24} {cy-h*0.52} V{cy+h*0.74}", w=sw*0.85))
        out.append(f'<circle cx="{cx+h*0.02}" cy="{cy-h*0.06}" r="{h*0.2}" fill="{color}"/>')
    elif kind == "code":
        out.append(f'<rect x="{cx-h*0.74}" y="{cy-h*0.58}" width="{h*1.48}" height="{h*1.16}" rx="{h*0.2}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx-h*0.30} {cy-h*0.26} L{cx-h*0.54} {cy} L{cx-h*0.30} {cy+h*0.26} M{cx+h*0.30} {cy-h*0.26} L{cx+h*0.54} {cy} L{cx+h*0.30} {cy+h*0.26} M{cx+h*0.10} {cy-h*0.34} L{cx-h*0.10} {cy+h*0.34}"))
    elif kind == "generate":
        out.append(P(f"M{cx} {cy-h*0.78} L{cx+h*0.24} {cy-h*0.24} L{cx+h*0.78} {cy} L{cx+h*0.24} {cy+h*0.24} L{cx} {cy+h*0.78} L{cx-h*0.24} {cy+h*0.24} L{cx-h*0.78} {cy} L{cx-h*0.24} {cy-h*0.24} Z", fill="#FFFFFF"))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{h*0.16}" fill="{color}"/>')
    elif kind == "execute":
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{h*0.76}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx-h*0.24} {cy-h*0.36} L{cx+h*0.42} {cy} L{cx-h*0.24} {cy+h*0.36} Z", fill=color))
    elif kind == "diagnose":
        out.append(f'<circle cx="{cx-h*0.12}" cy="{cy-h*0.12}" r="{h*0.52}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx-h*0.34} {cy-h*0.04} L{cx-h*0.16} {cy-h*0.26} L{cx+h*0.02} {cy-h*0.02} L{cx+h*0.18} {cy-h*0.22}", w=sw*0.85))
        out.append(P(f"M{cx+h*0.26} {cy+h*0.26} L{cx+h*0.74} {cy+h*0.74}", w=sw*1.3))
    elif kind == "repair":
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{h*0.74}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx-h*0.36} {cy+h*0.36} L{cx+h*0.18} {cy-h*0.18} M{cx+h*0.08} {cy-h*0.42} A{h*0.28} {h*0.28} 0 1 1 {cx+h*0.42} {cy-h*0.08}", w=sw*1.05))
    elif kind == "oracle":
        out.append(P(f"M{cx} {cy-h*0.78} L{cx+h*0.66} {cy-h*0.48} V{cy+h*0.08} Q{cx+h*0.66} {cy+h*0.58} {cx} {cy+h*0.82} Q{cx-h*0.66} {cy+h*0.58} {cx-h*0.66} {cy+h*0.08} V{cy-h*0.48} Z", fill="#FFFFFF"))
        out.append(P(f"M{cx-h*0.28} {cy+h*0.02} L{cx-h*0.06} {cy+h*0.26} L{cx+h*0.34} {cy-h*0.20}", w=sw*1.15))
    elif kind == "prompt":
        out.append(P(f"M{cx-h*0.72} {cy-h*0.56} H{cx+h*0.72} V{cy+h*0.32} H{cx+h*0.14} L{cx-h*0.22} {cy+h*0.72} V{cy+h*0.32} H{cx-h*0.72} Z", fill="#FFFFFF"))
        out.append(P(f"M{cx-h*0.42} {cy-h*0.22} H{cx+h*0.42} M{cx-h*0.42} {cy+h*0.04} H{cx+h*0.16}", w=sw*0.9))
    elif kind == "ft":
        out.append(f'<rect x="{cx-h*0.72}" y="{cy-h*0.64}" width="{h*1.44}" height="{h*1.28}" rx="{h*0.2}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx-h*0.46} {cy-h*0.30} H{cx+h*0.46} M{cx-h*0.46} {cy} H{cx+h*0.46} M{cx-h*0.46} {cy+h*0.30} H{cx+h*0.46}", w=sw*0.85))
        out.append(f'<circle cx="{cx-h*0.16}" cy="{cy-h*0.30}" r="{h*0.14}" fill="{color}"/><circle cx="{cx+h*0.20}" cy="{cy}" r="{h*0.14}" fill="{color}"/><circle cx="{cx-h*0.06}" cy="{cy+h*0.30}" r="{h*0.14}" fill="{color}"/>')
    elif kind == "rag":
        out.append(f'<ellipse cx="{cx-h*0.22}" cy="{cy-h*0.42}" rx="{h*0.46}" ry="{h*0.20}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx-h*0.68} {cy-h*0.42} V{cy+h*0.36} C{cx-h*0.68} {cy+h*0.54} {cx+h*0.24} {cy+h*0.54} {cx+h*0.24} {cy+h*0.36} V{cy-h*0.42}", fill="#FFFFFF"))
        out.append(f'<circle cx="{cx+h*0.38}" cy="{cy+h*0.18}" r="{h*0.30}" fill="{tint}" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx+h*0.58} {cy+h*0.40} L{cx+h*0.78} {cy+h*0.62}"))
    elif kind == "ma":
        out.append(P(f"M{cx} {cy-h*0.44} L{cx-h*0.48} {cy+h*0.36} M{cx} {cy-h*0.44} L{cx+h*0.48} {cy+h*0.36} M{cx-h*0.48} {cy+h*0.36} H{cx+h*0.48}", w=sw*0.95))
        for px, py in ((cx, cy - h * 0.48), (cx - h * 0.52, cy + h * 0.38), (cx + h * 0.52, cy + h * 0.38)):
            out.append(f'<circle cx="{px}" cy="{py}" r="{h*0.26}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
            out.append(f'<circle cx="{px}" cy="{py}" r="{h*0.10}" fill="{color}"/>')
    elif kind == "other":
        for dx, dy in ((-0.38, -0.38), (0.38, -0.38), (-0.38, 0.38), (0.38, 0.38)):
            fill = color if (dx > 0 and dy < 0) else "#FFFFFF"
            op = 0.28 if fill == color else 1.0
            out.append(f'<rect x="{cx+(dx-0.28)*h}" y="{cy+(dy-0.28)*h}" width="{h*0.56}" height="{h*0.56}" rx="{h*0.12}" fill="{fill}" fill-opacity="{op}" stroke="{color}" stroke-width="{sw*0.9}"/>')
    elif kind == "eye":
        out.append(P(f"M{cx-h*0.78} {cy} Q{cx} {cy-h*0.72} {cx+h*0.78} {cy} Q{cx} {cy+h*0.72} {cx-h*0.78} {cy} Z", fill="#FFFFFF"))
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{h*0.28}" fill="{color}" fill-opacity="0.25" stroke="{color}" stroke-width="{sw}"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{h*0.11}" fill="{color}"/>')
    elif kind == "trace":
        out.append(P(f"M{cx-h*0.52} {cy-h*0.42} H{cx+h*0.08} V{cy+h*0.42} H{cx+h*0.52}", w=sw))
        for px, py in ((cx - h * 0.52, cy - h * 0.42), (cx + h * 0.08, cy), (cx + h * 0.52, cy + h * 0.42)):
            out.append(f'<rect x="{px-h*0.22}" y="{py-h*0.22}" width="{h*0.44}" height="{h*0.44}" rx="{h*0.1}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
    elif kind == "scale":
        out.append(P(f"M{cx} {cy-h*0.72} V{cy+h*0.56} M{cx-h*0.46} {cy+h*0.56} H{cx+h*0.46} M{cx-h*0.64} {cy-h*0.36} H{cx+h*0.64}"))
        out.append(P(f"M{cx-h*0.64} {cy-h*0.36} L{cx-h*0.84} {cy+h*0.14} H{cx-h*0.44} Z M{cx+h*0.64} {cy-h*0.36} L{cx+h*0.44} {cy+h*0.14} H{cx+h*0.84} Z", fill="#FFFFFF"))
    elif kind == "cube":
        out.append(P(f"M{cx} {cy-h*0.76} L{cx+h*0.68} {cy-h*0.38} V{cy+h*0.38} L{cx} {cy+h*0.76} L{cx-h*0.68} {cy+h*0.38} V{cy-h*0.38} Z", fill="#FFFFFF"))
        out.append(P(f"M{cx-h*0.68} {cy-h*0.38} L{cx} {cy} L{cx+h*0.68} {cy-h*0.38} M{cx} {cy} V{cy+h*0.76}"))
        out.append(P(f"M{cx} {cy-h*0.76} L{cx+h*0.68} {cy-h*0.38} L{cx} {cy} L{cx-h*0.68} {cy-h*0.38} Z", fill=color, op=0.2))
    elif kind == "world":
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{h*0.72}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{h*0.34}" ry="{h*0.72}" fill="none" stroke="{color}" stroke-width="{sw*0.85}"/>')
        out.append(P(f"M{cx-h*0.70} {cy} H{cx+h*0.70}", w=sw*0.85))
    elif kind == "diffusion":
        out.append(f'<rect x="{cx-h*0.72}" y="{cy-h*0.58}" width="{h*1.44}" height="{h*1.16}" rx="{h*0.2}" fill="#FFFFFF" stroke="{color}" stroke-width="{sw}"/>')
        out.append(P(f"M{cx} {cy-h*0.58} V{cy+h*0.58}", w=sw*0.8))
        for dx, dy in ((-0.46, -0.28), (-0.24, -0.10), (-0.48, 0.14), (-0.22, 0.30), (-0.36, 0.0)):
            out.append(f'<circle cx="{cx+dx*h}" cy="{cy+dy*h}" r="{h*0.07}" fill="{color}"/>')
        out.append(P(f"M{cx+h*0.14} {cy+h*0.26} Q{cx+h*0.34} {cy-h*0.26} {cx+h*0.56} {cy-h*0.18}", w=sw))
    return "".join(out)


def flow_chevron(x, y, scale=1.0):
    w = 38 * scale
    h = 24 * scale
    return (
        f'<g filter="url(#soft-sh)">'
        f'<path d="M{x} {y-h*0.46} H{x+w*0.52} V{y-h*0.92} L{x+w} {y} L{x+w*0.52} {y+h*0.92} V{y+h*0.46} H{x} Z" '
        f'fill="url(#flow-grad)"/></g>'
    )


def lab_badge(lab, cx, cy, r=11):
    """Distinctive vector monogram/emblem for model lab or domain."""
    styles = {
        "openai": ("#10A37F", "#E6F7F2", "O"),
        "google": ("#2563EB", "#E8F0FE", "G"),
        "meta": ("#0668E1", "#E7F1FD", "M"),
        "anthropic": ("#C96442", "#FAECE7", "A"),
        "qwen": ("#615CED", "#EEEDFD", "Q"),
        "deepseek": ("#1D4ED8", "#E8EEFB", "D"),
        "nvidia": ("#5B9A00", "#EEF7E0", "N"),
        "stability": ("#7C3AED", "#F2EBFE", "S"),
        "wayve": ("#0F766E", "#E2F3EF", "W"),
        "mistral": ("#EA580C", "#FEF0E6", "M"),
        "academic": ("#475569", "#EEF2F6", "★"),
        "ads": (ADS_C, ADS_BG, "AD"),
        "uav": (UAV_C, UAV_BG, "UA"),
        "rob": (ROB_C, ROB_BG, "RB"),
    }
    fg, bg, glyph = styles.get(lab, ("#334155", "#EEF2F6", "•"))
    fs = r * (0.86 if len(glyph) == 1 else 0.68)
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}" stroke="{fg}" stroke-width="1.4"/>'
        f'<text x="{cx}" y="{cy + fs*0.36}" text-anchor="middle" class="sans" font-size="{fs:.1f}" font-weight="800" fill="{fg}">{esc(glyph)}</text>'
    )


def brand_tile(x, y, w, h, name, scope_label, color, tint, kind):
    """Custom vector brand emblem tile for Simulators & Datasets panel."""
    cx, cy = x + 24, y + h / 2
    mark = [f'<rect x="{cx-14}" y="{cy-14}" width="28" height="28" rx="8" fill="{tint}" stroke="{color}" stroke-width="1.2"/>']
    if kind == "ring":
        mark.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="{color}" stroke-width="2.2"/><circle cx="{cx}" cy="{cy}" r="2.6" fill="{color}"/>')
    elif kind == "lanes":
        mark.append(f'<path d="M{cx-8} {cy+6} L{cx-3} {cy-6} M{cx} {cy+6} L{cx+5} {cy-6} M{cx-9} {cy} H{cx+8}" stroke="{color}" stroke-width="2" stroke-linecap="round"/>')
    elif kind == "drone":
        mark.append(f'<path d="M{cx-7} {cy-7} L{cx+7} {cy+7} M{cx+7} {cy-7} L{cx-7} {cy+7}" stroke="{color}" stroke-width="2"/><circle cx="{cx-7}" cy="{cy-7}" r="2.8" fill="{color}"/><circle cx="{cx+7}" cy="{cy-7}" r="2.8" fill="{color}"/><circle cx="{cx-7}" cy="{cy+7}" r="2.8" fill="{color}"/><circle cx="{cx+7}" cy="{cy+7}" r="2.8" fill="{color}"/>')
    elif kind == "wing":
        mark.append(f'<path d="M{cx} {cy-8} L{cx+9} {cy+7} L{cx} {cy+3} L{cx-9} {cy+7} Z" fill="{color}"/>')
    elif kind == "arm":
        mark.append(f'<path d="M{cx-7} {cy+7} H{cx+3} M{cx-3} {cy+7} L{cx-5} {cy-2} L{cx+4} {cy-6}" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round"/><circle cx="{cx+5}" cy="{cy-6}" r="2.4" fill="{color}"/>')
    elif kind == "radar":
        mark.append(f'<path d="M{cx-7} {cy+5} A9 9 0 0 1 {cx+7} {cy+5} M{cx-4} {cy+5} A5 5 0 0 1 {cx+4} {cy+5}" fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round"/><circle cx="{cx}" cy="{cy+6}" r="2.2" fill="{color}"/>')
    else:
        mark.append(f'<path d="M{cx} {cy-8} L{cx+8} {cy} L{cx} {cy+8} L{cx-8} {cy} Z" fill="none" stroke="{color}" stroke-width="2"/>')
    return (
        f'<g filter="url(#soft-sh)">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="#E2ECEA" stroke-width="1.2"/>'
        f'{"".join(mark)}'
        f'<text x="{x+45}" y="{y+22}" class="sans" font-size="13" font-weight="800" fill="{INK}">{esc(name)}</text>'
        f'<text x="{x+45}" y="{y+38}" class="sans" font-size="10.5" font-weight="700" fill="{color}">{esc(scope_label)}</text>'
        f"</g>"
    )


def repo_hero(stats):
    """Flagship dark-editorial repository banner (2000 x 720)."""
    core_art = webp_data("testing-core.png", (1080, 760))
    w, h = 2000, 720
    fams = stats["families"]
    doms = stats["domains"]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">',
        "<title id=\"t\">Large Models for Unmanned Autonomous Systems Testing — Living Survey Atlas</title>",
        "<desc id=\"d\">Flagship banner showing corpus statistics (135 studies, 444 classifications, 3+1 domains, 5 model families) and closed-loop testing artwork.</desc>",
        COMMON_DEFS,
        f'<rect width="{w}" height="{h}" rx="24" fill="url(#hero-bg)"/>',
        f'<rect width="{w}" height="{h}" rx="24" fill="url(#hero-grid)"/>',
        f'<rect width="{w}" height="{h}" rx="24" fill="url(#hero-glow-1)"/>',
        f'<rect width="{w}" height="{h}" rx="24" fill="url(#hero-glow-2)"/>',
        f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="23" fill="none" stroke="#2DD4BF" stroke-opacity="0.24" stroke-width="2"/>',
        # Top Eyebrow Pill (generously sized!)
        '<rect x="86" y="62" width="484" height="40" rx="20" fill="#14B8A6" fill-opacity="0.14" stroke="#5EEAD4" stroke-opacity="0.38" stroke-width="1.4"/>',
        '<circle cx="110" cy="82" r="5" fill="#5EEAD4"/>',
        '<text x="126" y="87" class="sans" font-size="14.5" font-weight="700" letter-spacing="1.4" fill="#99F6E4">ACM TOSEM SURVEY COMPANION · LIVING ATLAS</text>',
        # Accent bar separated cleanly from display headline!
        '<rect x="86" y="138" width="6" height="236" rx="3" fill="#2DD4BF"/>',
        '<text x="114" y="192" class="serif" font-size="62" font-weight="700" fill="#F2FAF8">Large Models for</text>',
        '<text x="114" y="270" class="serif" font-size="62" font-weight="700" fill="#F2FAF8">Unmanned Autonomous</text>',
        '<text x="114" y="348" class="serif" font-size="62" font-weight="700" fill="#99F6E4">Systems Testing</text>',
        '<text x="114" y="408" class="sans" font-size="21" fill="#BDD2CE">Evidence-grounded atlas of closed-loop testing workflows, foundation-model adaptations,</text>',
        '<text x="114" y="438" class="sans" font-size="21" fill="#BDD2CE">simulation ecosystems, and trustworthiness guardrails across driving, aerial, and robotic systems.</text>',
    ]
    cards = [
        (str(stats["total"]), "Curated Studies", "2022–2026 table corpus", "#5EEAD4"),
        (str(stats["assignments"]), "RQ Assignments", "Multi-label category paths", "#7DD3FC"),
        (f'{doms["ADS"]}·{doms["UAV"]}·{doms["Robotics"]}', "ADS · UAV · Robotics", f'+{doms["Cross-domain"]} cross-domain studies', "#FCD34D"),
        ("5 Families", "LLM · VLM · MLLM", f'Diffusion ({fams.get("Diffusion Model",6)}) · World ({fams.get("World Model",2)})', "#FDBA74"),
    ]
    cx = 86
    for val, label, sub, col in cards:
        cw = 248
        parts.append(
            f'<rect x="{cx}" y="482" width="{cw}" height="128" rx="16" fill="#FFFFFF" fill-opacity="0.065" stroke="#99F6E4" stroke-opacity="0.24" stroke-width="1.4"/>'
            f'<text x="{cx+22}" y="532" class="serif" font-size="34" font-weight="700" fill="{col}">{esc(val)}</text>'
            f'<text x="{cx+22}" y="564" class="sans" font-size="15.5" font-weight="700" fill="#ECF6F4">{esc(label)}</text>'
            f'<text x="{cx+22}" y="588" class="sans" font-size="13" fill="#9AB5B0">{esc(sub)}</text>'
        )
        cx += cw + 18

    # Bottom lens strip
    pills = [
        ("RQ1 · Testing Workflow (4 stages)", "#14B8A6"),
        ("RQ2 · Model Adaptation (5 families)", "#818CF8"),
        ("RQ3 · Capability, Granularity & Reliability", "#34D399"),
    ]
    px = 86
    for text, col in pills:
        pw = len(text) * 8.4 + 34
        parts.append(
            f'<rect x="{px}" y="636" width="{pw}" height="34" rx="17" fill="#FFFFFF" fill-opacity="0.055" stroke="{col}" stroke-opacity="0.42" stroke-width="1.2"/>'
            f'<circle cx="{px+16}" cy="653" r="4" fill="{col}"/>'
            f'<text x="{px+28}" y="658" class="sans" font-size="13.5" font-weight="600" fill="#DDF0EC">{esc(text)}</text>'
        )
        px += pw + 14

    # Right Showcase Frame
    rx, ry, rw, rh = 1176, 56, 756, 608
    parts.append(
        f'<rect x="{rx-6}" y="{ry-6}" width="{rw+12}" height="{rh+12}" rx="28" fill="#2DD4BF" fill-opacity="0.12"/>'
        f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="24" fill="#F2F7F7" stroke="#99F6E4" stroke-opacity="0.55" stroke-width="2"/>'
        f'{rounded_photo(core_art, rx+14, ry+14, rw-28, rh-82, 18, "hero-core", stroke="none", sw=0, fit="meet")}'
        # Floating corner tags on the showcase
        f'<rect x="{rx+26}" y="{ry+24}" width="184" height="32" rx="16" fill="#0F292C" fill-opacity="0.86"/>'
        f'<text x="{rx+118}" y="{ry+45}" text-anchor="middle" class="sans" font-size="12.5" font-weight="700" fill="#99F6E4">01 · Scenario Synthesis</text>'
        f'<rect x="{rx+rw-214}" y="{ry+24}" width="188" height="32" rx="16" fill="#0F292C" fill-opacity="0.86"/>'
        f'<text x="{rx+rw-120}" y="{ry+45}" text-anchor="middle" class="sans" font-size="12.5" font-weight="700" fill="#7DD3FC">02 · Sim &amp; Field Execution</text>'
        f'<rect x="{rx+26}" y="{ry+rh-112}" width="184" height="32" rx="16" fill="#0F292C" fill-opacity="0.86"/>'
        f'<text x="{rx+118}" y="{ry+rh-91}" text-anchor="middle" class="sans" font-size="12.5" font-weight="700" fill="#FCD34D">03 · Root-Cause Diagnosis</text>'
        f'<rect x="{rx+rw-214}" y="{ry+rh-112}" width="188" height="32" rx="16" fill="#0F292C" fill-opacity="0.86"/>'
        f'<text x="{rx+rw-120}" y="{ry+rh-91}" text-anchor="middle" class="sans" font-size="12.5" font-weight="700" fill="#FDBA74">04 · Automated Repair</text>'
        # Clean bottom caption bar inside showcase card with generous padding
        f'<rect x="{rx+18}" y="{ry+rh-62}" width="{rw-36}" height="46" rx="12" fill="#0D2629"/>'
        f'<text x="{rx+rw/2}" y="{ry+rh-34}" text-anchor="middle" class="sans" font-size="14" font-weight="700" fill="#E6F7F4">'
        f'Closed-Loop Testing Engine:  Generate  →  Execute  →  Diagnose  →  Repair  (ADS · UAV · Robotics)</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def concept_panorama(stats):
    """Tri-domain closed-loop concept panorama matching top-venue survey openers (1720 x 880)."""
    ads_art = webp_data("domain-ads.png", (420, 420))
    uav_art = webp_data("domain-uav.png", (420, 420))
    rob_art = webp_data("domain-robotics.png", (420, 420))
    w, h = 1720, 880
    t = stats["tables"]
    fams = stats["families"]
    doms = stats["domains"]

    parts = [
        artboard_open(
            w, h,
            "Closed-Loop Large-Model Testing Panorama Across Autonomous Driving, UAV, and Robotics",
            "Three-stage conceptual panorama showing multimodal testing inputs, foundation-model testing engine across 5 model families and 4 closed-loop testing stages, and tri-domain UAS assurance deliverables.",
        ),
        header_block(
            "CONCEPTUAL OVERVIEW · CLOSED-LOOP TESTING PARADIGM",
            "From Multimodal Specifications to Closed-Loop Autonomous System Assurance",
            "Large models act as testing instruments — synthesizing critical scenarios, executing oracles, diagnosing root causes, and repairing systems.",
            right_badge=f'{stats["total"]} Curated Studies · 3 Unmanned Domains',
            w=w,
        ),
    ]

    # Column 1: INPUTS (x=44..444, w=400, y=132..790, h=658)
    x1, y0, w1, ch = 44, 132, 400, 658
    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{x1}" y="{y0}" width="{w1}" height="{ch}" rx="18" fill="{BLUE_B}" stroke="#BCD8E8" stroke-width="1.5"/>'
        f'<path d="M{x1} {y0+18} Q{x1} {y0} {x1+18} {y0} H{x1+w1-18} Q{x1+w1} {y0} {x1+w1} {y0+18} V{y0+58} H{x1} Z" fill="{BLUE_H}"/>'
        f'<text x="{x1+w1/2}" y="{y0+37}" text-anchor="middle" class="serif" font-size="22" font-weight="700" fill="#FFFFFF">1 · Testing Inputs &amp; Artifacts</text>'
        f"</g>"
    )
    inputs = [
        ("doc", "Rules & Requirements", "Traffic laws, ODDs, safety specs"),
        ("sensor", "Sensor Streams", "LiDAR, RGB-D, Radar, IMU/GNSS"),
        ("video", "Scene & Flight Video", "Dashcam, FPV, manipulation clips"),
        ("logs", "Execution & Crash Logs", "NHTSA records, telemetry traces"),
        ("map", "Maps & 3D Ontologies", "HD lane graphs, 3D scene graphs"),
        ("code", "DSL & Control Code", "Scenic, OpenSCENARIO, planners"),
    ]
    for idx, (ic, title, sub) in enumerate(inputs):
        col, row = idx % 2, idx // 2
        cx = x1 + 18 + col * 186
        cy = y0 + 78 + row * 186
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{cx}" y="{cy}" width="176" height="170" rx="14" fill="#FFFFFF" stroke="#D2E5F0" stroke-width="1.2"/>'
            f'{duotone_icon(ic, cx+88, cy+52, 46, BLUE_H, BLUE_B)}'
            f'<text x="{cx+88}" y="{cy+114}" text-anchor="middle" class="serif" font-size="14.5" font-weight="700" fill="{INK}">{esc(title)}</text>'
            f'<text x="{cx+88}" y="{cy+136}" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">{esc(sub[:22])}</text>'
            f'<text x="{cx+88}" y="{cy+152}" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">{esc(sub[22:].lstrip())}</text>'
            f"</g>"
        )
    # Fix clean 2-line wrapping for input subtitles
    parts.pop()  # undo last and re-render inputs cleanly with explicit 2-line tuples!
    # Wait: let's render all 6 inputs cleanly with explicit line1/line2 so no word is ever split mid-word!
    parts = parts[:-5]
    inputs_clean = [
        ("doc", "Rules & Specs", "Traffic laws, flight rules", "& formal ODD contracts"),
        ("sensor", "Sensor Streams", "LiDAR point clouds, RGB-D", "radar & IMU telemetry"),
        ("video", "Scene Video", "Driving dashcams, aerial", "FPV & manipulation clips"),
        ("logs", "Crash & Run Logs", "Accident reports, flight", "anomalies & trace logs"),
        ("map", "Maps & 3D Graphs", "HD road topologies &", "3D spatial ontologies"),
        ("code", "DSL & Policy Code", "Scenic, OpenSCENARIO", "& controller source"),
    ]
    for idx, (ic, title, l1, l2) in enumerate(inputs_clean):
        col, row = idx % 2, idx // 2
        cx = x1 + 18 + col * 188
        cy = y0 + 78 + row * 188
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{cx}" y="{cy}" width="176" height="172" rx="14" fill="#FFFFFF" stroke="#D2E5F0" stroke-width="1.2"/>'
            f'{duotone_icon(ic, cx+88, cy+52, 46, BLUE_H, BLUE_B)}'
            f'<text x="{cx+88}" y="{cy+114}" text-anchor="middle" class="serif" font-size="15" font-weight="700" fill="{INK}">{esc(title)}</text>'
            f'<text x="{cx+88}" y="{cy+136}" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">{esc(l1)}</text>'
            f'<text x="{cx+88}" y="{cy+153}" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">{esc(l2)}</text>'
            f"</g>"
        )

    parts.append(flow_chevron(452, 456, 1.05))

    # Column 2: FOUNDATION-MODEL TESTING ENGINE (x=500..1072, w=572)
    x2, w2 = 500, 572
    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{x2}" y="{y0}" width="{w2}" height="{ch}" rx="18" fill="{AMBER_B}" stroke="#EBC9A2" stroke-width="1.5"/>'
        f'<path d="M{x2} {y0+18} Q{x2} {y0} {x2+18} {y0} H{x2+w2-18} Q{x2+w2} {y0} {x2+w2} {y0+18} V{y0+58} H{x2} Z" fill="{AMBER_H}"/>'
        f'<text x="{x2+w2/2}" y="{y0+37}" text-anchor="middle" class="serif" font-size="22" font-weight="700" fill="#FFFFFF">2 · Foundation-Model Testing Engine</text>'
        f"</g>"
    )
    # 5 Model Family cards (top 3 + middle 2)
    top_models = [
        ("cube", "LLM", f'{fams.get("LLM",108)} studies', "Symbolic, DSL & code", GOLD_H, GOLD_B),
        ("eye", "VLM", f'{fams.get("VLM",14)} studies', "Visual scene & oracle", AMBER_H, AMBER_B),
        ("other", "MLLM", f'{fams.get("MLLM",9)} studies', "Omni-sensor reasoning", COPPER_H, COPPER_B),
    ]
    for idx, (ic, name, badge, role, col, bg) in enumerate(top_models):
        mx = x2 + 18 + idx * 182
        my = y0 + 76
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{mx}" y="{my}" width="172" height="148" rx="14" fill="#FFFFFF" stroke="#EBD2B4" stroke-width="1.2"/>'
            f'{duotone_icon(ic, mx+40, my+44, 38, col, bg)}'
            f'<text x="{mx+74}" y="{my+40}" class="serif" font-size="18" font-weight="700" fill="{INK}">{esc(name)}</text>'
            f'<rect x="{mx+74}" y="{my+50}" width="82" height="22" rx="11" fill="{bg}"/>'
            f'<text x="{mx+115}" y="{my+65}" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" fill="{col}">{esc(badge)}</text>'
            f'<text x="{mx+86}" y="{my+112}" text-anchor="middle" class="sans" font-size="12" font-weight="600" fill="{INK_2}">{esc(role)}</text>'
            f'<text x="{mx+86}" y="{my+132}" text-anchor="middle" class="sans" font-size="11" fill="{INK_3}">Foundation backbone</text>'
            f"</g>"
        )
    mid_models = [
        ("diffusion", "Diffusion Models", f'{fams.get("Diffusion Model",6)} studies', "Controllable trajectory & sensor denoising", CERULEAN_H, CERULEAN_B),
        ("world", "World Models", f'{fams.get("World Model",2)} studies', "Action-conditioned future rollout & dynamics", INDIGO_H, INDIGO_B),
    ]
    for idx, (ic, name, badge, role, col, bg) in enumerate(mid_models):
        mx = x2 + 18 + idx * 274
        my = y0 + 238
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{mx}" y="{my}" width="262" height="118" rx="14" fill="#FFFFFF" stroke="#D5E3F0" stroke-width="1.2"/>'
            f'{duotone_icon(ic, mx+42, my+48, 40, col, bg)}'
            f'<text x="{mx+78}" y="{my+40}" class="serif" font-size="17" font-weight="700" fill="{INK}">{esc(name)}</text>'
            f'<rect x="{mx+78}" y="{my+50}" width="86" height="22" rx="11" fill="{bg}"/>'
            f'<text x="{mx+121}" y="{my+65}" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" fill="{col}">{esc(badge)}</text>'
            f'<text x="{mx+131}" y="{my+98}" text-anchor="middle" class="sans" font-size="11.8" font-weight="600" fill="{INK_2}">{esc(role)}</text>'
            f"</g>"
        )

    # Bottom inside Column 2: Closed-Loop Testing Workflow + RQ2 Adaptation Stack
    wy = y0 + 372
    parts.append(
        f'<g filter="url(#soft-sh)">'
        f'<rect x="{x2+18}" y="{wy}" width="536" height="268" rx="15" fill="#FFFFFF" stroke="#E5C9A8" stroke-width="1.4"/>'
        f'<text x="{x2+34}" y="{wy+30}" class="serif" font-size="15.5" font-weight="700" fill="{INK}">Testing Lifecycle (RQ1) &amp; Adaptation</text>'
        f'<text x="{x2+536}" y="{wy+30}" text-anchor="end" class="sans" font-size="11.5" font-weight="700" fill="{AMBER_H}">444 multi-label links</text>'
        f"</g>"
    )
    stages = [
        ("generate", "Scenario Gen.", t.get("Test Scenario Generation", 87), TEAL_H, TEAL_B),
        ("execute", "Execution", t.get("Test Execution", 13), BLUE_H, BLUE_B),
        ("diagnose", "Diagnosis", t.get("Fault Localization and Diagnosis", 10), AMBER_H, AMBER_B),
        ("repair", "Test Repair", t.get("Test Repair", 13), EMERALD_H, EMERALD_B),
    ]
    for idx, (ic, label, cnt, col, bg) in enumerate(stages):
        sx = x2 + 32 + idx * 129
        sy = wy + 48
        parts.append(
            f'<rect x="{sx}" y="{sy}" width="118" height="106" rx="12" fill="{bg}" stroke="{col}" stroke-opacity="0.3" stroke-width="1.2"/>'
            f'{duotone_icon(ic, sx+59, sy+34, 30, col, "#FFFFFF")}'
            f'<text x="{sx+59}" y="{sy+74}" text-anchor="middle" class="sans" font-size="12" font-weight="700" fill="{INK}">{esc(label)}</text>'
            f'<text x="{sx+59}" y="{sy+93}" text-anchor="middle" class="sans" font-size="11.5" font-weight="800" fill="{col}">{cnt} studies</text>'
        )
        if idx < 3:
            ax = sx + 120
            ay = sy + 53
            parts.append(f'<path d="M{ax} {ay} H{ax+7}" stroke="{CORAL}" stroke-width="2.4" stroke-linecap="round"/><path d="M{ax+4} {ay-4} L{ax+9} {ay} L{ax+4} {ay+4}" fill="none" stroke="{CORAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')

    # RQ2 technique strip inside workflow card
    parts.append(f'<line x1="{x2+34}" y1="{wy+172}" x2="{x2+538}" y2="{wy+172}" stroke="#EFE4D6" stroke-width="1.2"/>')
    parts.append(f'<text x="{x2+36}" y="{wy+194}" class="sans" font-size="11.5" font-weight="700" letter-spacing="0.8" fill="{VIOLET_H}">ADAPTATION &amp; SUPPORT TECHNIQUES (RQ2)</text>')
    techs = [
        ("Prompting", t.get("Prompt Engineering", 99)),
        ("RAG", t.get("Retrieval-Augmented Generation", 17)),
        ("Multi-Agent", t.get("Multi-Agent Collaboration", 15)),
        ("Fine-Tuning", t.get("Fine-Tuning", 13)),
        ("Tool / Formal", t.get("Other Techniques", 24)),
    ]
    tx = x2 + 30
    for name, cnt in techs:
        label = f"{name} · {cnt}"
        tw = len(label) * 6.0 + 16
        parts.append(
            f'<rect x="{tx}" y="{wy+208}" width="{tw:.1f}" height="28" rx="14" fill="{VIOLET_B}" stroke="#D5C8F0" stroke-width="1"/>'
            f'<text x="{tx+tw/2:.1f}" y="{wy+226}" text-anchor="middle" class="sans" font-size="10.8" font-weight="700" fill="{VIOLET_H}">{esc(label)}</text>'
        )
        tx += tw + 5.5

    parts.append(flow_chevron(1080, 456, 1.05))

    # Column 3: TRI-DOMAIN UAS & DELIVERABLES (x=1128..1676, w=548)
    x3, w3 = 1128, 548
    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{x3}" y="{y0}" width="{w3}" height="{ch}" rx="18" fill="{EMERALD_B}" stroke="#B7DFD2" stroke-width="1.5"/>'
        f'<path d="M{x3} {y0+18} Q{x3} {y0} {x3+18} {y0} H{x3+w3-18} Q{x3+w3} {y0} {x3+w3} {y0+18} V{y0+58} H{x3} Z" fill="{EMERALD_H}"/>'
        f'<text x="{x3+w3/2}" y="{y0+37}" text-anchor="middle" class="serif" font-size="22" font-weight="700" fill="#FFFFFF">3 · Tri-Domain UAS &amp; Assurance Outputs</text>'
        f"</g>"
    )
    # 3 Isometric Domain Cards (1:1 square images, uncropped!)
    dom_cards = [
        (ads_art, "Autonomous Driving", f'{doms["ADS"]} studies', ADS_C, ADS_BG, "pan-ads"),
        (uav_art, "Uncrewed Aerial (UAV)", f'{doms["UAV"]} studies', UAV_C, UAV_BG, "pan-uav"),
        (rob_art, "Robotic Systems", f'{doms["Robotics"]} studies', ROB_C, ROB_BG, "pan-rob"),
    ]
    for idx, (art, dname, cnt, col, bg, cid) in enumerate(dom_cards):
        dx = x3 + 18 + idx * 174
        dy = y0 + 76
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{dx}" y="{dy}" width="164" height="224" rx="14" fill="#FFFFFF" stroke="#CBE5DC" stroke-width="1.2"/>'
            f'{rounded_photo(art, dx+10, dy+10, 144, 144, 10, cid, stroke="#EEF4F2", sw=1.5, fit="meet")}'
            f'<text x="{dx+82}" y="{dy+176}" text-anchor="middle" class="serif" font-size="13.5" font-weight="700" fill="{INK}">{esc(dname)}</text>'
            f'<rect x="{dx+34}" y="{dy+188}" width="96" height="24" rx="12" fill="{bg}"/>'
            f'<text x="{dx+82}" y="{dy+204}" text-anchor="middle" class="sans" font-size="11.5" font-weight="800" fill="{col}">{esc(cnt)}</text>'
            f"</g>"
        )

    # 2x2 Assurance Output Cards
    outputs = [
        ("generate", "Safety-Critical Scenarios", "Corner-case trajectories, adversarial", "traffic & physical task environments"),
        ("oracle", "Grounded Test Oracles", "Metamorphic rules, safety contracts", "& VLM failure monitors"),
        ("diagnose", "Root-Cause Fault Reports", "Hazard attribution across logs,", "video frames & module boundaries"),
        ("repair", "Verified System Repairs", "Online recovery plans, controller", "patches & drone config fixes"),
    ]
    for idx, (ic, title, l1, l2) in enumerate(outputs):
        col, row = idx % 2, idx // 2
        ox = x3 + 18 + col * 260
        oy = y0 + 318 + row * 162
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{ox}" y="{oy}" width="252" height="148" rx="14" fill="#FFFFFF" stroke="#C8E4DA" stroke-width="1.2"/>'
            f'{duotone_icon(ic, ox+32, oy+44, 32, EMERALD_H, EMERALD_B)}'
            f'<text x="{ox+58}" y="{oy+41}" class="serif" font-size="14" font-weight="700" fill="{INK}">{esc(title)}</text>'
            f'<text x="{ox+58}" y="{oy+60}" class="sans" font-size="10.8" font-weight="700" fill="{EMERALD_H}">RQ1 + RQ3 Evidence</text>'
            f'<text x="{ox+20}" y="{oy+100}" class="sans" font-size="11.8" fill="{INK_2}">{esc(l1)}</text>'
            f'<text x="{ox+20}" y="{oy+119}" class="sans" font-size="11.8" fill="{INK_2}">{esc(l2)}</text>'
            f"</g>"
        )

    # Closed-loop feedback arc along the bottom
    parts.append(
        f'<path d="M 1402 794 V 826 H 244 V 796" fill="none" stroke="{CORAL}" stroke-width="2.4" stroke-dasharray="8 6" stroke-linecap="round"/>'
        f'<path d="M 237 805 L 244 794 L 251 805" fill="none" stroke="{CORAL}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="570" y="810" width="580" height="30" rx="15" fill="#FFF3F0" stroke="#F3C1B8" stroke-width="1.2"/>'
        f'<text x="860" y="830" text-anchor="middle" class="sans" font-size="12" font-weight="700" fill="#C44936">'
        f'↺  Closed-Loop Iterative Refinement: Counterexamples, Failure Traces &amp; Repair Feedback</text>'
        f'<text x="44" y="864" class="sans" font-size="11.5" fill="{INK_3}">Source: Curated UAS Testing Atlas ({stats["total"]} unique studies, {stats["assignments"]} classification links; +{doms["Cross-domain"]} cross-domain studies span multiple columns).</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def survey_overview(stats):
    """Nested model-family architecture & testing ecosystem (1760 x 1060)."""
    diff_art = webp_data("model-diffusion.png", (640, 480))
    world_art = webp_data("model-world.png", (640, 480))
    w, h = 1760, 1060
    t = stats["tables"]
    fams = stats["families"]

    parts = [
        artboard_open(
            w, h,
            "Nested Foundation-Model Architecture for Unmanned Autonomous Systems Testing",
            "Inputs feed nested large-model families (Multimodal LLMs, Vision-Language Models, Large Language Models, Diffusion Models, and World Models) that drive the UAS testing workflow on shared simulators and datasets to produce trustworthy assurance evidence.",
        ),
        header_block(
            "SYSTEM ARCHITECTURE · MODEL FAMILIES & TESTING ECOSYSTEM",
            "Large-Model Architecture for Unmanned Autonomous Systems Testing",
            "Modality nesting across language, vision-language, multimodal, diffusion, and world models — coupled with simulators, datasets, and RQ3 guardrails.",
            right_badge="5 Foundation Families · 21+ Platforms",
            w=w,
        ),
    ]

    # Left Rail: Inputs (y=132..552) + Outputs (y=572..992)
    lx, lw = 44, 214
    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{lx}" y="132" width="{lw}" height="420" rx="16" fill="#EDF3F5" stroke="#CFDFE4" stroke-width="1.4"/>'
        f'<text x="{lx+20}" y="168" class="serif" font-size="21" font-weight="700" fill="{INK}">Inputs</text>'
        f'<text x="{lx+lw-18}" y="166" text-anchor="end" class="sans" font-size="11" font-weight="700" fill="{BLUE_H}">6 modalities</text>'
        f"</g>"
    )
    in_rows = [
        ("doc", "TXT", "Requirements & Rules", BLUE_H, BLUE_B),
        ("logs", "LOG", "Execution & Crash Logs", TEAL_H, TEAL_B),
        ("sensor", "SNS", "LiDAR / Radar / IMU", CERULEAN_H, CERULEAN_B),
        ("video", "VID", "Driving & Flight Video", AMBER_H, AMBER_B),
        ("map", "MAP", "HD Maps & 3D Graphs", EMERALD_H, EMERALD_B),
        ("code", "ACT", "DSL & Control Actions", VIOLET_H, VIOLET_B),
    ]
    for idx, (ic, tag, label, col, bg) in enumerate(in_rows):
        ry = 186 + idx * 59
        parts.append(
            f'<rect x="{lx+12}" y="{ry}" width="{lw-24}" height="50" rx="10" fill="#FFFFFF" stroke="#DCE7EA" stroke-width="1"/>'
            f'{duotone_icon(ic, lx+34, ry+25, 24, col, bg)}'
            f'<text x="{lx+56}" y="{ry+21}" class="mono" font-size="10" font-weight="700" fill="{col}">{tag}</text>'
            f'<text x="{lx+56}" y="{ry+38}" class="sans" font-size="12" font-weight="700" fill="{INK}">{esc(label)}</text>'
        )

    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{lx}" y="572" width="{lw}" height="420" rx="16" fill="#EDF3F5" stroke="#CFDFE4" stroke-width="1.4"/>'
        f'<text x="{lx+20}" y="608" class="serif" font-size="21" font-weight="700" fill="{INK}">Outputs</text>'
        f'<text x="{lx+lw-18}" y="606" text-anchor="end" class="sans" font-size="11" font-weight="700" fill="{EMERALD_H}">Deliverables</text>'
        f"</g>"
    )
    out_rows = [
        ("generate", "Scenario Programs", "Executable DSL & scenes", TEAL_H, TEAL_B),
        ("oracle", "Test Oracles", "Contracts & VLM checks", BLUE_H, BLUE_B),
        ("diagnose", "Fault Reports", "Root-cause attribution", AMBER_H, AMBER_B),
        ("repair", "System Repairs", "Patches & recovery plans", EMERALD_H, EMERALD_B),
        ("scale", "Assurance Metrics", "Criticality & fidelity scores", VIOLET_H, VIOLET_B),
    ]
    for idx, (ic, label, sub, col, bg) in enumerate(out_rows):
        ry = 626 + idx * 70
        parts.append(
            f'<rect x="{lx+12}" y="{ry}" width="{lw-24}" height="60" rx="10" fill="#FFFFFF" stroke="#DCE7EA" stroke-width="1"/>'
            f'{duotone_icon(ic, lx+34, ry+30, 25, col, bg)}'
            f'<text x="{lx+56}" y="{ry+25}" class="sans" font-size="12.5" font-weight="700" fill="{INK}">{esc(label)}</text>'
            f'<text x="{lx+56}" y="{ry+43}" class="sans" font-size="10.8" fill="{INK_2}">{esc(sub)}</text>'
        )

    parts.append(flow_chevron(264, 530, 0.9))

    # Center Board: Large Models for Testing (x=306..1250, w=944, y=132..992, h=860)
    cx0, cw = 306, 944
    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{cx0}" y="132" width="{cw}" height="860" rx="20" fill="#FCF6EC" stroke="#E7D5BA" stroke-width="1.6"/>'
        f'<text x="{cx0+cw/2}" y="172" text-anchor="middle" class="serif" font-size="25" font-weight="700" fill="{INK}">Foundation Models as Testing Instruments</text>'
        # Top Testing Workflow Bar
        f'<rect x="{cx0+22}" y="190" width="{cw-44}" height="88" rx="14" fill="#F2E9DA" stroke="#DFCDAE" stroke-width="1.2"/>'
        f'<text x="{cx0+cw/2}" y="214" text-anchor="middle" class="sans" font-size="11.5" font-weight="800" letter-spacing="1.1" fill="#8A5418">UAS TESTING WORKFLOW TASKS (RQ1)</text>'
        f"</g>"
    )
    wf_items = [
        ("generate", "Scenario Gen.", f'{t.get("Test Scenario Generation",87)}'),
        ("execute", "Test Execution", f'{t.get("Test Execution",13)}'),
        ("diagnose", "Fault Diagnosis", f'{t.get("Fault Localization and Diagnosis",10)}'),
        ("repair", "Test Repair", f'{t.get("Test Repair",13)}'),
        ("oracle", "Oracle Synth.", "9+"),
    ]
    for idx, (ic, name, cnt) in enumerate(wf_items):
        wx = cx0 + 36 + idx * 178
        parts.append(
            f'<rect x="{wx}" y="226" width="168" height="40" rx="10" fill="#FFFFFF" stroke="#E4D2B5" stroke-width="1"/>'
            f'{duotone_icon(ic, wx+22, 246, 20, AMBER_H, AMBER_B)}'
            f'<text x="{wx+40}" y="251" class="sans" font-size="11.8" font-weight="700" fill="{INK}">{esc(name)}</text>'
            f'<text x="{wx+158}" y="251" text-anchor="end" class="sans" font-size="11" font-weight="800" fill="{AMBER_H}">{esc(cnt)}</text>'
        )

    # Pillar 1: Nested MLLM > VLM > LLM (x=328..698, w=370, y=296..972, h=676)
    p1x, p1w = 328, 370
    parts.append(
        f'<rect x="{p1x}" y="296" width="{p1w}" height="676" rx="16" fill="#F7D5B3" stroke="#DFA874" stroke-width="1.4"/>'
        f'<text x="{p1x+p1w/2}" y="328" text-anchor="middle" class="serif" font-size="20" font-weight="700" fill="{INK}">Multimodal LLMs</text>'
        f'<text x="{p1x+p1w/2}" y="347" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" fill="{COPPER_H}">MLLM · {fams.get("MLLM",9)} studies · Omni-modal fusion</text>'
    )
    for i, tag in enumerate(["TXT", "LOG", "SNS", "VID", "MAP", "ACT"]):
        tx = p1x + 25 + i * 54
        parts.append(f'<rect x="{tx}" y="358" width="46" height="22" rx="6" fill="#FFFFFF" fill-opacity="0.88"/><text x="{tx+23}" y="373" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{COPPER_H}">{tag}</text>')

    # VLM shell
    parts.append(
        f'<rect x="{p1x+16}" y="394" width="{p1w-32}" height="290" rx="14" fill="#FCE7CF" stroke="#E5B98A" stroke-width="1.3"/>'
        f'<text x="{p1x+p1w/2}" y="423" text-anchor="middle" class="serif" font-size="18.5" font-weight="700" fill="{INK}">Vision-Language Models</text>'
        f'<text x="{p1x+p1w/2}" y="441" text-anchor="middle" class="sans" font-size="11" font-weight="700" fill="{AMBER_H}">VLM · {fams.get("VLM",14)} studies · Visual-text grounding</text>'
    )
    for i, tag in enumerate(["TXT", "IMG / VID", "BEV / MAP"]):
        tx = p1x + 48 + i * 96
        parts.append(f'<rect x="{tx}" y="450" width="84" height="22" rx="6" fill="#FFFFFF" fill-opacity="0.9"/><text x="{tx+42}" y="465" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{AMBER_H}">{tag}</text>')

    # LLM core shell
    parts.append(
        f'<rect x="{p1x+32}" y="486" width="{p1w-64}" height="182" rx="12" fill="#FFF6E9" stroke="#E7C79C" stroke-width="1.3"/>'
        f'<text x="{p1x+p1w/2}" y="514" text-anchor="middle" class="serif" font-size="17.5" font-weight="700" fill="{INK}">Large Language Models</text>'
        f'<text x="{p1x+p1w/2}" y="532" text-anchor="middle" class="sans" font-size="11" font-weight="700" fill="{GOLD_H}">LLM · {fams.get("LLM",108)} studies · Symbolic &amp; code reasoning</text>'
    )
    for i, tag in enumerate(["TEXT / RULES", "DSL / CODE", "LOGS"]):
        tx = p1x + 48 + i * 94
        parts.append(f'<rect x="{tx}" y="544" width="86" height="22" rx="6" fill="#FFFFFF" stroke="#EAD3B2" stroke-width="1"/><text x="{tx+43}" y="559" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{GOLD_H}">{tag}</text>')
    parts.append(
        f'<rect x="{p1x+42}" y="580" width="{p1w-84}" height="74" rx="10" fill="#FFFFFF" stroke="#DFBE93" stroke-width="1.4"/>'
        f'<text x="{p1x+p1w/2}" y="605" text-anchor="middle" class="serif" font-size="15.5" font-weight="700" fill="{INK}">Transformer Backbone</text>'
        f'<text x="{p1x+p1w/2}" y="624" text-anchor="middle" class="sans" font-size="10" fill="{INK_2}">Self-Attention · CoT · Tool-Calling · Decoding</text>'
        f'<text x="{p1x+p1w/2}" y="641" text-anchor="middle" class="mono" font-size="9.2" fill="{COPPER_H}">GPT-4o · Claude 4 · Llama 3 · Qwen2.5 · R1</text>'
    )

    # Bottom inside Pillar 1: Adaptation & Support (RQ2)
    parts.append(
        f'<rect x="{p1x+16}" y="698" width="{p1w-32}" height="258" rx="13" fill="#FFFFFF" stroke="#E2B686" stroke-width="1.3"/>'
        f'<text x="{p1x+34}" y="726" class="serif" font-size="16.5" font-weight="700" fill="{INK}">Adaptation &amp; Grounding (RQ2)</text>'
    )
    rq2_bars = [
        ("prompt", "Prompt Engineering", t.get("Prompt Engineering", 99)),
        ("other", "Tool & Formal Aug.", t.get("Other Techniques", 24)),
        ("rag", "Retrieval (RAG)", t.get("Retrieval-Augmented Generation", 17)),
        ("ma", "Multi-Agent Systems", t.get("Multi-Agent Collaboration", 15)),
        ("ft", "Fine-Tuning (LoRA/Full)", t.get("Fine-Tuning", 13)),
    ]
    for idx, (ic, label, cnt) in enumerate(rq2_bars):
        by = 742 + idx * 41
        bw = max(14, int(110 * cnt / 99))
        parts.append(
            f'{duotone_icon(ic, p1x+38, by+12, 20, VIOLET_H, VIOLET_B)}'
            f'<text x="{p1x+56}" y="{by+17}" class="sans" font-size="12" font-weight="700" fill="{INK}">{esc(label)}</text>'
            f'<rect x="{p1x+212}" y="{by+5}" width="110" height="14" rx="7" fill="#F1EEF9"/>'
            f'<rect x="{p1x+212}" y="{by+5}" width="{bw}" height="14" rx="7" fill="{VIOLET_H}"/>'
            f'<text x="{p1x+338}" y="{by+17}" text-anchor="end" class="sans" font-size="11.5" font-weight="800" fill="{VIOLET_H}">{cnt}</text>'
        )

    # Pillar 2: Diffusion Models (x=714..964, w=250, y=296..972)
    p2x, p2w = 714, 250
    parts.append(
        f'<rect x="{p2x}" y="296" width="{p2w}" height="676" rx="16" fill="{CERULEAN_B}" stroke="#9CC6E4" stroke-width="1.4"/>'
        f'<text x="{p2x+p2w/2}" y="328" text-anchor="middle" class="serif" font-size="20" font-weight="700" fill="{INK}">Diffusion Models</text>'
        f'<text x="{p2x+p2w/2}" y="347" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" fill="{CERULEAN_H}">DM · {fams.get("Diffusion Model",6)} studies · Scene synthesis</text>'
    )
    for i, tag in enumerate(["TXT", "SNS", "VID", "MAP"]):
        tx = p2x + 19 + i * 54
        parts.append(f'<rect x="{tx}" y="358" width="48" height="22" rx="6" fill="#FFFFFF" fill-opacity="0.9"/><text x="{tx+24}" y="373" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{CERULEAN_H}">{tag}</text>')
    # Bespoke 4:3 Diffusion Denoising Artwork (222 x 168)
    parts.append(rounded_photo(diff_art, p2x + 14, 394, 222, 170, 12, "ov-diff", stroke="#FFFFFF", sw=2.5, fit="slice"))
    # Denoising Mechanism Card
    parts.append(
        f'<rect x="{p2x+14}" y="580" width="222" height="172" rx="12" fill="#FFFFFF" stroke="#B6D5EC" stroke-width="1.2"/>'
        f'<text x="{p2x+p2w/2}" y="606" text-anchor="middle" class="serif" font-size="15" font-weight="700" fill="{INK}">Iterative Denoising</text>'
        f'<rect x="{p2x+26}" y="620" width="52" height="34" rx="7" fill="#E8F1F8" stroke="{CERULEAN_H}" stroke-dasharray="3 2"/>'
        f'<text x="{p2x+52}" y="641" text-anchor="middle" class="mono" font-size="11" font-weight="700" fill="{CERULEAN_H}">Noise</text>'
        f'<text x="{p2x+91}" y="641" text-anchor="middle" class="sans" font-size="13" font-weight="800" fill="{CORAL}">→</text>'
        f'<rect x="{p2x+102}" y="620" width="54" height="34" rx="7" fill="#D5E9F8"/>'
        f'<text x="{p2x+129}" y="641" text-anchor="middle" class="mono" font-size="11" font-weight="700" fill="{CERULEAN_H}">Guide</text>'
        f'<text x="{p2x+167}" y="641" text-anchor="middle" class="sans" font-size="13" font-weight="800" fill="{CORAL}">→</text>'
        f'<rect x="{p2x+176}" y="620" width="48" height="34" rx="7" fill="{CERULEAN_H}"/>'
        f'<text x="{p2x+200}" y="641" text-anchor="middle" class="mono" font-size="11" font-weight="700" fill="#FFFFFF">Scene</text>'
        f'<text x="{p2x+p2w/2}" y="680" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">LLM-guided cost &amp; anchor</text>'
        f'<text x="{p2x+p2w/2}" y="698" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">constraints steer rollouts</text>'
        f'<text x="{p2x+p2w/2}" y="732" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{CERULEAN_H}">CTG · SceneDiffuser · LD-Scene</text>'
    )
    # Diffusion Testing Roles Card
    parts.append(f'<rect x="{p2x+14}" y="768" width="222" height="188" rx="12" fill="#FFFFFF" stroke="#B6D5EC" stroke-width="1.2"/>')
    parts.append(f'<text x="{p2x+p2w/2}" y="794" text-anchor="middle" class="serif" font-size="15" font-weight="700" fill="{INK}">Testing Applications</text>')
    for i, pill in enumerate(["Adversarial Trajectory Rollout", "Photorealistic Corner Video", "Anchor-Guided Regeneration"]):
        py = 810 + i * 44
        parts.append(
            f'<rect x="{p2x+26}" y="{py}" width="198" height="34" rx="10" fill="{CERULEAN_B}"/>'
            f'<text x="{p2x+p2w/2}" y="{py+22}" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" fill="{CERULEAN_H}">{esc(pill)}</text>'
        )

    # Pillar 3: World Models (x=980..1228, w=248, y=296..972)
    p3x, p3w = 980, 248
    parts.append(
        f'<rect x="{p3x}" y="296" width="{p3w}" height="676" rx="16" fill="{INDIGO_B}" stroke="#A9BCE2" stroke-width="1.4"/>'
        f'<text x="{p3x+p3w/2}" y="328" text-anchor="middle" class="serif" font-size="20" font-weight="700" fill="{INK}">World Models</text>'
        f'<text x="{p3x+p3w/2}" y="347" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" fill="{INDIGO_H}">WM · {fams.get("World Model",2)} studies · Dynamics sim</text>'
    )
    for i, tag in enumerate(["TXT", "SNS", "VID", "ACT"]):
        tx = p3x + 18 + i * 54
        parts.append(f'<rect x="{tx}" y="358" width="48" height="22" rx="6" fill="#FFFFFF" fill-opacity="0.9"/><text x="{tx+24}" y="373" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" fill="{INDIGO_H}">{tag}</text>')
    # Bespoke 4:3 World Model Artwork (220 x 170)
    parts.append(rounded_photo(world_art, p3x + 14, 394, 220, 170, 12, "ov-world", stroke="#FFFFFF", sw=2.5, fit="slice"))
    # Hybrid Backbone & Rollout Card
    parts.append(
        f'<rect x="{p3x+14}" y="580" width="220" height="172" rx="12" fill="#FFFFFF" stroke="#BBCBE9" stroke-width="1.2"/>'
        f'<rect x="{p3x+24}" y="594" width="200" height="54" rx="10" fill="{INDIGO_B}" stroke="{INDIGO_H}" stroke-width="1.4" stroke-dasharray="5 4"/>'
        f'<text x="{p3x+p3w/2}" y="616" text-anchor="middle" class="serif" font-size="12.8" font-weight="700" fill="{INDIGO_H}">Diffusion  OR  Transformer</text>'
        f'<text x="{p3x+p3w/2}" y="636" text-anchor="middle" class="sans" font-size="11" font-weight="600" fill="{INK_2}">Latent Spatio-Temporal Core</text>'
        f'<text x="{p3x+p3w/2}" y="676" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">Action-conditioned state</text>'
        f'<text x="{p3x+p3w/2}" y="694" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">transitions &amp; counterfactuals</text>'
        f'<text x="{p3x+p3w/2}" y="732" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{INDIGO_H}">DriveDreamer-2 · WorldGym</text>'
    )
    parts.append(f'<rect x="{p3x+14}" y="768" width="220" height="188" rx="12" fill="#FFFFFF" stroke="#BBCBE9" stroke-width="1.2"/>')
    parts.append(f'<text x="{p3x+p3w/2}" y="794" text-anchor="middle" class="serif" font-size="15" font-weight="700" fill="{INK}">Testing Applications</text>')
    for i, pill in enumerate(["Counterfactual Future Rollout", "Neural Policy Sim-Bench", "Multi-Agent Physics Eval"]):
        py = 810 + i * 44
        parts.append(
            f'<rect x="{p3x+26}" y="{py}" width="196" height="34" rx="10" fill="{INDIGO_B}"/>'
            f'<text x="{p3x+p3w/2}" y="{py+22}" text-anchor="middle" class="sans" font-size="11.5" font-weight="700" fill="{INDIGO_H}">{esc(pill)}</text>'
        )

    parts.append(flow_chevron(1256, 530, 0.9))

    # Right Rail: Simulators & Datasets Brand Grid (y=132..552) + Evidence & Reliability (y=572..992)
    rx, rw = 1298, 418
    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{rx}" y="132" width="{rw}" height="420" rx="16" fill="#EDF3F5" stroke="#CFDFE4" stroke-width="1.4"/>'
        f'<text x="{rx+22}" y="168" class="serif" font-size="21" font-weight="700" fill="{INK}">Simulators &amp; Datasets</text>'
        f'<text x="{rx+rw-20}" y="166" text-anchor="end" class="sans" font-size="11" font-weight="700" fill="{TEAL_H}">ADS · UAV · Robotics</text>'
        f"</g>"
    )
    brands = [
        ("CARLA", "ADS Sim · 12", ADS_C, ADS_BG, "ring"),
        ("Apollo", "ADS Stack · 5", ADS_C, ADS_BG, "lanes"),
        ("Autoware", "ADS Stack · 3", ADS_C, ADS_BG, "ring"),
        ("Scenic / SUMO", "DSL & Traffic", ADS_C, ADS_BG, "lanes"),
        ("ArduPilot", "UAV SITL · 4", UAV_C, UAV_BG, "wing"),
        ("PX4 / MAVLink", "UAV Stack · 5", UAV_C, UAV_BG, "drone"),
        ("AirSim / Gazebo", "3D Physics", UAV_C, UAV_BG, "drone"),
        ("RoboTwin / Lab", "Embodied · 3", ROB_C, ROB_BG, "arm"),
        ("AI2-THOR", "Indoor Rob.", ROB_C, ROB_BG, "arm"),
        ("NHTSA Crash", "Crash DB · 5", "#B45309", "#FEF3C7", "diamond"),
        ("Waymo Open", "ADS Data · 3", CERULEAN_H, CERULEAN_B, "lanes"),
        ("nuScenes", "ADS Data · 2", TEAL_H, TEAL_B, "radar"),
    ]
    for idx, (bname, bsub, bcol, bbg, bkind) in enumerate(brands):
        col, row = idx % 2, idx // 2
        bx = rx + 16 + col * 198
        by = 186 + row * 58
        parts.append(brand_tile(bx, by, 188, 50, bname, bsub, bcol, bbg, bkind))

    # Bottom Right: Evidence & Reliability (RQ3)
    parts.append(
        f'<g filter="url(#card-sh)">'
        f'<rect x="{rx}" y="572" width="{rw}" height="420" rx="16" fill="{EMERALD_B}" stroke="#B5DFD1" stroke-width="1.4"/>'
        f'<text x="{rx+22}" y="608" class="serif" font-size="21" font-weight="700" fill="{INK}">Evidence &amp; Reliability</text>'
        f'<text x="{rx+rw-20}" y="606" text-anchor="end" class="sans" font-size="11" font-weight="700" fill="{EMERALD_H}">RQ3 Assurance</text>'
        f"</g>"
    )
    assure = [
        ("oracle", "Valid Scenarios", "Syntax, physics & ODD constraints checked pre-run"),
        ("eye", "Grounded Assessment", "Verdicts anchored to sensor frames, logs & signals"),
        ("trace", "Cross-Level Traceability", "System, module & unit checks linked to requirements"),
        ("scale", "Reproducible Comparison", "Calibrated sim-to-real fidelity under matched budgets"),
    ]
    for idx, (ic, title, desc) in enumerate(assure):
        ay = 626 + idx * 74
        parts.append(
            f'<rect x="{rx+16}" y="{ay}" width="{rw-32}" height="64" rx="11" fill="#FFFFFF" stroke="#C5E4D9" stroke-width="1.1"/>'
            f'{duotone_icon(ic, rx+44, ay+32, 28, EMERALD_H, EMERALD_B)}'
            f'<text x="{rx+74}" y="{ay+26}" class="serif" font-size="15.5" font-weight="700" fill="{INK}">{esc(title)}</text>'
            f'<text x="{rx+74}" y="{ay+46}" class="sans" font-size="10.8" fill="{INK_2}">{esc(desc)}</text>'
        )
    parts.append(
        f'<rect x="{rx+16}" y="928" width="{rw-32}" height="46" rx="11" fill="{EMERALD_H}"/>'
        f'<text x="{rx+rw/2}" y="956" text-anchor="middle" class="sans" font-size="12.5" font-weight="700" fill="#FFFFFF">'
        f'Hallucination Guardrails ({t.get("Hallucination Handling",30)} studies): Prevention · Mitigation</text>'
        f'<text x="44" y="1032" class="sans" font-size="11.5" fill="{INK_3}">Model-family counts reflect title/abstract/reference extraction across {stats["total"]} curated studies (multi-family papers counted in each applicable family).</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def fm_timeline(stats):
    """Non-linear segmented swimlane timeline of Foundation Models + UAS Testing milestones (1760 x 1060)."""
    w, h = 1760, 1060
    years_cnt = stats["years"]
    parts = [
        artboard_open(
            w, h,
            "Timeline of Foundation Models and Unmanned Autonomous Systems Testing Milestones (2017–2026)",
            "Six-lane segmented timeline showing the co-evolution of Large Language Models, Vision-Language Models, Multimodal LLMs, Diffusion Models, World Models, and curated UAS testing milestones from 2017 to 2026.",
        ),
        header_block(
            "HISTORICAL CO-EVOLUTION · FOUNDATION MODELS → AUTONOMOUS SYSTEM TESTING",
            "Timeline of Foundation Models & UAS Testing Milestones (2017–2026)",
            "Foundational architectures (2017–2022) enabled an explosion of multimodal, generative, and agentic UAS testing frameworks (2023–2026).",
            right_badge="5 Model Lanes + Corpus Capstone",
            w=w,
        ),
    ]

    # Segmented Year Columns (compact early era, expanded modern era — zero dead blank space!)
    cols = [
        ("2017", 214, 118),
        ("2018", 332, 118),
        ("2020", 450, 134),
        ("2021", 584, 134),
        ("2022", 718, 150),
        ("2023", 868, 204),
        ("2024", 1072, 220),
        ("2025", 1292, 220),
        ("2026", 1512, 204),
    ]
    col_map = {yr: (x, cw) for yr, x, cw in cols}

    # Subtle vertical year guide columns
    for idx, (yr, cx, cw) in enumerate(cols):
        fill = "#F0F5F4" if idx % 2 == 0 else "#F8FBFA"
        parts.append(f'<rect x="{cx}" y="130" width="{cw}" height="826" fill="{fill}" opacity="0.55"/>')
        parts.append(f'<line x1="{cx}" y1="130" x2="{cx}" y2="956" stroke="#DCE6E4" stroke-width="1" stroke-dasharray="3 3"/>')

    # Era banner headers above columns
    parts.append(
        f'<rect x="214" y="128" width="654" height="26" rx="6" fill="#E6EEEC"/>'
        f'<text x="541" y="145" text-anchor="middle" class="sans" font-size="11" font-weight="800" letter-spacing="1.1" fill="{INK_2}">FOUNDATIONAL PRE-TRAINING ERA (2017–2022)</text>'
        f'<rect x="872" y="128" width="844" height="26" rx="6" fill="{TEAL_B}"/>'
        f'<text x="1294" y="145" text-anchor="middle" class="sans" font-size="11" font-weight="800" letter-spacing="1.1" fill="{TEAL_H}">MULTIMODAL, GENERATIVE &amp; AGENTIC UAS TESTING ERA (2023–2026)</text>'
    )

    lanes = [
        ("World\nModels", "Dynamics & Rollout", INDIGO_H, "#EBF0FA", "#C4D3EE", 162, 122),
        ("Diffusion\nModels", "Scene Synthesis", CERULEAN_H, "#E7F2FB", "#B9D8F0", 292, 122),
        ("Multimodal\nLLMs", "Omni-Sensor Fusion", COPPER_H, "#FCE8D6", "#ECC19D", 422, 122),
        ("Vision-\nLanguage", "Visual Grounding", AMBER_H, "#FDF0E1", "#EED0AE", 552, 128),
        ("Large\nLanguage", "Symbolic & Code", GOLD_H, "#FEF7E8", "#EEDBA8", 688, 134),
        ("UAS Testing\nCorpus", "135 Surveyed Studies", TEAL_H, "#E3F4F0", "#AEDAD0", 830, 124),
    ]

    for title, sub, col, bg, stroke, ly, lh in lanes:
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="44" y="{ly}" width="1672" height="{lh}" rx="14" fill="{bg}" fill-opacity="0.82" stroke="{stroke}" stroke-width="1.4"/>'
            f'<path d="M44 {ly+14} Q44 {ly} 58 {ly} H208 V{ly+lh} H58 Q44 {ly+lh} 44 {ly+lh-14} Z" fill="{col}"/>'
            f"</g>"
        )
        tlines = title.split("\n")
        ty = ly + lh / 2 - (14 if len(tlines) > 1 else 4)
        for i, tl in enumerate(tlines):
            parts.append(f'<text x="126" y="{ty + i*21}" text-anchor="middle" class="serif" font-size="17.5" font-weight="700" fill="#FFFFFF">{esc(tl)}</text>')
        parts.append(f'<text x="126" y="{ly+lh-15}" text-anchor="middle" class="sans" font-size="10.5" font-weight="600" fill="#FFFFFF" opacity="0.88">{esc(sub)}</text>')

    def mcard(yr, ly, slot, total_slots, lab, name, note="", origin=False, span_cols=1):
        cx, cw = col_map[yr]
        if span_cols > 1:
            idx = [i for i, c in enumerate(cols) if c[0] == yr][0]
            cw = sum(cols[j][2] for j in range(idx, min(len(cols), idx + span_cols)))
        pad_x = 6
        w_box = cw - pad_x * 2
        compact = w_box < 165
        avail_h = 110 if total_slots <= 2 else 120
        gap = 6
        ch_box = (avail_h - gap * (total_slots - 1)) / total_slots
        cy = ly + 7 + slot * (ch_box + gap)
        fill = "#FFF9DB" if origin else "#FFFFFF"
        border = "#EAB308" if origin else "#DCE5E3"
        sw = 1.8 if origin else 1.1
        ry = cy + ch_box / 2
        br = 8.5 if compact else 10
        bx = cx + pad_x + (13 if compact else 17)
        tx = cx + pad_x + (25 if compact else 33)
        t_fs = 10.4 if compact else 11.6
        n_fs = 9.1 if compact else 10.0
        out = [
            f'<g filter="url(#soft-sh)">',
            f'<rect x="{cx+pad_x}" y="{cy:.1f}" width="{w_box}" height="{ch_box:.1f}" rx="9" fill="{fill}" stroke="{border}" stroke-width="{sw}"/>',
            lab_badge(lab, bx, ry, r=br),
        ]
        if note and ch_box >= 42:
            out.append(f'<text x="{tx}" y="{ry-3:.1f}" class="sans" font-size="{t_fs}" font-weight="800" fill="{INK}">{esc(name)}</text>')
            out.append(f'<text x="{tx}" y="{ry+11.5:.1f}" class="sans" font-size="{n_fs}" font-weight="600" fill="{INK_2}">{esc(note)}</text>')
        else:
            out.append(f'<text x="{tx}" y="{ry+4:.1f}" class="sans" font-size="{t_fs}" font-weight="800" fill="{INK}">{esc(name)}</text>')
        out.append("</g>")
        return "".join(out)

    # Lane 1: World Models (ly=162)
    parts.append(mcard("2018", 162, 0, 1, "academic", "World Models (2018)", "VAE + MDN-RNN latent dynamics", origin=True, span_cols=2))
    parts.append(mcard("2021", 162, 0, 1, "academic", "DreamerV2", "Latent RL model"))
    parts.append(mcard("2022", 162, 0, 1, "wayve", "MILE · JEPA", "Predictive driving WM"))
    parts.append(mcard("2023", 162, 0, 2, "wayve", "GAIA-1", "Generative driving WM"))
    parts.append(mcard("2023", 162, 1, 2, "academic", "DriveDreamer", "Action-conditioned AD"))
    parts.append(mcard("2024", 162, 0, 2, "academic", "DriveDreamer-2", "LLM-enhanced driving video"))
    parts.append(mcard("2024", 162, 1, 2, "google", "Vista · Genie 2", "Interactive 3D worlds"))
    parts.append(mcard("2025", 162, 0, 2, "nvidia", "NVIDIA Cosmos", "Physical AI world foundation"))
    parts.append(mcard("2025", 162, 1, 2, "academic", "WorldGym · GAIA-2", "Policy evaluation WMs"))
    parts.append(mcard("2026", 162, 0, 2, "google", "Genie 3", "Real-time controllable WM"))
    parts.append(mcard("2026", 162, 1, 2, "wayve", "Embodied Sim WMs", "Closed-loop safety rollouts"))

    # Lane 2: Diffusion Models (ly=292)
    parts.append(mcard("2017", 292, 0, 1, "academic", "Score / Sohl-Dickstein", "Thermodynamic diffusion roots", span_cols=2))
    parts.append(mcard("2020", 292, 0, 1, "academic", "DDPM · DDIM", "Denoising milestone", origin=True))
    parts.append(mcard("2021", 292, 0, 1, "openai", "ADM · GLIDE", "Guided synthesis"))
    parts.append(mcard("2022", 292, 0, 1, "stability", "Stable Diff. · DiT", "Latent diffusion"))
    parts.append(mcard("2023", 292, 0, 2, "academic", "CTG (Traffic Diff.)", "Guided trajectory diffusion"))
    parts.append(mcard("2023", 292, 1, 2, "openai", "DALL·E 3 · SVD", "High-fidelity video/scene"))
    parts.append(mcard("2024", 292, 0, 2, "openai", "Sora · DiT-Video", "Spatio-temporal video sim"))
    parts.append(mcard("2024", 292, 1, 2, "academic", "SceneDiffuser", "Controllable sim rollout"))
    parts.append(mcard("2025", 292, 0, 2, "academic", "LD-Scene · DriveGen", "LLM-steered adversarial DM"))
    parts.append(mcard("2025", 292, 1, 2, "nvidia", "Cosmos-Transfer", "Sim-to-real sensor synthesis"))
    parts.append(mcard("2026", 292, 0, 2, "academic", "AnchorDrive", "Anchor-guided regeneration"))
    parts.append(mcard("2026", 292, 1, 2, "stability", "Physics-Guided DMs", "Collision-accurate rollouts"))

    # Lane 3: Multimodal LLMs (ly=422)
    parts.append(
        f'<rect x="224" y="444" width="634" height="78" rx="10" fill="#FFFFFF" fill-opacity="0.58" stroke="#E8C29E" stroke-dasharray="5 4"/>'
        f'<text x="541" y="478" text-anchor="middle" class="serif" font-size="14.5" font-weight="700" fill="{COPPER_H}">Convergence of Audio, Video, 3D Point-Cloud &amp; Action Tokens</text>'
        f'<text x="541" y="499" text-anchor="middle" class="sans" font-size="11.5" fill="{INK_2}">Unified multimodal decoders emerge in 2023 atop LLM + ViT/audio encoders</text>'
    )
    parts.append(mcard("2023", 422, 0, 2, "google", "Gemini 1.0", "Native multimodal training", origin=True))
    parts.append(mcard("2023", 422, 1, 2, "academic", "Video-LLaMA", "Temporal video-audio LLM"))
    parts.append(mcard("2024", 422, 0, 2, "openai", "GPT-4o", "Real-time omni-modal"))
    parts.append(mcard("2024", 422, 1, 2, "google", "Gemini 1.5 Pro", "Long-context video/logs"))
    parts.append(mcard("2025", 422, 0, 2, "qwen", "Qwen2.5-Omni", "Streaming omni-perception"))
    parts.append(mcard("2025", 422, 1, 2, "google", "Gemini 2.5 Pro", "Multimodal thinking"))
    parts.append(mcard("2026", 422, 0, 2, "academic", "Omni-VLA Agents", "Closed-loop sensor-to-test"))
    parts.append(mcard("2026", 422, 1, 2, "openai", "Unified Omni Reasoners", "3D + telemetry + code"))

    # Lane 4: Vision-Language Models (ly=552)
    parts.append(
        f'<rect x="224" y="576" width="218" height="80" rx="10" fill="#FFFFFF" fill-opacity="0.55" stroke="#E8CEAE" stroke-dasharray="5 4"/>'
        f'<text x="333" y="611" text-anchor="middle" class="serif" font-size="13.5" font-weight="700" fill="{AMBER_H}">CNN-RNN Captioners</text>'
        f'<text x="333" y="631" text-anchor="middle" class="sans" font-size="10.8" fill="{INK_2}">Pre-ViT visual backbones</text>'
    )
    parts.append(mcard("2020", 552, 0, 1, "google", "ViT", "Vision patch tokens", origin=True))
    parts.append(mcard("2021", 552, 0, 1, "openai", "CLIP · ALIGN", "Contrastive V-L", origin=True))
    parts.append(mcard("2022", 552, 0, 1, "google", "Flamingo · BLIP", "Few-shot V-L"))
    parts.append(mcard("2023", 552, 0, 2, "openai", "GPT-4V · LLaVA", "Visual instruction tuning"))
    parts.append(mcard("2023", 552, 1, 2, "qwen", "Qwen-VL", "Grounded box/OCR VLM"))
    parts.append(mcard("2024", 552, 0, 2, "academic", "InternVL-2 · AHA", "Robotic failure reasoning"))
    parts.append(mcard("2024", 552, 1, 2, "meta", "Llama 3.2-Vision", "Open VLM weights"))
    parts.append(mcard("2025", 552, 0, 2, "qwen", "Qwen2.5-VL", "Dynamic FPS video VLM"))
    parts.append(mcard("2025", 552, 1, 2, "academic", "FailSafe · ChatBEV", "VLA & BEV scene testing"))
    parts.append(mcard("2026", 552, 0, 2, "academic", "VISOR · Guardian", "VLM robotic test oracles"))
    parts.append(mcard("2026", 552, 1, 2, "academic", "SG-CADVLM", "Context-decoded safety VLM"))

    # Lane 5: Large Language Models (ly=688)
    parts.append(mcard("2017", 688, 0, 1, "google", "Transformer", "Self-attention", origin=True))
    parts.append(mcard("2018", 688, 0, 1, "google", "BERT · GPT-1", "Pre-trained LMs"))
    parts.append(mcard("2020", 688, 0, 1, "openai", "GPT-3 · T5", "Few-shot ICL", origin=True))
    parts.append(mcard("2021", 688, 0, 1, "openai", "Codex", "Code synthesis"))
    parts.append(mcard("2022", 688, 0, 1, "openai", "ChatGPT", "RLHF dialogue", origin=True))
    parts.append(mcard("2023", 688, 0, 3, "openai", "GPT-4"))
    parts.append(mcard("2023", 688, 1, 3, "meta", "LLaMA 1 / 2"))
    parts.append(mcard("2023", 688, 2, 3, "anthropic", "Claude 2 · Mistral"))
    parts.append(mcard("2024", 688, 0, 3, "openai", "OpenAI o1 (CoT RL)"))
    parts.append(mcard("2024", 688, 1, 3, "meta", "Llama 3 · Qwen2.5"))
    parts.append(mcard("2024", 688, 2, 3, "anthropic", "Claude 3.5 Sonnet"))
    parts.append(mcard("2025", 688, 0, 3, "deepseek", "DeepSeek-R1"))
    parts.append(mcard("2025", 688, 1, 3, "anthropic", "Claude 4 · GPT-5"))
    parts.append(mcard("2025", 688, 2, 3, "qwen", "Qwen3 · Llama 4"))
    parts.append(mcard("2026", 688, 0, 2, "academic", "Grammar-Verified LLMs", "Formal DSL & rule repair"))
    parts.append(mcard("2026", 688, 1, 2, "academic", "Multi-Agent Testers", "Closed-loop fuzz & audit"))

    # Lane 6: UAS Testing Corpus Capstone (ly=830)
    parts.append(
        f'<rect x="224" y="852" width="484" height="80" rx="10" fill="#FFFFFF" fill-opacity="0.65" stroke="#B7DDD4" stroke-dasharray="5 4"/>'
        f'<text x="466" y="886" text-anchor="middle" class="serif" font-size="14" font-weight="700" fill="{TEAL_H}">Pre-LLM Search, Fuzzing &amp; Model-Based UAS Testing</text>'
        f'<text x="466" y="907" text-anchor="middle" class="sans" font-size="11.2" fill="{INK_2}">Evolutionary search, formal STL falsification &amp; hand-crafted scenario DSLs</text>'
    )
    parts.append(mcard("2022", 830, 0, 1, "ads", f'ADEPT ({years_cnt[2022]})', "Crash NLP → ADS sim", origin=True))
    parts.append(mcard("2023", 830, 0, 2, "ads", f'TARGET · LCTGen ({years_cnt[2023]})', "Traffic rules & NL scenes"))
    parts.append(mcard("2023", 830, 1, 2, "rob", "REFLECT · GenSim", "Robot failure & task sim"))
    parts.append(mcard("2024", 830, 0, 2, "ads", f'ChatScene · DiaVio ({years_cnt[2024]})', "RAG scenes & ISSTA diag."))
    parts.append(mcard("2024", 830, 1, 2, "uav", "AESOP · SoVAR · LeGEND", "UAV anomaly & crash sim"))
    parts.append(mcard("2025", 830, 0, 2, "rob", f'RoboTwin 2 · AHA ({years_cnt[2025]})', "Bimanual sim & VLM oracle"))
    parts.append(mcard("2025", 830, 1, 2, "uav", "SAFE · RisConFix · sUAS", "Multimodal & drone repair"))
    parts.append(mcard("2026", 830, 0, 2, "ads", f'TRACE · AgentDrive ({years_cnt[2026]}*)', "Topology & agentic benches"))
    parts.append(mcard("2026", 830, 1, 2, "rob", "PlannerForge · RoboLab", "Closed-loop agent testing"))

    # Bottom Timeline Axis
    parts.append('<line x1="214" y1="976" x2="1706" y2="976" stroke="#536B68" stroke-width="3" stroke-linecap="round"/>')
    parts.append('<path d="M1702 969 L1718 976 L1702 983 Z" fill="#536B68"/>')
    for yr, cx, cw in cols:
        mx = cx + cw / 2
        parts.append(f'<circle cx="{mx}" cy="976" r="5.5" fill="#FFFFFF" stroke="#0F766E" stroke-width="2.6"/>')
        lbl = yr + ("*" if yr == "2026" else "")
        parts.append(f'<text x="{mx}" y="1002" text-anchor="middle" class="serif" font-size="15.5" font-weight="700" fill="{INK}">{lbl}</text>')

    parts.append(
        f'<rect x="44" y="1018" width="16" height="14" rx="3" fill="#FFF9DB" stroke="#EAB308" stroke-width="1.5"/>'
        f'<text x="68" y="1030" class="sans" font-size="11.5" font-weight="600" fill="{INK_2}">Highlighted cards mark paradigm origins; bottom lane maps representative studies from the {stats["total"]}-paper UAS catalog (*2026 snapshot: 2026-12-11).</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def taxonomy(stats):
    """Three-lens connected research map with empirical subcategory bars and zero collisions (1760 x 1220)."""
    w, h = 1760, 1220
    t = stats["tables"]
    subs = stats["subs"]

    parts = [
        artboard_open(
            w, h,
            "Three-Lens Research Taxonomy: Testing Workflow (RQ1), Model Techniques (RQ2), and Trustworthiness (RQ3)",
            "Hierarchical taxonomy mapping 135 curated studies and 444 multi-label assignments across RQ1 testing workflow stages, RQ2 foundation-model techniques, and RQ3 capability, granularity, and hallucination dimensions.",
        ),
        header_block(
            "MULTI-LABEL TAXONOMY · THREE RESEARCH QUESTIONS",
            "Three Connected Lenses Across the Curated Literature",
            "Every study is mapped across where large models enter testing (RQ1), how models are adapted (RQ2), and what grounds the evidence (RQ3).",
            right_badge=f'{stats["total"]} Studies · {stats["assignments"]} Assignments',
            w=w,
        ),
    ]

    def section_shell(y, sh, col, bg, border, code, title, summary_badge):
        return (
            f'<g filter="url(#card-sh)">'
            f'<rect x="44" y="{y}" width="1672" height="{sh}" rx="18" fill="{bg}" stroke="{border}" stroke-width="1.5"/>'
            f'<path d="M44 {y+18} Q44 {y} 62 {y} H1698 Q1716 {y} 1716 {y+18} V{y+58} H44 Z" fill="{col}"/>'
            f'<rect x="64" y="{y+15}" width="58" height="28" rx="8" fill="#FFFFFF" fill-opacity="0.2"/>'
            f'<text x="93" y="{y+34}" text-anchor="middle" class="mono" font-size="13" font-weight="800" fill="#FFFFFF">{esc(code)}</text>'
            f'<text x="136" y="{y+37}" class="serif" font-size="22" font-weight="700" fill="#FFFFFF">{esc(title)}</text>'
            f'<text x="1692" y="{y+35}" text-anchor="end" class="sans" font-size="12.5" font-weight="700" fill="#FFFFFF" opacity="0.92">{esc(summary_badge)}</text>'
            f"</g>"
        )

    # RQ1 Band (y=130, h=336)
    parts.append(section_shell(130, 336, TEAL_H, TEAL_B, "#B2DDD3", "RQ1", "Testing Workflow — Where Large Models Enter the Testing Lifecycle", "4 Lifecycle Tables · Closed-Loop Flow"))
    rq1_cards = [
        ("generate", "Test Scenario Generation", "Test Scenario Generation", [
            ("Auto. Scenario Gen.", "Automatic Test Scenario Generation"),
            ("Scenario Optimization", "Test Scenario Optimization"),
            ("Scenario Evaluation", "Test Scenario Evaluation"),
            ("Test Oracle Gen.", "Test Oracle Generation"),
        ], "Knowledge, data & hybrid DSL/scene synthesis"),
        ("execute", "Test Execution", "Test Execution", [
            ("Execution Evaluation", "Test Execution Evaluation"),
            ("Execution Automation", "Test Execution Automation"),
        ], "Closed-loop orchestration, log & video judging"),
        ("diagnose", "Fault Diagnosis", "Fault Localization and Diagnosis", [
            ("Fault Diagnosis", "Fault Diagnosis"),
            ("Fault Localization", "Fault Localization"),
        ], "Root-cause explanation & module attribution"),
        ("repair", "Test & System Repair", "Test Repair", [
            ("Online Recovery", "Online Repair"),
            ("Offline Code/Rule Fix", "Offline Repair"),
        ], "Runtime replanning & offline policy/config patches"),
    ]
    for idx, (ic, display_name, table_key, sub_list, foot) in enumerate(rq1_cards):
        cx = 64 + idx * 412
        cy, cw, ch = 204, 396, 244
        total_n = t.get(table_key, 0)
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="#FFFFFF" stroke="#C5E4DC" stroke-width="1.2"/>'
            f'{duotone_icon(ic, cx+32, cy+34, 28, TEAL_H, TEAL_B)}'
            f'<text x="{cx+58}" y="{cy+40}" class="serif" font-size="17.5" font-weight="700" fill="{INK}">{esc(display_name)}</text>'
            f'<rect x="{cx+cw-66}" y="{cy+19}" width="50" height="28" rx="14" fill="{TEAL_B}" stroke="#A9D9CE" stroke-width="1"/>'
            f'<text x="{cx+cw-41}" y="{cy+38}" text-anchor="middle" class="sans" font-size="13.5" font-weight="800" fill="{TEAL_H}">{total_n}</text>'
            f'<line x1="{cx+18}" y1="{cy+62}" x2="{cx+cw-18}" y2="{cy+62}" stroke="#EBF3F1" stroke-width="1.2"/>'
        )
        for sidx, (slabel, skey) in enumerate(sub_list):
            sy = cy + 78 + sidx * 34
            sn = subs.get(table_key, {}).get(skey, 0)
            bw = max(10, int(118 * sn / max(1, total_n)))
            parts.append(
                f'<text x="{cx+20}" y="{sy+15}" class="sans" font-size="12.2" font-weight="600" fill="{INK}">{esc(slabel)}</text>'
                f'<rect x="{cx+210}" y="{sy+4}" width="118" height="13" rx="6.5" fill="#ECF5F3"/>'
                f'<rect x="{cx+210}" y="{sy+4}" width="{bw}" height="13" rx="6.5" fill="{TEAL_H}"/>'
                f'<text x="{cx+cw-20}" y="{sy+15}" text-anchor="end" class="sans" font-size="12" font-weight="800" fill="{TEAL_H}">{sn}</text>'
            )
        parts.append(
            f'<rect x="{cx+16}" y="{cy+ch-36}" width="{cw-32}" height="24" rx="7" fill="#F5FAF9"/>'
            f'<text x="{cx+cw/2}" y="{cy+ch-20}" text-anchor="middle" class="sans" font-size="11" font-weight="600" fill="{INK_2}">{esc(foot)}</text>'
            f"</g>"
        )
        if idx < 3:
            ax = cx + cw + 3
            ay = cy + ch / 2
            parts.append(f'<path d="M{ax} {ay} H{ax+10}" stroke="{CORAL}" stroke-width="2.4" stroke-linecap="round"/><path d="M{ax+6} {ay-4} L{ax+11} {ay} L{ax+6} {ay+4}" fill="none" stroke="{CORAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')

    # RQ2 Band (y=490, h=336)
    parts.append(section_shell(490, 336, VIOLET_H, VIOLET_B, "#CFC4EC", "RQ2", "Model Techniques — How Foundation Models Are Adapted, Grounded & Coordinated", "5 Technique Tables · Multi-Technique Stacking"))
    rq2_cards = [
        ("prompt", "Prompt Engineering", "Prompt Engineering", [
            ("In-Context (ICL)", "In-Context Learning (ICL)"),
            ("Zero-Shot", "Zero-shot Prompting"),
            ("Chain-of-Thought", "Chain-of-Thought (CoT)"),
            ("Self-Consist. / ToT", "Self-Consistency"),
        ]),
        ("other", "Tool & Formal Aug.", "Other Techniques", [
            ("Tool-Augmented", "Tool-Augmented Generation"),
            ("Symbolic & Formal", "Symbolic Knowledge and Formal-Verification Augmentation"),
            ("Distillation", "Knowledge Distillation"),
        ]),
        ("rag", "Retrieval (RAG)", "Retrieval-Augmented Generation", [
            ("Static KB RAG", "Static Knowledge RAG"),
            ("Dynamic Memory", "Dynamic Memory RAG"),
        ]),
        ("ma", "Multi-Agent", "Multi-Agent Collaboration", [
            ("Decentralized", "Decentralized Coordination"),
            ("Centralized", "Centralized Coordination"),
        ]),
        ("ft", "Fine-Tuning", "Fine-Tuning", [
            ("PEFT / LoRA", "Parameter-Efficient Fine-Tuning"),
            ("Full Fine-Tuning", "Full Fine-Tuning"),
        ]),
    ]
    for idx, (ic, display_name, table_key, sub_list) in enumerate(rq2_cards):
        cx = 64 + idx * 329
        cy, cw, ch = 564, 316, 244
        total_n = t.get(table_key, 0)
        parts.append(
            f'<g filter="url(#soft-sh)">'
            f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="#FFFFFF" stroke="#D8CFF0" stroke-width="1.2"/>'
            f'{duotone_icon(ic, cx+28, cy+34, 25, VIOLET_H, VIOLET_B)}'
            f'<text x="{cx+52}" y="{cy+40}" class="serif" font-size="16.5" font-weight="700" fill="{INK}">{esc(display_name)}</text>'
            f'<rect x="{cx+cw-60}" y="{cy+20}" width="46" height="26" rx="13" fill="{VIOLET_B}" stroke="#C6B8EA" stroke-width="1"/>'
            f'<text x="{cx+cw-37}" y="{cy+38}" text-anchor="middle" class="sans" font-size="13" font-weight="800" fill="{VIOLET_H}">{total_n}</text>'
            f'<line x1="{cx+16}" y1="{cy+62}" x2="{cx+cw-16}" y2="{cy+62}" stroke="#F1EEF9" stroke-width="1.2"/>'
        )
        for sidx, (slabel, skey) in enumerate(sub_list):
            sy = cy + 78 + sidx * 36
            sn = subs.get(table_key, {}).get(skey, 0)
            bw = max(10, int(92 * sn / max(1, total_n)))
            parts.append(
                f'<text x="{cx+16}" y="{sy+15}" class="sans" font-size="11.8" font-weight="600" fill="{INK}">{esc(slabel)}</text>'
                f'<rect x="{cx+168}" y="{sy+4}" width="92" height="13" rx="6.5" fill="#F2EFFA"/>'
                f'<rect x="{cx+168}" y="{sy+4}" width="{bw}" height="13" rx="6.5" fill="{VIOLET_H}"/>'
                f'<text x="{cx+cw-16}" y="{sy+15}" text-anchor="end" class="sans" font-size="11.8" font-weight="800" fill="{VIOLET_H}">{sn}</text>'
            )
        share = int(round(100 * total_n / max(1, stats["total"])))
        parts.append(
            f'<rect x="{cx+16}" y="{cy+ch-36}" width="{cw-32}" height="24" rx="7" fill="#F7F5FC"/>'
            f'<text x="{cx+cw/2}" y="{cy+ch-20}" text-anchor="middle" class="sans" font-size="11" font-weight="700" fill="{VIOLET_H}">Appears in {share}% of curated corpus</text>'
            f"</g>"
        )

    # RQ3 Band (y=850, h=320) — Three rich structured white cards!
    parts.append(section_shell(850, 320, EMERALD_H, EMERALD_B, "#B5DFD1", "RQ3", "Capabilities, Testing Granularity & Trustworthiness Guardrails", "2 Manuscript Dimensions + Table 10 Guardrails"))

    # RQ3 Card 1: Capabilities (161 domain-capability usages)
    c1x, cy, c3w, c3h = 64, 922, 532, 230
    caps = [("Reasoning", 52), ("Memorization", 36), ("Tool & Env. Interaction", 36), ("Generalization", 21), ("Diversification", 16)]
    parts.append(
        f'<g filter="url(#soft-sh)">'
        f'<rect x="{c1x}" y="{cy}" width="{c3w}" height="{c3h}" rx="14" fill="#FFFFFF" stroke="#C4E3D8" stroke-width="1.2"/>'
        f'{duotone_icon("cube", c1x+30, cy+32, 26, EMERALD_H, EMERALD_B)}'
        f'<text x="{c1x+56}" y="{cy+38}" class="serif" font-size="17.5" font-weight="700" fill="{INK}">Fundamental Capabilities Exercised</text>'
        f'<rect x="{c1x+c3w-108}" y="{cy+19}" width="92" height="26" rx="13" fill="{EMERALD_B}"/>'
        f'<text x="{c1x+c3w-62}" y="{cy+36}" text-anchor="middle" class="sans" font-size="11.5" font-weight="800" fill="{EMERALD_H}">161 usages</text>'
        f'<line x1="{c1x+18}" y1="{cy+58}" x2="{c1x+c3w-18}" y2="{cy+58}" stroke="#EAF5F0" stroke-width="1.2"/>'
    )
    for idx, (cname, cval) in enumerate(caps):
        sy = cy + 70 + idx * 30
        bw = int(200 * cval / 52)
        parts.append(
            f'<text x="{c1x+20}" y="{sy+14}" class="sans" font-size="12" font-weight="600" fill="{INK}">{esc(cname)}</text>'
            f'<rect x="{c1x+224}" y="{sy+3}" width="220" height="13" rx="6.5" fill="#EAF5F0"/>'
            f'<rect x="{c1x+224}" y="{sy+3}" width="{bw}" height="13" rx="6.5" fill="{EMERALD_H}"/>'
            f'<text x="{c1x+c3w-20}" y="{sy+14}" text-anchor="end" class="sans" font-size="12" font-weight="800" fill="{EMERALD_H}">{cval}</text>'
        )
    parts.append("</g>")

    # RQ3 Card 2: Testing Granularity (75 level-labeled studies)
    c2x = 614
    levels = [
        ("System-Level Testing", "Complete vehicle, flight or robot mission", 48, "64%"),
        ("Module-Level Testing", "Perception, planning, comms or control", 20, "27%"),
        ("Function-Level Testing", "Individual unit, rule or API sub-function", 7, "9%"),
    ]
    parts.append(
        f'<g filter="url(#soft-sh)">'
        f'<rect x="{c2x}" y="{cy}" width="{c3w}" height="{c3h}" rx="14" fill="#FFFFFF" stroke="#C4E3D8" stroke-width="1.2"/>'
        f'{duotone_icon("trace", c2x+30, cy+32, 26, BLUE_H, BLUE_B)}'
        f'<text x="{c2x+56}" y="{cy+38}" class="serif" font-size="17.5" font-weight="700" fill="{INK}">SUT Testing Granularity</text>'
        f'<rect x="{c2x+c3w-108}" y="{cy+19}" width="92" height="26" rx="13" fill="{BLUE_B}"/>'
        f'<text x="{c2x+c3w-62}" y="{cy+36}" text-anchor="middle" class="sans" font-size="11.5" font-weight="800" fill="{BLUE_H}">75 labeled</text>'
        f'<line x1="{c2x+18}" y1="{cy+58}" x2="{c2x+c3w-18}" y2="{cy+58}" stroke="#EAF2F7" stroke-width="1.2"/>'
    )
    for idx, (lname, lsub, lval, lpct) in enumerate(levels):
        sy = cy + 72 + idx * 50
        bw = int(170 * lval / 48)
        parts.append(
            f'<text x="{c2x+20}" y="{sy+14}" class="sans" font-size="12.5" font-weight="700" fill="{INK}">{esc(lname)}</text>'
            f'<text x="{c2x+20}" y="{sy+31}" class="sans" font-size="10.8" fill="{INK_2}">{esc(lsub)}</text>'
            f'<rect x="{c2x+270}" y="{sy+10}" width="174" height="15" rx="7.5" fill="#E9F2F7"/>'
            f'<rect x="{c2x+270}" y="{sy+10}" width="{bw}" height="15" rx="7.5" fill="{BLUE_H}"/>'
            f'<text x="{c2x+c3w-20}" y="{sy+22}" text-anchor="end" class="sans" font-size="12" font-weight="800" fill="{BLUE_H}">{lval} ({lpct})</text>'
        )
    parts.append("</g>")

    # RQ3 Card 3: Hallucination Guardrails (Table 10)
    c3x = 1164
    h_total = t.get("Hallucination Handling", 30)
    h_prev = subs.get("Hallucination Handling", {}).get("Hallucination Prevention", 18)
    h_mit = subs.get("Hallucination Handling", {}).get("Hallucination Mitigation", 11)
    parts.append(
        f'<g filter="url(#soft-sh)">'
        f'<rect x="{c3x}" y="{cy}" width="{c3w}" height="{c3h}" rx="14" fill="#FFFFFF" stroke="#C4E3D8" stroke-width="1.2"/>'
        f'{duotone_icon("oracle", c3x+30, cy+32, 26, AMBER_H, AMBER_B)}'
        f'<text x="{c3x+56}" y="{cy+38}" class="serif" font-size="17.5" font-weight="700" fill="{INK}">Hallucination Guardrails</text>'
        f'<rect x="{c3x+c3w-108}" y="{cy+19}" width="92" height="26" rx="13" fill="{AMBER_B}"/>'
        f'<text x="{c3x+c3w-62}" y="{cy+36}" text-anchor="middle" class="sans" font-size="11.5" font-weight="800" fill="{AMBER_H}">{h_total} studies</text>'
        f'<line x1="{c3x+18}" y1="{cy+58}" x2="{c3x+c3w-18}" y2="{cy+58}" stroke="#F8EFE4" stroke-width="1.2"/>'
        f'<rect x="{c3x+20}" y="{cy+72}" width="{c3w-40}" height="62" rx="10" fill="#FDF6EC" stroke="#EED6B8" stroke-width="1"/>'
        f'<text x="{c3x+36}" y="{cy+95}" class="sans" font-size="12.5" font-weight="700" fill="{INK}">Proactive Prevention ({h_prev} studies)</text>'
        f'<text x="{c3x+36}" y="{cy+116}" class="sans" font-size="11.2" fill="{INK_2}">Grammar/DSL schemas, RAG grounding &amp; physics priors</text>'
        f'<rect x="{c3x+20}" y="{cy+146}" width="{c3w-40}" height="64" rx="10" fill="#EAF6F2" stroke="#BEE2D6" stroke-width="1"/>'
        f'<text x="{c3x+36}" y="{cy+169}" class="sans" font-size="12.5" font-weight="700" fill="{INK}">Post-Hoc Detection &amp; Mitigation ({h_mit} studies)</text>'
        f'<text x="{c3x+36}" y="{cy+190}" class="sans" font-size="11.2" fill="{INK_2}">Compiler/simulator checks, formal verifiers &amp; repair loops</text>'
        f"</g>"
    )

    parts.append(
        f'<text x="44" y="1196" class="sans" font-size="11.5" fill="{INK_3}">RQ1/RQ2/Guardrail badges report distinct studies from the 10 classification tables; RQ3 capability (161 usages) and granularity (75 studies) report manuscript §6 aggregate distributions.</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def research_agenda(stats):
    """3-Column Connected Research Agenda Matrix: Evidence Gap -> Methodological Direction -> Falsifiable Metric (1720 x 1060)."""
    w, h = 1720, 1060
    parts = [
        artboard_open(
            w, h,
            "From Open Testing Challenges to Falsifiable Research Agendas",
            "Four open challenges in large-model-based autonomous system testing paired with concrete methodological directions, pipeline schematics, and falsifiable evaluation metrics across ADS, UAV, and Robotics.",
        ),
        header_block(
            "OPEN CHALLENGES & OPPORTUNITIES · MANUSCRIPT SECTION 6.3",
            "From Open Challenges to Testable Research Agendas",
            "Each row pairs an observed failure mode in current studies with an engineering direction and a falsifiable measurement protocol.",
            right_badge="4 Paired Agendas · Tri-Domain Scope",
            w=w,
        ),
    ]

    # Column Headers
    headers = [
        (44, 512, "1 · OBSERVED CHALLENGE & EVIDENCE GAP", "#B45309", "#FEF3C7"),
        (596, 568, "2 · METHODOLOGICAL DIRECTION & MECHANISM", BLUE_H, BLUE_B),
        (1204, 472, "3 · FALSIFIABLE METRIC & PROTOCOL", EMERALD_H, EMERALD_B),
    ]
    for hx, hw, htext, hcol, hbg in headers:
        parts.append(
            f'<rect x="{hx}" y="128" width="{hw}" height="34" rx="10" fill="{hbg}" stroke="{hcol}" stroke-opacity="0.28" stroke-width="1.2"/>'
            f'<text x="{hx+18}" y="149" class="sans" font-size="11.5" font-weight="800" letter-spacing="1.0" fill="{hcol}">{esc(htext)}</text>'
        )

    rows = [
        (
            "01 · SCENARIO VALIDITY",
            "oracle",
            "#C86D1F",
            "#FCECD9",
            "Valid and Effective Test Scenarios",
            "Plausible text or video outputs frequently violate vehicle dynamics, flight envelopes, or ODD rules — inflating raw crash counts with physically impossible tests.",
            "Symptom: Unchecked DSL syntax & kinematic violations",
            "Validity-Aware Closed-Loop Search",
            "Couple generative exploration with explicit kinematic, ODD, and formal grammar gates before simulation feedback updates the search frontier.",
            ["NL / Logs", "Constraint Gate", "Sim Rollout", "Pareto Update"],
            "Valid-Test Rate & Distinct Valid Failures",
            "Report valid-scenario pass rate (%) alongside unique safety violations under matched simulation budgets.",
            "ADS · UAV · Robotics",
        ),
        (
            "02 · GROUNDED DIAGNOSIS",
            "eye",
            BLUE_H,
            BLUE_B,
            "Trustworthy Assessment and Diagnosis",
            "Models conflate observing a hazard, attributing its root cause, and proposing a valid fix — producing fluent post-hoc rationalizations without telemetry proof.",
            "Symptom: Unverified causal claims on long traces",
            "Evidence-Anchored Judgments & Deferral",
            "Bind every oracle verdict and fault report to concrete video frames, signal intervals, and state predicates, with calibrated abstention when evidence is ambiguous.",
            ["Trace + Video", "Signal Anchor", "Causal Check", "Verdict / Defer"],
            "Precision, Recall & Attribution IoU",
            "Measure missed failures, false alarms, and temporal/module localization accuracy against labeled ground truth.",
            "ADS · UAV · Robotics",
        ),
        (
            "03 · CROSS-LEVEL TRACEABILITY",
            "trace",
            VIOLET_H,
            VIOLET_B,
            "Connecting Requirements Across Levels",
            "64% of level-labeled studies test only whole-system missions; natural-language safety rules lose traceability when translated down to module and unit checks.",
            "Symptom: Sparse module (27%) & function (9%) coverage",
            "Bidirectional Requirement-to-Test Contracts",
            "Compile high-level regulations and mission specs into linked system scenarios, module monitors, and function assertions with explicit assumption tracking.",
            ["Source Rule", "Formal Contract", "Module Oracle", "Unit Property"],
            "Independent Requirement-Fidelity Audit",
            "Audit requirement coverage, assumption preservation, and fault-revealing power across system/module/function tiers.",
            "ADS · UAV · Robotics",
        ),
        (
            "04 · REPRODUCIBLE COMPARISON",
            "scale",
            EMERALD_H,
            EMERALD_B,
            "Interpretable Simulation-Based Results",
            "Simulator physics gaps and stochastic model prompts confound evaluation: a failure may stem from sim artifacts or prompt variance rather than SUT defects.",
            "Symptom: Uncalibrated sim-to-real & prompt variance",
            "Calibrated Sim-to-Real Benchmark Protocols",
            "Validate simulator responses against real logs/hardware-in-the-loop runs and standardize scenario seeds, model budgets, and cost accounting.",
            ["Recorded Logs", "Sim Calibration", "Fixed Budget", "HIL / Real Check"],
            "Sim-to-Real Agreement & Cost-per-Failure",
            "Compare outcomes under locked prompts, token/compute budgets, and physical/HIL replay benchmarks.",
            "ADS · UAV · Robotics",
        ),
    ]

    for idx, r in enumerate(rows):
        (tag, ic, col, bg, c_title, c_body, c_sym, d_title, d_body, steps, m_title, m_body, scope) = r
        ry = 176 + idx * 212
        rh = 194
        # Full row subtle card frame
        parts.append(
            f'<g filter="url(#card-sh)">'
            f'<rect x="44" y="{ry}" width="1632" height="{rh}" rx="16" fill="#FFFFFF" stroke="#DCE6E4" stroke-width="1.3"/>'
            f'<path d="M44 {ry+16} Q44 {ry} 54 {ry} V{ry+rh} Q44 {ry+rh} 44 {ry+rh-16} Z" fill="{col}"/>'
            f"</g>"
        )
        # Left zone: Challenge (x=64..552)
        parts.append(
            f'{duotone_icon(ic, 94, ry+42, 34, col, bg)}'
            f'<text x="124" y="{ry+32}" class="sans" font-size="11" font-weight="800" letter-spacing="1.0" fill="{col}">{esc(tag)}</text>'
            f'<text x="124" y="{ry+55}" class="serif" font-size="18.5" font-weight="700" fill="{INK}">{esc(c_title)}</text>'
        )
        # Wrap c_body into 3 clean lines (~58 chars)
        words = c_body.split()
        lines, cur = [], ""
        for wd in words:
            if len(cur) + len(wd) + 1 <= 62:
                cur = (cur + " " + wd).strip()
            else:
                lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        for li, ln in enumerate(lines[:3]):
            parts.append(f'<text x="74" y="{ry+86+li*20}" class="sans" font-size="12.5" fill="{INK_2}">{esc(ln)}</text>')
        parts.append(
            f'<rect x="74" y="{ry+150}" width="464" height="28" rx="8" fill="#FFF6ED" stroke="#F4D7B5" stroke-width="1"/>'
            f'<text x="90" y="{ry+168}" class="sans" font-size="11.5" font-weight="700" fill="#B45309">⚠  {esc(c_sym)}</text>'
        )

        # Arrow 1 -> 2
        parts.append(flow_chevron(554, ry + rh / 2, 0.78))

        # Middle zone: Direction + 4-step mini pipeline (x=596..1160)
        parts.append(
            f'<text x="612" y="{ry+40}" class="serif" font-size="18.5" font-weight="700" fill="{INK}">{esc(d_title)}</text>'
        )
        dwords = d_body.split()
        dlines, cur = [], ""
        for wd in dwords:
            if len(cur) + len(wd) + 1 <= 68:
                cur = (cur + " " + wd).strip()
            else:
                dlines.append(cur)
                cur = wd
        if cur:
            dlines.append(cur)
        for li, ln in enumerate(dlines[:3]):
            parts.append(f'<text x="612" y="{ry+68+li*20}" class="sans" font-size="12.5" fill="{INK_2}">{esc(ln)}</text>')

        for si, st in enumerate(steps):
            sx = 612 + si * 136
            sy = ry + 136
            parts.append(
                f'<rect x="{sx}" y="{sy}" width="124" height="38" rx="9" fill="{bg}" stroke="{col}" stroke-opacity="0.35" stroke-width="1.1"/>'
                f'<text x="{sx+62}" y="{sy+23}" text-anchor="middle" class="sans" font-size="11.2" font-weight="700" fill="{col}">{esc(st)}</text>'
            )
            if si < 3:
                parts.append(f'<text x="{sx+130}" y="{sy+23}" text-anchor="middle" class="sans" font-size="12" font-weight="800" fill="{CORAL}">→</text>')

        # Arrow 2 -> 3
        parts.append(flow_chevron(1162, ry + rh / 2, 0.78))

        # Right zone: Metric & Protocol card (x=1204..1658)
        parts.append(
            f'<rect x="1206" y="{ry+18}" width="452" height="{rh-36}" rx="12" fill="{EMERALD_B}" fill-opacity="0.65" stroke="#B9E1D4" stroke-width="1.2"/>'
            f'<text x="1226" y="{ry+46}" class="serif" font-size="16.5" font-weight="700" fill="{INK}">{esc(m_title)}</text>'
        )
        mwords = m_body.split()
        mlines, cur = [], ""
        for wd in mwords:
            if len(cur) + len(wd) + 1 <= 52:
                cur = (cur + " " + wd).strip()
            else:
                mlines.append(cur)
                cur = wd
        if cur:
            mlines.append(cur)
        for li, ln in enumerate(mlines[:3]):
            parts.append(f'<text x="1226" y="{ry+74+li*19}" class="sans" font-size="12" fill="{INK_2}">{esc(ln)}</text>')
        parts.append(
            f'<rect x="1226" y="{ry+134}" width="184" height="26" rx="13" fill="#FFFFFF" stroke="#B9E1D4" stroke-width="1"/>'
            f'<text x="1318" y="{ry+151}" text-anchor="middle" class="sans" font-size="11" font-weight="800" fill="{EMERALD_H}">Scope: {esc(scope)}</text>'
        )

    parts.append(
        f'<text x="44" y="1038" class="sans" font-size="11.5" fill="{INK_3}">Synthesized from Manuscript §6.3 (Challenges and Opportunities): pairing validity, grounding, cross-level traceability, and reproducible simulation protocols.</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def write_svg(name, content):
    OUT.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}.svg"
    path.write_text(content + "\n", encoding="utf-8")
    shutil.copy2(path, PUBLIC / f"{name}.svg")
    print("Composed SVG:", path.name)


def main():
    stats = load_stats()
    write_svg("repo-hero", repo_hero(stats))
    write_svg("concept-panorama", concept_panorama(stats))
    write_svg("survey-overview", survey_overview(stats))
    write_svg("fm-timeline", fm_timeline(stats))
    write_svg("taxonomy", taxonomy(stats))
    write_svg("research-agenda", research_agenda(stats))


if __name__ == "__main__":
    main()
