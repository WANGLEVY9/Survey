#!/usr/bin/env python3

import base64
import io
import json
import re
import shutil
from collections import defaultdict
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets" / "art"
OUT = ROOT / "assets" / "figures"
PUBLIC = ROOT / "docs" / "assets" / "figures"
DATA = ROOT / "data"

INK = "#20303c"
SERIF = "Georgia,'Times New Roman',serif"
SANS = "Arial,Helvetica,sans-serif"

BLUE_H, BLUE_B = "#3d8fc4", "#dcebf3"
ORANGE_H, ORANGE_B = "#e8923a", "#fbe8d2"
GREEN_H, GREEN_B = "#5aa87c", "#ddeee2"
TEAL_H, TEAL_B = "#0f766e", "#dcefe9"
VIOLET_H, VIOLET_B = "#7c5cbf", "#e9e2f6"
ARROW = "#e8705f"
GRAY_B = "#eceff1"
CREAM = "#fdf6ec"
MLLM_B, VLM_B, LLM_B = "#f8d9b8", "#fbe8d2", "#fdf3e3"
WM_B = "#eaf3fa"


def webp_data(name, size):
    image = Image.open(ART / name).convert("RGBA")
    image.thumbnail(size, Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, format="WEBP", quality=90, method=6)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def img(data, x, y, w, h, fit="meet"):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid {fit}" href="{data}"/>'


def photo(data, x, y, w, h, r, cid):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{img(data, x, y, w, h, fit="slice")}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="#ffffff" stroke-width="3"/>')


