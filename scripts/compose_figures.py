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


def webp_data(name, size):
    image = Image.open(ART / name).convert("RGBA")
    image.thumbnail(size, Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, format="WEBP", quality=90, method=6)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def img(data, x, y, w, h):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" href="{data}"/>'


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


def survey_overview():
    c = counts()
    ads = webp_data("domain-ads.png", (300, 300))
    uav = webp_data("domain-uav.png", (300, 300))
    rob = webp_data("domain-robotics.png", (300, 300))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1010" role="img" aria-labelledby="t d"><title id="t">Large-model testing research map</title><desc id="d">System domains feed a four-stage testing workflow supported by five model-technique families, with reliability priorities.</desc>{DEFS}',
             '<rect width="1600" height="1010" fill="#f6f8fa"/>',
             f'<text x="40" y="58" class="serif ink" font-size="34" font-weight="700">Large Models for Unmanned Autonomous Systems Testing</text>',
             f'<text x="40" y="92" class="sans" font-size="16" fill="{INK}" opacity="0.65">Domains → testing workflow → model techniques, with cross-cutting reliability</text>']
    parts.append(panel(40, 120, 430, 660, BLUE_H, BLUE_B, "SYSTEM DOMAINS"))
    parts.append(panel(545, 120, 510, 660, ORANGE_H, ORANGE_B, "TESTING WORKFLOW"))
    parts.append(panel(1130, 120, 430, 660, GREEN_H, GREEN_B, "MODEL TECHNIQUES"))
    parts.append(big_arrow(478, 450))
    parts.append(big_arrow(1063, 450))
    domains = [(ads, "#eaf3fa", BLUE_H, "Autonomous driving", ["Vehicles", "Traffic", "Simulation"]),
               (uav, "#fcf3df", "#c07f22", "Uncrewed aerial", ["Flight", "Missions", "Telemetry"]),
               (rob, "#e7f4ee", GREEN_H, "Robotic systems", ["Manipulation", "Navigation", "Control"])]
    y = 210
    for art, tint, color, name, subs in domains:
        parts.append(f'<g><rect x="60" y="{y}" width="390" height="170" rx="14" fill="{tint}"/>{img(art, 72, y+25, 120, 120)}')
        parts.append(f'<text x="206" y="{y+52}" class="serif ink" font-size="21" font-weight="700">{name}</text>')
        cx, cy = 206, y + 70
        for s in subs:
            w = len(s) * 12 * 0.62 + 24
            if cx + w > 434:
                cx, cy = 206, cy + 32
            ch, _ = chip(cx, cy, s, "#ffffff", color, w=w, fs=12)
            parts.append(ch)
            cx += w + 8
        parts.append("</g>")
        y += 186
    stages = [("generate", "Generate", ["Scenarios", "Programs", "Oracles"]),
              ("execute", "Execute", ["Configure", "Orchestrate", "Monitor"]),
              ("diagnose", "Diagnose", ["Localize", "Root cause", "Explain"]),
              ("repair", "Repair", ["Online fix", "Offline fix", "Retest"])]
    pos = [(565, 210), (825, 210), (565, 480), (825, 480)]
    for (ic, name, subs), (px, py) in zip(stages, pos):
        parts.append(f'<g><rect x="{px}" y="{py}" width="230" height="250" rx="14" fill="#ffffff"/>{icon(ic, px+34, py+40, 30, ORANGE_H)}')
        parts.append(f'<text x="{px+62}" y="{py+48}" class="serif ink" font-size="21" font-weight="700">{name}</text>')
        cy = py + 76
        for s in subs:
            ch, w = chip(px+18, cy, s, ORANGE_B, "#a05f14", fs=12)
            parts.append(ch)
            cy += 34
        parts.append("</g>")
    parts.append(f'<path d="M1040 745 C1040 775 580 775 580 745" fill="none" stroke="{ARROW}" stroke-width="2.4" stroke-dasharray="6 5" marker-end="url(#ar)"/>')
    parts.append(f'<text x="810" y="792" text-anchor="middle" class="sans" font-size="13" fill="{INK}" opacity="0.7">feedback loop</text>')
    tech = [("prompt", "Prompt engineering", c.get("Prompt Engineering", 0), ["Zero-shot", "CoT", "ICL"]),
            ("ft", "Fine-tuning", c.get("Fine-Tuning", 0), ["Full", "LoRA", "Adapters"]),
            ("rag", "Retrieval (RAG)", c.get("Retrieval-Augmented Generation", 0), ["Static", "Memory", "Dynamic"]),
            ("ma", "Multi-agent", c.get("Multi-Agent Collaboration", 0), ["Central", "Decentral", "Hierarch."]),
            ("other", "Other techniques", c.get("Other Techniques", 0), ["Distill", "Tools", "Formal"])]
    y = 210
    for ic, name, n, subs in tech:
        parts.append(f'<g><rect x="1150" y="{y}" width="390" height="100" rx="14" fill="#ffffff"/>{icon(ic, 1180, y+34, 26, GREEN_H)}')
        parts.append(f'<text x="1206" y="{y+40}" class="serif ink" font-size="19" font-weight="700">{name}</text>')
        parts.append(f'<rect x="1480" y="{y+18}" width="44" height="26" rx="13" fill="{GREEN_B}"/><text x="1502" y="{y+36}" text-anchor="middle" class="sans" font-size="14" font-weight="700" fill="{GREEN_H}">{n}</text>')
        cx = 1168
        for s in subs:
            ch, w = chip(cx, y+58, s, GREEN_B, "#2c6b4f", fs=12)
            parts.append(ch)
            cx += w + 8
        parts.append("</g>")
        y += 112
    parts.append(f'<g><rect x="40" y="810" width="1520" height="150" rx="18" fill="{TEAL_H}"/>')
    parts.append(f'<text x="70" y="850" class="serif" font-size="24" font-weight="700" fill="#ffffff">Reliability across every stage</text>')
    rel = [("shield", "Valid & effective scenarios"), ("eye", "Evidence-grounded assessment"), ("link", "Traceable tests across levels"), ("scale", "Reproducible comparison")]
    x = 70
    for ic, label in rel:
        parts.append(f'{icon(ic, x+16, 905, 26, "#a9d8cb")}')
        parts.append(f'<text x="{x+42}" y="912" class="sans" font-size="16" font-weight="600" fill="#e4f0ec">{label}</text>')
        x += 380
    parts.append("</g>")
    parts.append(f'<text x="40" y="992" class="sans" font-size="12" fill="{INK}" opacity="0.55">Counts are distinct studies per family from the curated classification tables.</text>')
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


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for name, content in (("survey-overview.svg", survey_overview()), ("taxonomy.svg", taxonomy()), ("research-agenda.svg", research_agenda())):
        content = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)", "&amp;", content)
        path = OUT / name
        path.write_text(content, encoding="utf-8")
        shutil.copy2(path, PUBLIC / name)
        print("Composed", name)


if __name__ == "__main__":
    main()
