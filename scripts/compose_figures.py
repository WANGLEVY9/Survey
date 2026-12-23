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

INK = "#172726"
MUTED = "#5C6B68"
TEAL = "#0F766E"
BLUE = "#0072B2"
GREEN = "#009E73"
AMBER = "#E69F00"
VIOLET = "#8B5CF6"
PINK = "#CC79A7"


def webp_data(name, size):
    image = Image.open(ART / name).convert("RGBA")
    image.thumbnail(size, Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, format="WEBP", quality=88, method=6)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def img(data, x, y, w, h):
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" href="{data}"/>'


def icon(name, cx, cy, s, color):
    h = s / 2.0
    def P(d, fill="none"):
        return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{max(1.6, s*0.09)}" stroke-linecap="round" stroke-linejoin="round"/>'
    if name == "generate":
        return P(f"M{cx} {cy-h} L{cx+h*0.28} {cy-h*0.28} L{cx+h} {cy} L{cx+h*0.28} {cy+h*0.28} L{cx} {cy+h} L{cx-h*0.28} {cy+h*0.28} L{cx-h} {cy} L{cx-h*0.28} {cy-h*0.28} Z")
    if name == "execute":
        return f'<circle cx="{cx}" cy="{cy}" r="{h}" fill="none" stroke="{color}" stroke-width="{max(1.6,s*0.09)}"/>' + P(f"M{cx-h*0.3} {cy-h*0.45} L{cx+h*0.5} {cy} L{cx-h*0.3} {cy+h*0.45} Z", fill=color)
    if name == "diagnose":
        return f'<circle cx="{cx-h*0.2}" cy="{cy-h*0.2}" r="{h*0.6}" fill="none" stroke="{color}" stroke-width="{max(1.6,s*0.09)}"/>' + P(f"M{cx+h*0.25} {cy+h*0.25} L{cx+h*0.8} {cy+h*0.8}")
    if name == "repair":
        return f'<circle cx="{cx+h*0.4}" cy="{cy-h*0.4}" r="{h*0.45}" fill="none" stroke="{color}" stroke-width="{max(1.6,s*0.09)}"/>' + P(f"M{cx+h*0.4} {cy-h*0.85} V{cy-h*0.4} M{cx-h*0.7} {cy+h*0.7} L{cx+h*0.1} {cy-h*0.1}")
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
    return ""


def counts():
    assignments = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))["assignments"]
    sets = defaultdict(set)
    for item in assignments:
        sets[item["table_title"]].add(item["paper_id"])
    return {title: len(ids) for title, ids in sets.items()}


DEFS = """
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F8FBF9"/><stop offset="1" stop-color="#ECF3F0"/></linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0F766E"/><stop offset="0.55" stop-color="#0B5D57"/><stop offset="1" stop-color="#0072B2"/></linearGradient>
    <linearGradient id="band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#123B36"/><stop offset="0.6" stop-color="#0F766E"/><stop offset="1" stop-color="#0B5D57"/></linearGradient>
    <filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="7" stdDeviation="12" flood-color="#183D38" flood-opacity="0.10"/></filter>
    <marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#7D918D"/></marker>
    <style>
      .serif{font-family:Georgia,'Times New Roman',serif}.sans{font-family:Arial,Helvetica,sans-serif}
      .ink{fill:#172726}.muted{fill:#5C6B68}.label{font-size:13px;font-weight:700;letter-spacing:1.8px}
      .h2{font-size:24px;font-weight:700}.body{font-size:16px}.small{font-size:13px}.tiny{font-size:12px}
      .card{fill:#ffffff;stroke:#D8E3E0;stroke-width:1.4}
    </style>
  </defs>
"""