def icon(name, cx, cy, s, color):
    h = s / 2.0
    sw = max(1.8, s * 0.10)
    def P(d, fill="none"):
        return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
    if name == "generate":
        return P(f"M{cx} {cy-h} L{cx+h*0.28} {cy-h*0.28} L{cx+h} {cy} L{cx+h*0.28} {cy+h*0.28} L{cx} {cy+h} L{cx-h*0.28} {cy+h*0.28} L{cx-h} {cy} L{cx-h*0.28} {cy-h*0.28} Z")
    if name == "execute":
        return f'<circle cx="{cx}" cy="{cy}" r="{h}" fill="none" stroke="{color}" stroke-width="{sw}"/>' + P(f"M{cx-h*0.3} {cy-h*0.45} L{cx+h*0.5} {cy} L{cx-h*0.3} {cy+h*0.45} Z", fill=color)
    if name == "diagnose":
        return f'<circle cx="{cx-h*0.2}" cy="{cy-h*0.2}" r="{h*0.6}" fill="none" stroke="{color}" stroke-width="{sw}"/>' + P(f"M{cx+h*0.25} {cy+h*0.25} L{cx+h*0.85} {cy+h*0.85}")
    if name == "repair":
        return f'<circle cx="{cx+h*0.4}" cy="{cy-h*0.4}" r="{h*0.45}" fill="none" stroke="{color}" stroke-width="{sw}"/>' + P(f"M{cx+h*0.4} {cy-h*0.85} V{cy-h*0.4} M{cx-h*0.7} {cy+h*0.7} L{cx+h*0.1} {cy-h*0.1}")
    if name == "prompt":
        return P(f"M{cx-h} {cy-h*0.7} H{cx+h} V{cy+h*0.4} H{cx+h*0.2} L{cx-h*0.2} {cy+h*0.9} V{cy+h*0.4} H{cx-h} Z")
    if name == "ft":
        return P(f"M{cx-h} {cy-h*0.5} H{cx+h} M{cx-h} {cy} H{cx+h} M{cx-h} {cy+h*0.5} H{cx+h}") + f'<circle cx="{cx-h*0.3}" cy="{cy-h*0.5}" r="{h*0.22}" fill="{color}"/><circle cx="{cx+h*0.3}" cy="{cy}" r="{h*0.22}" fill="{color}"/><circle cx="{cx-h*0.1}" cy="{cy+h*0.5}" r="{h*0.22}" fill="{color}"/>'
    if name == "rag":
        return P(f"M{cx-h} {cy-h*0.8} h{h*0.9} v{1.6*h} h{h*0.9} Z M{cx} {cy-h*0.8} h{h*0.9} v{1.6*h} h{h*0.9} Z M{cx} {cy-h*0.8} V{cy+h*0.8}")
    if name == "ma":
        return f'<circle cx="{cx}" cy="{cy-h*0.6}" r="{h*0.3}" fill="{color}"/><circle cx="{cx-h*0.7}" cy="{cy+h*0.5}" r="{h*0.3}" fill="{color}"/><circle cx="{cx+h*0.7}" cy="{cy+h*0.5}" r="{h*0.3}" fill="{color}"/>' + P(f"M{cx} {cy-h*0.3} L{cx-h*0.6} {cy+h*0.3} M{cx} {cy-h*0.3} L{cx+h*0.6} {cy+h*0.3} M{cx-h*0.4} {cy+h*0.5} H{cx+h*0.4}")
    if name == "other":
        return P(f"M{cx-h*0.8} {cy-h*0.8} h{h*0.7} v{h*0.7} h{h*0.7} Z M{cx+h*0.1} {cy-h*0.8} h{h*0.7} v{h*0.7} h{h*0.7} Z M{cx-h*0.8} {cy+h*0.1} h{h*0.7} v{h*0.7} h{h*0.7} Z M{cx+h*0.1} {cy+h*0.1} h{h*0.7} v{h*0.7} h{h*0.7} Z")
    if name == "shield":
        return P(f"M{cx} {cy-h} L{cx+h*0.8} {cy-h*0.6} V{cy+h*0.1} Q{cx+h*0.8} {cy+h*0.7} {cx} {cy+h} Q{cx-h*0.8} {cy+h*0.7} {cx-h*0.8} {cy+h*0.1} V{cy-h*0.6} Z")
    if name == "eye":
        return P(f"M{cx-h} {cy} Q{cx} {cy-h*0.9} {cx+h} {cy} Q{cx} {cy+h*0.9} {cx-h} {cy} Z") + f'<circle cx="{cx}" cy="{cy}" r="{h*0.3}" fill="{color}"/>'
    if name == "link":
        return P(f"M{cx-h*0.2} {cy-h*0.5} a{h*0.5} {h*0.5} 0 0 1 {h*0.7} {h*0.7} M{cx+h*0.2} {cy+h*0.5} a{h*0.5} {h*0.5} 0 0 1 {h*0.7} {h*0.7}")
    if name == "scale":
        return P(f"M{cx} {cy-h} V{cy+h*0.6} M{cx-h*0.8} {cy-h*0.5} H{cx+h*0.8} M{cx-h*0.8} {cy-h*0.5} l{h*0.3} {h*0.6} h{h*0.6} Z M{cx+h*0.8} {cy-h*0.5} l{h*0.3} {h*0.6} h{h*0.6} Z M{cx-h*0.4} {cy+h*0.6} H{cx+h*0.4}")
    if name == "car":
        return P(f"M{cx-h} {cy+h*0.3} l{h*0.25} {h*0.6} c{h*0.1} {h*0.3} {h*0.3} {h*0.4} {h*0.5} {h*0.4} h{h*1.0} c{h*0.2} 0 {h*0.4} {h*0.1} {h*0.5} {h*0.4} l{h*0.25} {h*0.6} M{cx-h} {cy+h*0.3} h{2*h} v{h*0.5} h{2*h} Z M{cx-h*0.6} {cy+h*0.8} v{h*0.3} M{cx+h*0.6} {cy+h*0.8} v{h*0.3}")
    if name == "doc":
        return P(f"M{cx-h*0.7} {cy-h} H{cx+h*0.3} L{cx+h*0.7} {cy-h*0.6} V{cy+h} H{cx-h*0.7} Z M{cx-h*0.4} {cy-h*0.3} H{cx+h*0.4} M{cx-h*0.4} {cy} H{cx+h*0.4} M{cx-h*0.4} {cy+h*0.3} H{cx+h*0.2}")
    if name == "list":
        return P(f"M{cx-h*0.6} {cy-h*0.6} H{cx+h*0.8} M{cx-h*0.6} {cy} H{cx+h*0.8} M{cx-h*0.6} {cy+h*0.6} H{cx+h*0.8}") + f'<circle cx="{cx-h*0.85}" cy="{cy-h*0.6}" r="{h*0.14}" fill="{color}"/><circle cx="{cx-h*0.85}" cy="{cy}" r="{h*0.14}" fill="{color}"/><circle cx="{cx-h*0.85}" cy="{cy+h*0.6}" r="{h*0.14}" fill="{color}"/>'
    if name == "sensor":
        return P(f"M{cx-h} {cy-h*0.5} H{cx+h} V{cy+h*0.2} H{cx-h} Z M{cx-h*0.3} {cy+h*0.2} V{cy+h*0.7} M{cx+h*0.3} {cy+h*0.2} V{cy+h*0.7} M{cx-h*0.5} {cy+h*0.7} H{cx+h*0.5}") + f'<circle cx="{cx}" cy="{cy-h*0.15}" r="{h*0.28}" fill="none" stroke="{color}" stroke-width="{sw}"/>'
    if name == "video":
        return P(f"M{cx-h} {cy-h*0.6} H{cx+h*0.4} V{cy+h*0.6} H{cx-h} Z M{cx+h*0.4} {cy-h*0.2} L{cx+h} {cy-h*0.5} V{cy+h*0.5} L{cx+h*0.4} {cy+h*0.2}") + f'<circle cx="{cx-h*0.3}" cy="{cy}" r="{h*0.22}" fill="{color}"/>'
    if name == "map":
        return P(f"M{cx-h} {cy-h*0.7} L{cx-h*0.3} {cy-h} L{cx+h*0.3} {cy-h*0.7} L{cx+h} {cy-h} V{cy+h*0.7} L{cx+h*0.3} {cy+h} L{cx-h*0.3} {cy+h*0.7} L{cx-h} {cy+h} Z M{cx-h*0.3} {cy-h} V{cy+h*0.7} M{cx+h*0.3} {cy-h*0.7} V{cy+h}") + f'<circle cx="{cx}" cy="{cy}" r="{h*0.18}" fill="{color}"/>'
    if name == "code":
        return P(f"M{cx-h*0.4} {cy-h*0.6} L{cx-h} {cy} L{cx-h*0.4} {cy+h*0.6} M{cx+h*0.4} {cy-h*0.6} L{cx+h} {cy} L{cx+h*0.4} {cy+h*0.6} M{cx+h*0.15} {cy-h*0.8} L{cx-h*0.15} {cy+h*0.8}")
    if name == "check":
        return P(f"M{cx-h*0.8} {cy-h*0.8} H{cx+h*0.8} V{cy+h*0.8} H{cx-h*0.8} Z M{cx-h*0.45} {cy} L{cx-h*0.1} {cy+h*0.4} L{cx+h*0.5} {cy-h*0.4}")
    if name == "globe":
        return f'<circle cx="{cx}" cy="{cy}" r="{h}" fill="none" stroke="{color}" stroke-width="{sw}"/>' + P(f"M{cx-h} {cy} H{cx+h} M{cx} {cy-h} V{cy+h} M{cx-h*0.5} {cy-h*0.8} Q{cx} {cy} {cx-h*0.5} {cy+h*0.8} M{cx+h*0.5} {cy-h*0.8} Q{cx} {cy} {cx+h*0.5} {cy+h*0.8}")
    if name == "cube":
        return P(f"M{cx} {cy-h} L{cx+h} {cy-h*0.5} V{cy+h*0.5} L{cx} {cy+h} L{cx-h} {cy+h*0.5} V{cy-h*0.5} Z M{cx-h} {cy-h*0.5} L{cx} {cy} L{cx+h} {cy-h*0.5} M{cx} {cy} V{cy+h}")
    return ""


