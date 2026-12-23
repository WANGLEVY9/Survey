#!/usr/bin/env python3

import base64
import io
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets" / "art"
OUT = ROOT / "assets" / "figures"
PUBLIC = ROOT / "docs" / "assets" / "figures"


def webp_data(name, size):
    image = Image.open(ART / name).convert("RGBA")
    image.thumbnail(size, Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, format="WEBP", quality=88, method=6)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def image_tag(data, x, y, width, height):
    return f'<image x="{x}" y="{y}" width="{width}" height="{height}" preserveAspectRatio="xMidYMid meet" href="{data}"/>'


def survey_overview():
    ads = webp_data("domain-ads.png", (520, 520))
    uav = webp_data("domain-uav.png", (520, 520))
    robotics = webp_data("domain-robotics.png", (520, 520))
    core = webp_data("testing-core.png", (1400, 940))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">
  <title id="title">Large Models for Unmanned Autonomous Systems Testing</title>
  <desc id="desc">Three autonomous-system domains connect to a four-stage testing loop, supported by five large-model technique families and four reliability priorities.</desc>
  <defs>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#183D38" flood-opacity="0.10"/></filter>
    <linearGradient id="band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#173C37"/><stop offset="1" stop-color="#0F766E"/></linearGradient>
    <style>
      .serif{{font-family:Georgia,'Times New Roman',serif}}.sans{{font-family:Arial,Helvetica,sans-serif}}.ink{{fill:#172726}}.muted{{fill:#647472}}.label{{font-size:14px;font-weight:700;letter-spacing:1.8px}}.heading{{font-size:24px;font-weight:700}}.body{{font-size:17px}}.small{{font-size:14px}}.card{{fill:#ffffff;stroke:#D8E3E0;stroke-width:1.5}}
    </style>
  </defs>
  <rect width="1600" height="900" rx="28" fill="#F6F9F7"/>
  <path d="M0 0H1600V12H0z" fill="#0F766E"/>
  <g class="sans">
    <text x="72" y="74" class="serif ink" font-size="40" font-weight="700" letter-spacing="-1">Large Models for Unmanned Autonomous Systems Testing</text>
    <text x="74" y="112" class="muted" font-size="19">A living map of testing workflows, model techniques, system domains, and research gaps</text>
    <g transform="translate(1312 52)"><rect width="214" height="42" rx="21" fill="#E1EFEA"/><circle cx="24" cy="21" r="5" fill="#0F766E"/><text x="42" y="27" fill="#0B5D57" font-size="14" font-weight="700" letter-spacing="1.2">LIVING SURVEY</text></g>

    <g filter="url(#shadow)">
      <rect x="64" y="158" width="338" height="488" rx="20" class="card"/>
      <rect x="446" y="158" width="700" height="488" rx="20" fill="#FFFFFF" stroke="#C7D9D4" stroke-width="1.5"/>
      <rect x="1190" y="158" width="346" height="488" rx="20" class="card"/>
    </g>

    <text x="94" y="202" class="label" fill="#647472">SYSTEM UNDER TEST</text>
    <text x="94" y="238" class="heading ink">Three domains</text>
    <text x="94" y="266" class="small muted">One shared testing vocabulary</text>
    <g transform="translate(88 292)">
      <rect width="290" height="104" rx="16" fill="#EAF3FA"/>
      {image_tag(ads, 8, 6, 96, 96)}
      <text x="118" y="40" class="body ink" font-weight="700">Autonomous driving</text>
      <text x="118" y="66" class="small muted">Vehicles · traffic</text>
      <text x="118" y="86" class="small muted">simulation</text>
    </g>
    <g transform="translate(88 408)">
      <rect width="290" height="104" rx="16" fill="#FCF3DF"/>
      {image_tag(uav, 8, 6, 96, 96)}
      <text x="118" y="40" class="body ink" font-weight="700">Uncrewed aerial vehicles</text>
      <text x="118" y="66" class="small muted">Flight · missions</text>
      <text x="118" y="86" class="small muted">telemetry</text>
    </g>
    <g transform="translate(88 524)">
      <rect width="290" height="104" rx="16" fill="#E7F4EE"/>
      {image_tag(robotics, 8, 6, 96, 96)}
      <text x="118" y="40" class="body ink" font-weight="700">Robotic systems</text>
      <text x="118" y="66" class="small muted">Manipulation · navigation</text>
      <text x="118" y="86" class="small muted">control</text>
    </g>

    <text x="480" y="202" class="label" fill="#0F766E">RQ1 · TESTING WORKFLOW</text>
    <text x="480" y="238" class="heading ink">A closed evidence loop</text>
    <text x="480" y="266" class="small muted">Generate, execute, explain, repair—and feed the evidence back</text>
    {image_tag(core, 486, 286, 620, 300)}
    <g font-size="15" font-weight="700">
      <g transform="translate(486 596)"><rect width="142" height="34" rx="17" fill="#E1EFEA"/><text x="71" y="22" text-anchor="middle" fill="#0F766E">Generate</text></g>
      <g transform="translate(642 596)"><rect width="142" height="34" rx="17" fill="#EDF3F7"/><text x="71" y="22" text-anchor="middle" fill="#35647F">Execute</text></g>
      <g transform="translate(798 596)"><rect width="142" height="34" rx="17" fill="#F3EDF6"/><text x="71" y="22" text-anchor="middle" fill="#735185">Diagnose</text></g>
      <g transform="translate(954 596)"><rect width="142" height="34" rx="17" fill="#FAEEE3"/><text x="71" y="22" text-anchor="middle" fill="#9A5B20">Repair</text></g>
    </g>

    <text x="1220" y="202" class="label" fill="#647472">RQ2 · TECHNIQUES</text>
    <text x="1220" y="238" class="heading ink">Five families</text>
    <text x="1220" y="266" class="small muted">Adapt, ground, coordinate</text>
    <g class="body ink">
      <g transform="translate(1216 296)"><rect width="294" height="48" rx="12" fill="#EAF3FA"/><circle cx="24" cy="24" r="7" fill="#0072B2"/><text x="46" y="30" font-weight="700">Prompt engineering</text></g>
      <g transform="translate(1216 356)"><rect width="294" height="48" rx="12" fill="#E7F4EE"/><circle cx="24" cy="24" r="7" fill="#009E73"/><text x="46" y="30" font-weight="700">Fine-tuning</text></g>
      <g transform="translate(1216 416)"><rect width="294" height="48" rx="12" fill="#FCF3DF"/><circle cx="24" cy="24" r="7" fill="#E69F00"/><text x="46" y="30" font-size="15" font-weight="700">Retrieval-augmented generation</text></g>
      <g transform="translate(1216 476)"><rect width="294" height="48" rx="12" fill="#F3EDF6"/><circle cx="24" cy="24" r="7" fill="#8B5CF6"/><text x="46" y="30" font-weight="700">Multi-agent collaboration</text></g>
      <g transform="translate(1216 536)"><rect width="294" height="48" rx="12" fill="#F0F3F2"/><circle cx="24" cy="24" r="7" fill="#647472"/><text x="46" y="30" font-weight="700">Other model techniques</text></g>
    </g>

    <g transform="translate(64 682)">
      <rect width="1472" height="152" rx="20" fill="url(#band)"/>
      <text x="30" y="39" font-size="14" font-weight="700" letter-spacing="1.6" fill="#A9D8CB">RQ3 · CAPABILITIES, GRANULARITY &amp; RELIABILITY</text>
      <text x="30" y="76" class="serif" font-size="23" font-weight="700" fill="#FFFFFF">From model output to trustworthy testing evidence</text>
      <g font-size="16" fill="#E4F0EC">
        <text x="30" y="116">01  Valid and effective scenarios</text>
        <text x="390" y="116">02  Evidence-grounded assessment</text>
        <text x="795" y="116">03  Traceable tests across levels</text>
        <text x="1160" y="116">04  Reproducible comparison</text>
      </g>
      <path d="M30 94H1438" stroke="#3E625C"/>
    </g>
  </g>
</svg>
'''
    return svg


def taxonomy():
    ads = webp_data("domain-ads.png", (360, 360))
    uav = webp_data("domain-uav.png", (360, 360))
    robotics = webp_data("domain-robotics.png", (360, 360))
    core = webp_data("testing-core.png", (720, 480))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1040" role="img" aria-labelledby="title desc">
  <title id="title">A three-lens taxonomy for large-model-based unmanned autonomous system testing</title>
  <desc id="desc">RQ1 organizes the testing workflow, RQ2 organizes model techniques, and RQ3 organizes capabilities, testing levels, and open research priorities.</desc>
  <defs>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#183D38" flood-opacity="0.08"/></filter>
    <style>
      .serif{{font-family:Georgia,'Times New Roman',serif}}.sans{{font-family:Arial,Helvetica,sans-serif}}.ink{{fill:#172726}}.muted{{fill:#647472}}.h1{{font-size:40px;font-weight:700;letter-spacing:-1px}}.h2{{font-size:25px;font-weight:700}}.h3{{font-size:20px;font-weight:700}}.body{{font-size:17px}}.small{{font-size:15px}}.label{{font-size:14px;font-weight:700;letter-spacing:1.6px}}.card{{fill:#fff;stroke:#D8E3E0;stroke-width:1.5}}
    </style>
  </defs>
  <rect width="1600" height="1040" rx="28" fill="#F7FAF8"/>
  <g class="sans">
    <text x="64" y="72" class="serif h1 ink">Three lenses. One connected research map.</text>
    <text x="66" y="110" class="body muted">The taxonomy follows the survey’s research questions; categories are multi-label where the underlying study supports them.</text>
    <g transform="translate(1180 34)">{image_tag(ads, 0, 0, 120, 120)}{image_tag(uav, 130, 0, 120, 120)}{image_tag(robotics, 260, 0, 120, 120)}</g>

    <g transform="translate(56 158)">
      <rect width="1488" height="300" rx="22" fill="#EDF6F2"/>
      <text x="28" y="42" class="label" fill="#0F766E">RQ1 · HOW LARGE MODELS ENTER THE TESTING PROCESS</text>
      <g transform="translate(26 66)">
        <rect width="342" height="200" rx="16" class="card" filter="url(#shadow)"/>
        <text x="22" y="38" class="h3 ink">Test scenario generation</text>
        <text x="22" y="74" class="body ink">Automatic generation</text>
        <text x="22" y="100" class="small muted">Knowledge-, data-, hybrid-driven</text>
        <text x="22" y="134" class="body ink">Evaluation · optimization · oracles</text>
        <text x="22" y="162" class="small muted">Correctness · criticality · realism</text>
      </g>
      <g transform="translate(390 66)">
        <rect width="342" height="200" rx="16" class="card" filter="url(#shadow)"/>
        <text x="22" y="38" class="h3 ink">Test execution</text>
        <text x="22" y="78" class="body ink">Execution automation</text>
        <text x="22" y="106" class="small muted">Configuration · orchestration</text>
        <text x="22" y="144" class="body ink">Execution evaluation</text>
        <text x="22" y="172" class="small muted">Logs · trajectories · rollout videos</text>
      </g>
      <g transform="translate(754 66)">
        <rect width="342" height="200" rx="16" class="card" filter="url(#shadow)"/>
        <text x="22" y="38" class="h3 ink">Faults &amp; diagnosis</text>
        <text x="22" y="78" class="body ink">Fault localization</text>
        <text x="22" y="106" class="small muted">Components · steps · code regions</text>
        <text x="22" y="144" class="body ink">Fault diagnosis</text>
        <text x="22" y="172" class="small muted">Fault types · causes · recurring patterns</text>
      </g>
      <g transform="translate(1118 66)">
        <rect width="342" height="200" rx="16" class="card" filter="url(#shadow)"/>
        <text x="22" y="38" class="h3 ink">Test repair</text>
        <text x="22" y="78" class="body ink">Online repair</text>
        <text x="22" y="106" class="small muted">Runtime adaptation · safe continuation</text>
        <text x="22" y="144" class="body ink">Offline repair</text>
        <text x="22" y="172" class="small muted">Code · plans · rules · training scenarios</text>
      </g>
    </g>

    <g transform="translate(56 482)">
      <rect width="1488" height="270" rx="22" fill="#F4F1F7"/>
      <text x="28" y="42" class="label" fill="#735185">RQ2 · HOW MODELS ARE ADAPTED AND SUPPORTED</text>
      <g transform="translate(26 66)">
        <rect width="272" height="168" rx="16" class="card" filter="url(#shadow)"/>
        <text x="20" y="37" class="h3 ink">Prompt engineering</text>
        <text x="20" y="72" class="body ink">Zero-shot · in-context</text>
        <text x="20" y="102" class="body ink">Chain-of-thought</text>
        <text x="20" y="132" class="small muted">Self-consistency · ToT</text>
      </g>
      <g transform="translate(320 66)">
        <rect width="272" height="168" rx="16" class="card" filter="url(#shadow)"/>
        <text x="20" y="37" class="h3 ink">Fine-tuning</text>
        <text x="20" y="76" class="body ink">Full fine-tuning</text>
        <text x="20" y="108" class="body ink">Parameter-efficient</text>
        <text x="20" y="138" class="small muted">Adapters · LoRA</text>
      </g>
      <g transform="translate(614 66)">
        <rect width="272" height="168" rx="16" class="card" filter="url(#shadow)"/>
        <text x="20" y="37" class="h3 ink">Retrieval</text>
        <text x="20" y="74" class="body ink">Static knowledge RAG</text>
        <text x="20" y="104" class="body ink">Dynamic memory RAG</text>
        <text x="20" y="134" class="small muted">Dynamic knowledge RAG</text>
      </g>
      <g transform="translate(908 66)">
        <rect width="272" height="168" rx="16" class="card" filter="url(#shadow)"/>
        <text x="20" y="37" class="h3 ink">Multi-agent</text>
        <text x="20" y="76" class="body ink">Centralized</text>
        <text x="20" y="106" class="body ink">Decentralized</text>
        <text x="20" y="136" class="small muted">Hierarchical structures</text>
      </g>
      <g transform="translate(1202 66)">
        <rect width="258" height="168" rx="16" class="card" filter="url(#shadow)"/>
        <text x="20" y="37" class="h3 ink">Other techniques</text>
        <text x="20" y="76" class="body ink">Knowledge distillation</text>
        <text x="20" y="106" class="body ink">Tool augmentation</text>
        <text x="20" y="136" class="small muted">Symbolic + formal methods</text>
      </g>
    </g>

    <g transform="translate(56 776)">
      <rect width="1488" height="200" rx="22" fill="#173C37"/>
      <text x="28" y="40" class="label" fill="#A9D8CB">RQ3 · WHAT MAKES THE EVIDENCE TRUSTWORTHY</text>
      <g transform="translate(28 62)">
        <text x="0" y="24" class="h3" fill="#FFFFFF">Capabilities</text>
        <text x="0" y="56" class="body" fill="#E4F0EC">Memorization · reasoning · generalization</text>
        <text x="0" y="86" class="body" fill="#E4F0EC">Diversification · tool &amp; environment interaction</text>
      </g>
      <path d="M514 62V168" stroke="#41665F"/>
      <g transform="translate(548 62)">
        <text x="0" y="24" class="h3" fill="#FFFFFF">Testing granularity</text>
        <text x="0" y="56" class="body" fill="#E4F0EC">System · module · function</text>
        <text x="0" y="86" class="small" fill="#A9D8CB">Scope the claim to the system under test</text>
      </g>
      <path d="M1002 62V168" stroke="#41665F"/>
      <g transform="translate(1036 62)">
        <text x="0" y="24" class="h3" fill="#FFFFFF">Reliability</text>
        <text x="0" y="56" class="body" fill="#E4F0EC">Hallucination prevention</text>
        <text x="0" y="86" class="body" fill="#E4F0EC">Detection · validation · mitigation</text>
      </g>
    </g>
  </g>
</svg>
'''
    return svg


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)
    for name, content in (("survey-overview.svg", survey_overview()), ("taxonomy.svg", taxonomy())):
        path = OUT / name
        path.write_text(content, encoding="utf-8")
        shutil.copy2(path, PUBLIC / name)
        print("Composed", name)


if __name__ == "__main__":
    main()