def survey_overview():
    c = counts()
    ads = webp_data("domain-ads.png", (420, 420))
    uav = webp_data("domain-uav.png", (420, 420))
    rob = webp_data("domain-robotics.png", (420, 420))
    core = webp_data("testing-core.png", (1200, 800))
    domains = [
        (ads, "#EAF3FA", BLUE, ["Autonomous driving"], ["Vehicles · traffic", "simulation"]),
        (uav, "#FCF3DF", AMBER, ["Uncrewed aerial", "vehicles"], ["Flight · missions", "telemetry"]),
        (rob, "#E7F4EE", GREEN, ["Robotic systems"], ["Manipulation · navigation", "control"]),
    ]
    left = []
    y = 252
    for art, tint, color, names, tags in domains:
        left.append(f'<g transform="translate(76 {y})"><rect width="310" height="118" rx="16" fill="{tint}"/>{img(art, 10, 17, 84, 84)}')
        ny = 40 if len(names) == 1 else 32
        for i, line in enumerate(names):
            left.append(f'<text x="108" y="{ny + i*20}" class="body ink" font-weight="700">{line}</text>')
        ty = ny + len(names)*20 + 6
        for i, line in enumerate(tags):
            left.append(f'<text x="108" y="{ty + i*17}" class="small muted">{line}</text>')
        left.append("</g>")
        y += 134
    tech = [
        ("prompt", BLUE, "#EAF3FA", "Prompt engineering", c.get("Prompt Engineering", 0)),
        ("ft", GREEN, "#E7F4EE", "Fine-tuning", c.get("Fine-Tuning", 0)),
        ("rag", AMBER, "#FCF3DF", "Retrieval-augmented generation", c.get("Retrieval-Augmented Generation", 0)),
        ("ma", VIOLET, "#F3EDF6", "Multi-agent collaboration", c.get("Multi-Agent Collaboration", 0)),
        ("other", MUTED, "#F0F3F2", "Other model techniques", c.get("Other Techniques", 0)),
    ]
    right = []
    y = 268
    for ic, color, tint, name, n in tech:
        right.append(f'<g transform="translate(1174 {y})"><rect width="350" height="56" rx="14" fill="{tint}"/>{icon(ic, 30, 28, 22, color)}<text x="54" y="34" class="body ink" font-weight="700" font-size="14">{name}</text><rect x="302" y="16" width="36" height="24" rx="12" fill="#ffffff" stroke="{color}" stroke-opacity="0.4"/><text x="320" y="33" text-anchor="middle" class="small" fill="{color}" font-weight="700">{n}</text></g>')
        y += 68
    stages = [("generate", TEAL, "#E1EFEA", "Generate"), ("execute", BLUE, "#EDF3F7", "Execute"), ("diagnose", VIOLET, "#F3EDF6", "Diagnose"), ("repair", AMBER, "#FAEEE3", "Repair")]
    chips = []
    x = 470
    for i, (ic, color, tint, name) in enumerate(stages):
        chips.append(f'<g transform="translate({x} 600)"><rect width="150" height="46" rx="23" fill="{tint}" stroke="{color}" stroke-opacity="0.35"/>{icon(ic, 26, 23, 18, color)}<text x="46" y="29" class="body" fill="{color}" font-weight="700" font-size="15">{name}</text></g>')
        if i < 3:
            chips.append(f'<path d="M{x+152} 623 H{x+168}" stroke="#7D918D" stroke-width="2" marker-end="url(#ar)"/>')
        x += 170
    chips.append('<path d="M1060 652 C1060 674 540 674 540 652" fill="none" stroke="#7D918D" stroke-width="1.6" stroke-dasharray="4 4" marker-end="url(#ar)"/>')
    chips.append('<text x="800" y="692" text-anchor="middle" class="tiny muted">feedback loop</text>')
    rel = [("shield", "Valid & effective", "scenarios"), ("eye", "Evidence-grounded", "assessment"), ("link", "Traceable tests", "across levels"), ("scale", "Reproducible", "comparison")]
    relx = []
    x = 40
    for i, (ic, a, b) in enumerate(rel):
        relx.append(f'<g transform="translate({x} 112)"><circle cx="16" cy="16" r="16" fill="#ffffff" fill-opacity="0.14"/>{icon(ic, 16, 16, 16, "#A9D8CB")}<text x="44" y="12" class="body" fill="#FFFFFF" font-weight="700" font-size="15">{a}</text><text x="44" y="32" class="small" fill="#CFE6DE">{b}</text></g>')
        x += 360
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 960" role="img" aria-labelledby="t d">
<title id="t">Large Models for Unmanned Autonomous Systems Testing</title>
<desc id="d">Three autonomous-system domains feed a four-stage testing loop supported by five model-technique families and four reliability priorities.</desc>
{DEFS}
<rect width="1600" height="960" rx="26" fill="url(#bg)"/>
<rect width="1600" height="10" fill="url(#bar)"/>
<g class="sans">
<text x="64" y="76" class="serif ink" font-size="39" font-weight="700" letter-spacing="-1">Large Models for Unmanned Autonomous Systems Testing</text>
<text x="66" y="112" class="muted" font-size="18">A living map of testing workflows, model techniques, system domains, and research gaps</text>
<g transform="translate(1300 46)"><rect width="236" height="40" rx="20" fill="#E1EFEA"/><circle cx="22" cy="20" r="5" fill="{TEAL}"/><text x="40" y="26" fill="#0B5D57" font-size="13" font-weight="700" letter-spacing="1.2">LIVING SURVEY</text></g>
<text x="1536" y="112" text-anchor="end" class="small muted">135 studies · 444 curated classification links</text>
<g filter="url(#sh)"><rect x="56" y="150" width="350" height="520" rx="20" class="card"/><rect x="430" y="150" width="700" height="520" rx="20" fill="#FFFFFF" stroke="#C7D9D4" stroke-width="1.4"/><rect x="1154" y="150" width="390" height="520" rx="20" class="card"/></g>
<text x="80" y="192" class="label muted">SYSTEM UNDER TEST</text>
<text x="80" y="226" class="h2 ink">Three domains</text>
{''.join(left)}
<text x="458" y="192" class="label" fill="{TEAL}">RQ1 · TESTING WORKFLOW</text>
<text x="458" y="226" class="h2 ink">A closed evidence loop</text>
<text x="458" y="252" class="small muted">Generate, execute, explain, repair — and feed the evidence back</text>
{img(core, 500, 268, 560, 320)}
{''.join(chips)}
<text x="1178" y="192" class="label muted">RQ2 · TECHNIQUES</text>
<text x="1178" y="226" class="h2 ink">Five families</text>
<text x="1178" y="250" class="small muted">Adapt, ground, coordinate</text>
{''.join(right)}
<path d="M406 410 H426" stroke="#7D918D" stroke-width="2" marker-end="url(#ar)"/>
<path d="M1130 410 H1150" stroke="#7D918D" stroke-width="2" marker-end="url(#ar)"/>
<g transform="translate(56 700)"><rect width="1488" height="180" rx="20" fill="url(#band)"/>
<text x="40" y="40" class="label" fill="#A9D8CB">RQ3 · CAPABILITIES, GRANULARITY &amp; RELIABILITY</text>
<text x="40" y="76" class="serif" font-size="24" font-weight="700" fill="#FFFFFF">From model output to trustworthy testing evidence</text>
<path d="M40 96 H1448" stroke="#3E625C"/>
{''.join(relx)}
</g>
<text x="64" y="930" class="tiny muted">Counts are distinct studies per family from the curated classification tables; conceptual layout is illustrative.</text>
</g>
</svg>
'''


def taxonomy():
    c = counts()
    ads = webp_data("domain-ads.png", (300, 300))
    uav = webp_data("domain-uav.png", (300, 300))
    rob = webp_data("domain-robotics.png", (300, 300))
    rq1 = [
        ("generate", TEAL, "Test scenario generation", c.get("Test Scenario Generation", 0), ["Automatic generation", "Knowledge / data / hybrid", "Evaluation · optimization · oracles"]),
        ("execute", BLUE, "Test execution", c.get("Test Execution", 0), ["Execution automation", "Configuration · orchestration", "Logs · trajectories · videos"]),
        ("diagnose", VIOLET, "Faults & diagnosis", c.get("Fault Localization and Diagnosis", 0), ["Fault localization", "Components · steps · code", "Fault types · root causes"]),
        ("repair", AMBER, "Test repair", c.get("Test Repair", 0), ["Online repair", "Runtime adaptation", "Offline code / plan / rule revision"]),
    ]
    rq2 = [
        ("prompt", BLUE, "Prompt engineering", c.get("Prompt Engineering", 0), ["Zero-shot · in-context", "Chain-of-thought · ToT", "Self-consistency"]),
        ("ft", GREEN, "Fine-tuning", c.get("Fine-Tuning", 0), ["Full fine-tuning", "Parameter-efficient", "Adapters · LoRA"]),
        ("rag", AMBER, "Retrieval", c.get("Retrieval-Augmented Generation", 0), ["Static knowledge RAG", "Dynamic memory RAG", "Dynamic knowledge RAG"]),
        ("ma", VIOLET, "Multi-agent", c.get("Multi-Agent Collaboration", 0), ["Centralized", "Decentralized", "Hierarchical structures"]),
        ("other", MUTED, "Other techniques", c.get("Other Techniques", 0), ["Knowledge distillation", "Tool augmentation", "Symbolic + formal methods"]),
    ]
    def cards(items, x0, y0, w, gap, h):
        out = []
        x = x0
        for ic, color, title, n, lines in items:
            out.append(f'<g transform="translate({x} {y0})"><rect width="{w}" height="{h}" rx="16" class="card" filter="url(#sh)"/>{icon(ic, 30, 34, 22, color)}<rect x="{w-52}" y="18" width="36" height="22" rx="11" fill="{color}" fill-opacity="0.12"/><text x="{w-34}" y="34" text-anchor="middle" class="small" fill="{color}" font-weight="700">{n}</text><text x="20" y="76" class="h2 ink" font-size="19">{title}</text>')
            for i, line in enumerate(lines):
                out.append(f'<text x="20" y="{104 + i*22}" class="small muted">{line}</text>')
            out.append("</g>")
            x += w + gap
        return "".join(out)
    rel = [("shield", "Capabilities", ["Memorization · reasoning", "Generalization · diversification", "Tool & environment interaction"]),
           ("link", "Testing granularity", ["System · module · function", "Scope claims to the", "system under test"]),
           ("eye", "Reliability", ["Hallucination prevention", "Detection · validation", "Mitigation"])]
    relout = []
    x = 40
    for ic, title, lines in rel:
        relout.append(f'<g transform="translate({x} 66)">{icon(ic, 16, 16, 20, "#A9D8CB")}<text x="44" y="22" class="h2" fill="#FFFFFF" font-size="20">{title}</text>')
        for i, line in enumerate(lines):
            relout.append(f'<text x="44" y="{50 + i*22}" class="small" fill="#CFE6DE">{line}</text>')
        relout.append("</g>")
        x += 480
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1060" role="img" aria-labelledby="t d">
<title id="t">A three-lens taxonomy for large-model-based unmanned autonomous system testing</title>
<desc id="d">RQ1 testing workflow, RQ2 model techniques, RQ3 capabilities, granularity and reliability, with per-family study counts.</desc>
{DEFS}
<rect width="1600" height="1060" rx="26" fill="url(#bg)"/>
<rect width="1600" height="10" fill="url(#bar)"/>
<g class="sans">
<text x="64" y="76" class="serif ink" font-size="38" font-weight="700" letter-spacing="-1">Three lenses. One connected research map.</text>
<text x="66" y="112" class="body muted">Categories are multi-label; badges show distinct studies per family.</text>
<g transform="translate(1200 30)">{img(ads, 0, 0, 110, 110)}{img(uav, 122, 0, 110, 110)}{img(rob, 244, 0, 110, 110)}</g>
<g transform="translate(56 150)"><rect width="1488" height="300" rx="22" fill="#EDF6F2"/><text x="28" y="40" class="label" fill="{TEAL}">RQ1 · HOW LARGE MODELS ENTER THE TESTING PROCESS</text>{cards(rq1, 26, 62, 344, 24, 210)}</g>
<g transform="translate(56 474)"><rect width="1488" height="290" rx="22" fill="#F4F1F7"/><text x="28" y="40" class="label" fill="#735185">RQ2 · HOW MODELS ARE ADAPTED AND SUPPORTED</text>{cards(rq2, 26, 62, 272, 20, 200)}</g>
<g transform="translate(56 788)"><rect width="1488" height="200" rx="22" fill="url(#band)"/><text x="28" y="40" class="label" fill="#A9D8CB">RQ3 · WHAT MAKES THE EVIDENCE TRUSTWORTHY</text>{''.join(relout)}</g>
<text x="64" y="1030" class="tiny muted">Counts are distinct studies per family from the curated classification tables.</text>
</g>
</svg>
'''