def chip(x, y, text, tint, color, w=None, fs=13):
    w = w or (len(text) * fs * 0.62 + 24)
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{tint}"/>'
            f'<text x="{x+w/2}" y="{y+18}" text-anchor="middle" font-family="{SANS}" font-size="{fs}" fill="{color}" font-weight="600">{text}</text></g>'), w


def counts():
    assignments = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))["assignments"]
    sets = defaultdict(set)
    for item in assignments:
        sets[item["table_title"]].add(item["paper_id"])
    return {t: len(s) for t, s in sets.items()}


DEFS = f"""
  <defs>
    <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#20303c" flood-opacity="0.12"/></filter>
    <marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{ARROW}"/></marker>
    <style>
      .serif{{font-family:{SERIF}}}.sans{{font-family:{SANS}}}
      .ink{{fill:{INK}}}
    </style>
  </defs>
"""


def panel(x, y, w, h, header, body, title, subtitle=None):
    hh = 64
    out = [f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{body}"/>',
           f'<path d="M{x} {y+18} Q{x} {y} {x+18} {y} H{x+w-18} Q{x+w} {y} {x+w} {y+18} V{y+hh} H{x} Z" fill="{header}"/>',
           f'<text x="{x+w/2}" y="{y+42}" text-anchor="middle" class="serif" font-size="26" font-weight="700" fill="#ffffff">{title}</text>']
    if subtitle:
        out.append(f'<text x="{x+w/2}" y="{y+hh+26}" text-anchor="middle" class="sans" font-size="13" fill="{INK}" opacity="0.7">{subtitle}</text>')
    out.append("</g>")
    return "".join(out)


def big_arrow(x, y):
    return f'<path d="M{x} {y-14} h34 v-12 l30 26 l-30 26 v-12 h-34 Z" fill="{ARROW}"/>'


def small_arrow(x, y):
    return f'<path d="M{x} {y-10} h16 v-9 l24 19 l-24 19 v-9 h-16 Z" fill="{ARROW}"/>'


def side_row(x, y, ic, label, color=INK, fs=15):
    return (f'{icon(ic, x+16, y+10, 24, color)}'
            f'<text x="{x+40}" y="{y+16}" class="serif ink" font-size="{fs}" font-weight="700">{label}</text>')


def survey_overview():
    ads = webp_data("domain-ads.png", (320, 640))
    rob = webp_data("domain-robotics.png", (320, 640))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" role="img" aria-labelledby="t d"><title id="t">Large-model testing architecture</title><desc id="d">Inputs feed nested large-model families (multimodal, vision-language, language, diffusion, world) that drive the testing workflow and produce testing evidence, supported by shared datasets and simulators.</desc>{DEFS}',
             '<rect width="1600" height="1000" fill="#f7f9fb"/>',
             f'<text x="40" y="52" class="serif ink" font-size="32" font-weight="700">Large-Model Testing of Unmanned Autonomous Systems</text>',
             f'<text x="40" y="86" class="sans" font-size="15" fill="{INK}" opacity="0.65">Inputs → nested model families → testing evidence, on shared datasets &amp; simulators.</text>']

    # Left gray column: inputs + outputs
    parts.append(f'<g filter="url(#sh)"><rect x="40" y="120" width="180" height="430" rx="16" fill="{GRAY_B}"/></g>')
    parts.append(f'<text x="60" y="158" class="serif ink" font-size="22" font-weight="700">Inputs</text>')
    y = 186
    for ic, label in [("doc", "Requirements"), ("list", "Logs"), ("sensor", "Sensor"), ("video", "Video"), ("map", "Map"), ("code", "Code / action")]:
        parts.append(side_row(60, y, ic, label, fs=14))
        y += 58
    parts.append(f'<g filter="url(#sh)"><rect x="40" y="570" width="180" height="310" rx="16" fill="{GRAY_B}"/></g>')
    parts.append(f'<text x="60" y="608" class="serif ink" font-size="22" font-weight="700">Outputs</text>')
    y = 636
    for ic, label in [("generate", "Scenario programs"), ("check", "Test oracles"), ("diagnose", "Fault reports"), ("repair", "Repairs"), ("scale", "Evaluation")]:
        parts.append(side_row(60, y, ic, label, fs=13))
        y += 48

    # Center cream panel: nested model families
    parts.append(f'<g filter="url(#sh)"><rect x="260" y="120" width="820" height="760" rx="18" fill="{CREAM}"/></g>')
    parts.append(f'<text x="670" y="164" text-anchor="middle" class="serif ink" font-size="26" font-weight="700">Large Models for Testing</text>')
    parts.append(f'<rect x="280" y="190" width="780" height="86" rx="12" fill="#eceae4"/>')
    parts.append(f'<text x="670" y="216" text-anchor="middle" class="serif ink" font-size="18" font-weight="700">Testing Workflow</text>')
    tx = 300
    for ic, label in [("generate", "Generation"), ("execute", "Execution"), ("diagnose", "Diagnosis"), ("repair", "Repair"), ("check", "Oracle")]:
        parts.append(f'{icon(ic, tx+12, 250, 22, "#a05f14")}')
        parts.append(f'<text x="{tx+30}" y="256" class="serif ink" font-size="15" font-weight="700">{label}</text>')
        tx += 152

    # Multimodal -> Vision-Language -> Language nesting
    parts.append(f'<rect x="280" y="300" width="380" height="560" rx="14" fill="{MLLM_B}"/>')
    parts.append(f'<text x="470" y="336" text-anchor="middle" class="serif ink" font-size="20" font-weight="700">Multimodal LLMs</text>')
    for i, ic in enumerate(["doc", "sensor", "video", "map", "code"]):
        parts.append(icon(ic, 320 + i * 70, 372, 22, "#b06a1f"))
    parts.append(f'<rect x="300" y="400" width="340" height="200" rx="12" fill="{VLM_B}"/>')
    parts.append(f'<text x="470" y="432" text-anchor="middle" class="serif ink" font-size="18" font-weight="700">Vision-Language Models</text>')
    for i, ic in enumerate(["doc", "sensor"]):
        parts.append(icon(ic, 430 + i * 80, 468, 22, "#b06a1f"))
    parts.append(f'<rect x="320" y="490" width="300" height="92" rx="10" fill="{LLM_B}"/>')
    parts.append(f'<text x="470" y="516" text-anchor="middle" class="serif ink" font-size="16" font-weight="700">Large Language Models</text>')
    parts.append(icon("doc", 470, 540, 20, "#b06a1f"))
    parts.append(f'<rect x="410" y="552" width="120" height="26" rx="8" fill="#ffffff"/><text x="470" y="570" text-anchor="middle" class="serif ink" font-size="14" font-weight="700">Transformer</text>')
    parts.append(f'<rect x="300" y="620" width="340" height="220" rx="12" fill="#ffffff"/>')
    parts.append(f'<text x="470" y="650" text-anchor="middle" class="serif ink" font-size="16" font-weight="700">Adaptation &amp; support</text>')
    ay = 672
    for ic, label in [("prompt", "Prompt engineering"), ("rag", "Retrieval (RAG)"), ("ma", "Multi-agent collaboration")]:
        parts.append(f'{icon(ic, 330, ay+10, 22, "#b06a1f")}')
        parts.append(f'<text x="356" y="{ay+16}" class="serif ink" font-size="14" font-weight="700">{label}</text>')
        ay += 52

    # Diffusion models
    parts.append(f'<rect x="680" y="300" width="190" height="560" rx="14" fill="{BLUE_B}"/>')
    parts.append(f'<text x="775" y="336" text-anchor="middle" class="serif ink" font-size="18" font-weight="700">Diffusion Models</text>')
    for i, ic in enumerate(["doc", "sensor", "video", "map"]):
        parts.append(icon(ic, 705 + i * 47, 372, 18, BLUE_H))
    parts.append(photo(ads, 695, 400, 160, 300, 12, "clip-dm"))
    parts.append(f'<rect x="695" y="720" width="160" height="120" rx="12" fill="#ffffff"/>')
    for i, label in enumerate(["Text → scene", "Video rollout"]):
        ch, w = chip(775 - (len(label) * 12 * 0.62 + 24) / 2, 740 + i * 44, label, BLUE_B, "#1f5f8b", fs=12)
        parts.append(ch)

    # World models
    parts.append(f'<rect x="890" y="300" width="170" height="560" rx="14" fill="{WM_B}"/>')
    parts.append(f'<text x="975" y="336" text-anchor="middle" class="serif ink" font-size="18" font-weight="700">World Models</text>')
    for i, ic in enumerate(["doc", "sensor", "video", "globe"]):
        parts.append(icon(ic, 915 + i * 40, 372, 16, BLUE_H))
    parts.append(f'<rect x="905" y="400" width="140" height="70" rx="10" fill="none" stroke="{BLUE_H}" stroke-width="2" stroke-dasharray="6 5"/>')
    parts.append(f'<text x="975" y="428" text-anchor="middle" class="serif ink" font-size="14" font-weight="700">Diffusion OR</text>')
    parts.append(f'<text x="975" y="452" text-anchor="middle" class="serif ink" font-size="14" font-weight="700">Transformer</text>')
    parts.append(photo(rob, 905, 490, 140, 210, 12, "clip-wm"))
    parts.append(f'<rect x="905" y="720" width="140" height="120" rx="12" fill="#ffffff"/>')
    for i, label in enumerate(["Prediction", "Rollout"]):
        ch, w = chip(975 - (len(label) * 12 * 0.62 + 24) / 2, 740 + i * 44, label, WM_B, "#1f5f8b", fs=12)
        parts.append(ch)

    # Right column: datasets & simulators + reliability
    parts.append(f'<g filter="url(#sh)"><rect x="1120" y="120" width="440" height="300" rx="16" fill="{GRAY_B}"/></g>')
    parts.append(f'<text x="1140" y="158" class="serif ink" font-size="22" font-weight="700">Datasets &amp; Simulators</text>')
    marks = [("CARLA", "#1f6feb"), ("SUMO", "#2da44e"), ("AirSim", "#0969da"), ("Gazebo", "#e8923a"),
             ("nuScenes", "#0f766e"), ("Waymo", "#3d8fc4"), ("highD", "#57606a"), ("MetaDrive", "#7c5cbf")]
    for i, (name, color) in enumerate(marks):
        mx = 1150 + (i % 2) * 200
        my = 200 + (i // 2) * 52
        parts.append(f'<text x="{mx}" y="{my}" class="sans" font-size="17" font-weight="800" fill="{color}">{name}</text>')
    parts.append(f'<g filter="url(#sh)"><rect x="1120" y="440" width="440" height="440" rx="16" fill="{GREEN_B}"/></g>')
    parts.append(f'<text x="1140" y="478" class="serif ink" font-size="22" font-weight="700">Evidence &amp; Reliability</text>')
    y = 510
    for ic, label, sub in [("shield", "Valid scenarios", "programs & constraints checked"),
                           ("eye", "Grounded assessment", "judgments linked to evidence"),
                           ("link", "Traceable tests", "requirement-to-check links"),
                           ("scale", "Reproducible comparison", "matched scenarios & budgets")]:
        parts.append(f'{icon(ic, 1156, y+16, 26, GREEN_H)}')
        parts.append(f'<text x="1186" y="{y+12}" class="serif ink" font-size="17" font-weight="700">{label}</text>')
        parts.append(f'<text x="1186" y="{y+36}" class="sans" font-size="13" fill="{INK}" opacity="0.7">{sub}</text>')
        y += 92

    parts.append(small_arrow(222, 500))
    parts.append(small_arrow(1082, 500))
    parts.append(f'<text x="40" y="960" class="sans" font-size="12" fill="{INK}" opacity="0.55">Family nesting follows the survey model taxonomy; per-family study counts appear in the taxonomy figure. Platforms are community resources.</text>')
    parts.append("</svg>")
    return "".join(parts)


def taxonomy():
    c = counts()
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1150" role="img" aria-labelledby="t d"><title id="t">Three-lens taxonomy</title><desc id="d">RQ1 testing workflow, RQ2 model techniques, RQ3 reliability, with per-family counts and sub-techniques.</desc>{DEFS}',
             '<rect width="1600" height="1150" fill="#f6f8fa"/>',
             f'<text x="40" y="58" class="serif ink" font-size="34" font-weight="700">Three lenses. One connected research map.</text>',
             f'<text x="40" y="92" class="sans" font-size="16" fill="{INK}" opacity="0.65">Multi-label categories; badges show distinct studies per family.</text>']
    rq1 = [("generate", "Test scenario generation", c.get("Test Scenario Generation", 0), ["Knowledge-driven", "Data-driven", "Hybrid", "Evaluation", "Optimization", "Oracles"]),
           ("execute", "Test execution", c.get("Test Execution", 0), ["Automation", "Orchestration", "Log eval", "Video eval"]),
           ("diagnose", "Faults & diagnosis", c.get("Fault Localization and Diagnosis", 0), ["Localization", "Root cause", "Fault types"]),
           ("repair", "Test repair", c.get("Test Repair", 0), ["Online", "Offline", "Code / plan / rule"])]
    parts.append(panel(40, 120, 1520, 330, TEAL_H, TEAL_B, "RQ1 · TESTING WORKFLOW"))
    x = 60
    for ic, name, n, subs in rq1:
        parts.append(f'<g><rect x="{x}" y="200" width="360" height="230" rx="14" fill="#ffffff"/>{icon(ic, x+30, 236, 26, TEAL_H)}')
        parts.append(f'<text x="{x+56}" y="243" class="serif ink" font-size="19" font-weight="700">{name}</text>')
        parts.append(f'<rect x="{x+300}" y="216" width="44" height="26" rx="13" fill="{TEAL_B}"/><text x="{x+322}" y="234" text-anchor="middle" class="sans" font-size="14" font-weight="700" fill="{TEAL_H}">{n}</text>')
        cx, cy = x + 18, 268
        for s in subs:
            w = len(s) * 12 * 0.66 + 24
            if cx + w > x + 344:
                cx, cy = x + 18, cy + 34
            ch, _ = chip(cx, cy, s, TEAL_B, "#0b5d57", w=w, fs=12)
            parts.append(ch)
            cx += w + 8
        parts.append("</g>")
        x += 376
    rq2 = [("prompt", "Prompt engineering", c.get("Prompt Engineering", 0), ["Zero-shot", "ICL", "CoT", "ToT", "Self-consist."]),
           ("ft", "Fine-tuning", c.get("Fine-Tuning", 0), ["Full", "PEFT", "LoRA", "Adapters"]),
           ("rag", "Retrieval", c.get("Retrieval-Augmented Generation", 0), ["Static KB", "Dyn. memory", "Dyn. knowledge"]),
           ("ma", "Multi-agent", c.get("Multi-Agent Collaboration", 0), ["Centralized", "Decentralized", "Hierarchical"]),
           ("other", "Other", c.get("Other Techniques", 0), ["Distillation", "Tool aug.", "Symbolic", "Formal"])]
    parts.append(panel(40, 480, 1520, 330, VIOLET_H, VIOLET_B, "RQ2 · MODEL TECHNIQUES"))
    x = 60
    for ic, name, n, subs in rq2:
        parts.append(f'<g><rect x="{x}" y="560" width="288" height="230" rx="14" fill="#ffffff"/>{icon(ic, x+28, 596, 24, VIOLET_H)}')
        parts.append(f'<text x="{x+52}" y="602" class="serif ink" font-size="18" font-weight="700">{name}</text>')
        parts.append(f'<rect x="{x+232}" y="576" width="42" height="26" rx="13" fill="{VIOLET_B}"/><text x="{x+253}" y="594" text-anchor="middle" class="sans" font-size="14" font-weight="700" fill="{VIOLET_H}">{n}</text>')
        cx, cy = x + 16, 628
        for s in subs:
            w = len(s) * 12 * 0.66 + 24
            if cx + w > x + 272:
                cx, cy = x + 16, cy + 34
            ch, _ = chip(cx, cy, s, VIOLET_B, "#5b3f96", w=w, fs=12)
            parts.append(ch)
            cx += w + 8
        parts.append("</g>")
        x += 302
    parts.append(f'<g><rect x="40" y="840" width="1520" height="250" rx="18" fill="{TEAL_H}"/>')
    parts.append(f'<text x="70" y="884" class="serif" font-size="24" font-weight="700" fill="#ffffff">RQ3 · WHAT MAKES THE EVIDENCE TRUSTWORTHY</text>')
    cols = [("shield", "Capabilities", ["Memorization", "Reasoning", "Generalization", "Diversification", "Tool & env."]),
            ("link", "Testing granularity", ["System", "Module", "Function"]),
            ("eye", "Reliability", ["Hallucination prevention", "Detection", "Validation", "Mitigation"])]
    x = 70
    for ic, title, subs in cols:
        parts.append(f'{icon(ic, x+16, 930, 26, "#a9d8cb")}')
        parts.append(f'<text x="{x+44}" y="938" class="serif" font-size="20" font-weight="700" fill="#ffffff">{title}</text>')
        cy = 962
        for s in subs:
            parts.append(f'<text x="{x+44}" y="{cy}" class="sans" font-size="14" fill="#cfe6de">{s}</text>')
            cy += 24
        x += 500
    parts.append("</g>")
    parts.append(f'<text x="40" y="1122" class="sans" font-size="12" fill="{INK}" opacity="0.55">Counts are distinct studies per family from the curated classification tables.</text>')
    parts.append("</svg>")
    return "".join(parts)