def research_agenda():
    rows = [
        ("shield", AMBER, "01 · VALIDITY", "Valid and effective test scenarios", "A failure count alone cannot separate an invalid test from a useful counterexample.", "Validity-aware search for system failures", "Check programs and constraints before guiding the next search step.", "valid-test rate + distinct failures"),
        ("eye", BLUE, "02 · ASSESSMENT", "Trustworthy assessment and diagnosis", "An observed failure, a proposed cause, and a successful correction are different claims.", "Evidence-grounded assessment and diagnosis", "Link judgments to frames, signals, and log intervals; allow deferral.", "missed failures + false alarms"),
        ("link", VIOLET, "03 · TRACEABILITY", "Requirements connected to tests at each level", "A syntactically valid property can still omit or misread the source requirement.", "Traceable tests across system levels", "Preserve requirement-to-check links and translation assumptions.", "independent requirement-fidelity review"),
        ("scale", GREEN, "04 · COMPARISON", "Interpretable simulation-based results", "Environment fidelity and evaluator accuracy can fail independently.", "Validated, reproducible simulation comparison", "Compare environment responses and judgments against recorded evidence.", "matched scenarios, prompts, budgets"),
    ]
    out = []
    y = 170
    for ic, color, tag, challenge, cdesc, direction, ddesc, measure in rows:
        out.append(f'''<g transform="translate(56 {y})"><rect width="1488" height="150" rx="18" fill="#FFFFFF" stroke="#D8E3E0" filter="url(#sh)"/>
<circle cx="52" cy="75" r="26" fill="{color}" fill-opacity="0.12"/>{icon(ic, 52, 75, 24, color)}
<text x="96" y="42" class="label" fill="{color}">{tag}</text>
<text x="96" y="74" class="h2 ink" font-size="21">{challenge}</text>
<text x="96" y="104" class="small muted">{cdesc}</text>
<path d="M700 75 H760" stroke="{TEAL}" stroke-width="2.4" marker-end="url(#ar)"/>
<text x="790" y="42" class="h2 ink" font-size="20">{direction}</text>
<text x="790" y="72" class="small muted">{ddesc}</text>
<rect x="790" y="92" width="{len(measure)*7+28}" height="30" rx="15" fill="{TEAL}" fill-opacity="0.10"/><text x="806" y="112" class="small" fill="{TEAL}" font-weight="700">measure: {measure}</text>
</g>''')
        y += 168
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-labelledby="t d">
<title id="t">From open challenges to testable research agendas</title>
<desc id="d">Four testing challenges paired with research directions and concrete measurements.</desc>
{DEFS}
<rect width="1600" height="900" rx="26" fill="url(#bg)"/>
<rect width="1600" height="10" fill="url(#bar)"/>
<g class="sans">
<text x="64" y="76" class="serif ink" font-size="38" font-weight="700" letter-spacing="-1">From open challenges to testable research agendas</text>
<text x="66" y="112" class="body muted">Each direction pairs an evidence problem with a comparison that reveals whether a method helps.</text>
<text x="96" y="152" class="label muted">OBSERVED CHALLENGE</text>
<text x="790" y="152" class="label" fill="{TEAL}">RESEARCH DIRECTION + MEASUREMENT</text>
{''.join(out)}
</g>
</svg>
'''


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