def research_agenda():
    rows = [
        ("shield", "#c07f22", "01 · VALIDITY", "Valid and effective test scenarios", "A failure count alone cannot separate an invalid test from a useful counterexample.", "Validity-aware search for system failures", "Check programs and constraints before guiding the next search step.", "valid-test rate + distinct failures"),
        ("eye", BLUE_H, "02 · ASSESSMENT", "Trustworthy assessment and diagnosis", "An observed failure, a proposed cause, and a successful correction are different claims.", "Evidence-grounded assessment and diagnosis", "Link judgments to frames, signals, and log intervals; allow deferral.", "missed failures + false alarms"),
        ("link", VIOLET_H, "03 · TRACEABILITY", "Requirements connected to tests at each level", "A syntactically valid property can still omit or misread the source requirement.", "Traceable tests across system levels", "Preserve requirement-to-check links and translation assumptions.", "independent requirement-fidelity review"),
        ("scale", GREEN_H, "04 · COMPARISON", "Interpretable simulation-based results", "Environment fidelity and evaluator accuracy can fail independently.", "Validated, reproducible simulation comparison", "Compare environment responses and judgments against recorded evidence.", "matched scenarios, prompts, budgets"),
    ]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 940" role="img" aria-labelledby="t d"><title id="t">From challenges to research agendas</title><desc id="d">Four testing challenges paired with research directions and measurements.</desc>{DEFS}',
             '<rect width="1600" height="940" fill="#f6f8fa"/>',
             f'<text x="40" y="58" class="serif ink" font-size="34" font-weight="700">From open challenges to testable research agendas</text>',
             f'<text x="40" y="92" class="sans" font-size="16" fill="{INK}" opacity="0.65">Each direction pairs an evidence problem with a comparison that reveals whether a method helps.</text>',
             f'<text x="120" y="140" class="sans" font-size="13" font-weight="700" letter-spacing="1.5" fill="{INK}" opacity="0.6">OBSERVED CHALLENGE</text>',
             f'<text x="820" y="140" class="sans" font-size="13" font-weight="700" letter-spacing="1.5" fill="{TEAL_H}">RESEARCH DIRECTION + MEASUREMENT</text>']
    y = 160
    for ic, color, tag, challenge, cdesc, direction, ddesc, measure in rows:
        parts.append(f'<g filter="url(#sh)"><rect x="40" y="{y}" width="1520" height="170" rx="16" fill="#ffffff"/>')
        parts.append(f'<rect x="40" y="{y}" width="10" height="170" rx="5" fill="{color}"/>')
        parts.append(f'<circle cx="96" cy="{y+85}" r="28" fill="{color}" fill-opacity="0.12"/>{icon(ic, 96, y+85, 26, color)}')
        parts.append(f'<text x="140" y="{y+44}" class="sans" font-size="13" font-weight="700" letter-spacing="1.4" fill="{color}">{tag}</text>')
        parts.append(f'<text x="140" y="{y+78}" class="serif ink" font-size="22" font-weight="700">{challenge}</text>')
        parts.append(f'<text x="140" y="{y+112}" class="sans" font-size="14" fill="{INK}" opacity="0.7">{cdesc}</text>')
        parts.append(f'<path d="M740 {y+85} H800" stroke="{ARROW}" stroke-width="3" marker-end="url(#ar)"/>')
        parts.append(f'<text x="820" y="{y+52}" class="serif ink" font-size="21" font-weight="700">{direction}</text>')
        parts.append(f'<text x="820" y="{y+84}" class="sans" font-size="14" fill="{INK}" opacity="0.7">{ddesc}</text>')
        mw = len(measure) * 7.4 + 90
        parts.append(f'<rect x="820" y="{y+104}" width="{mw}" height="32" rx="16" fill="{TEAL_B}"/><text x="838" y="{y+125}" class="sans" font-size="13" font-weight="700" fill="{TEAL_H}">measure: {measure}</text>')
        parts.append("</g>")
        y += 188
    parts.append("</svg>")
    return "".join(parts)


def fm_timeline():
    lanes = [
        ("World Models", WM_B, BLUE_H, 80, [
            (2018, "World Models", True), (2023, "GAIA-1", False), (2024, "DriveDreamer-2", False), (2025, "Cosmos", False)]),
        ("Diffusion Models", BLUE_B, BLUE_H, 200, [
            (2020, "DDPM", False), (2022, "Stable Diffusion", False), (2023, "DALL-E 3", False), (2024, "Sora", False), (2025, "Video WMs", False)]),
        ("Multimodal LLMs", MLLM_B, "#b06a1f", 320, [
            (2023, "GPT-4V", False), (2024, "Gemini 1.5", False), (2025, "GPT-4o / omni", False)]),
        ("Vision-Language Models", VLM_B, "#b06a1f", 440, [
            (2021, "CLIP", False), (2022, "Flamingo", False), (2023, "LLaVA", False), (2024, "GPT-4V", False), (2025, "Qwen2.5-VL", False)]),
        ("Large Language Models", LLM_B, "#b06a1f", 560, [
            (2017, "Transformer", True), (2018, "BERT / GPT", False), (2020, "GPT-3", False), (2022, "ChatGPT", False), (2023, "GPT-4", False), (2024, "o1", False), (2025, "DeepSeek-R1", False)]),
    ]
    def xpos(year):
        return 140 + (year - 2017) * (1380 / 8.0)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 780" role="img" aria-labelledby="t d"><title id="t">Timeline of the development of foundation models</title><desc id="d">Swimlane timeline from 2017 to 2025 for language, vision-language, multimodal, diffusion and world models, with conceptual milestones highlighted.</desc>{DEFS}',
             '<rect width="1600" height="780" fill="#f7f9fb"/>',
             f'<text x="80" y="44" class="serif ink" font-size="30" font-weight="700">Timeline of the Development of Foundation Models</text>',
             f'<text x="80" y="70" class="sans" font-size="14" fill="{INK}" opacity="0.65">Highlighted entries mark key conceptual milestones; lanes stack language → vision-language → multimodal, with diffusion and world models in parallel.</text>']
    for label, body, color, y, entries in lanes:
        parts.append(f'<rect x="80" y="{y}" width="1480" height="112" rx="12" fill="{body}"/>')
        parts.append(f'<text x="96" y="{y+26}" class="serif ink" font-size="15" font-weight="700">{label}</text>')
        for year, name, origin in entries:
            x = xpos(year)
            cy = y + 56
            anchor = "end" if year >= 2024 else "start"
            tx = x + 8 if anchor == "end" else x - 8
            if origin:
                w = len(name) * 7.6 + 16
                rx = tx - w if anchor == "end" else tx
                parts.append(f'<rect x="{rx}" y="{cy+10}" width="{w}" height="24" rx="6" fill="#ffe45c"/>')
            parts.append(f'<circle cx="{x}" cy="{cy-14}" r="6" fill="{color}"/>')
            parts.append(f'<text x="{tx}" y="{cy+27}" text-anchor="{anchor}" class="serif ink" font-size="13" font-weight="700">{name}</text>')
            parts.append(f'<text x="{tx}" y="{cy+45}" text-anchor="{anchor}" class="sans" font-size="11" fill="{INK}" opacity="0.6">{year}</text>')
    parts.append(f'<path d="M120 720 H1520" stroke="#9aa4ad" stroke-width="6"/>')
    parts.append(f'<path d="M1520 708 l26 12 l-26 12 Z" fill="#9aa4ad"/>')
    for year in range(2017, 2026):
        x = xpos(year)
        parts.append(f'<path d="M{x} 706 l-12 20 h24 Z" fill="#9aa4ad"/>')
        parts.append(f'<text x="{x}" y="756" text-anchor="middle" class="serif ink" font-size="18" font-weight="700">{year}</text>')
    parts.append("</svg>")
    return "".join(parts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for name, content in (("survey-overview.svg", survey_overview()), ("taxonomy.svg", taxonomy()),
                          ("research-agenda.svg", research_agenda()), ("fm-timeline.svg", fm_timeline())):
        content = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)", "&amp;", content)
        path = OUT / name
        path.write_text(content, encoding="utf-8")
        shutil.copy2(path, PUBLIC / name)
        print("Composed", name)


if __name__ == "__main__":
    main()