#!/usr/bin/env python3
"""Rasterize composed conceptual SVGs to 2x Retina PNGs and print-ready vector PDFs."""

import re
import shutil
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "figures"
PUBLIC = ROOT / "docs" / "assets" / "figures"
NAMES = (
    "repo-hero",
    "concept-panorama",
    "survey-overview",
    "fm-timeline",
    "taxonomy",
    "research-agenda",
)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name in NAMES:
            svg_path = OUT / f"{name}.svg"
            svg = svg_path.read_text(encoding="utf-8")
            match = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
            width, height = (int(float(v)) for v in match.groups())
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=2)
            html_doc = (
                "<!doctype html><html><head><meta charset='utf-8'>"
                "<style>@page{margin:0}html,body{margin:0;padding:0;width:100%;height:100%;overflow:hidden;background:transparent}"
                "svg{display:block;width:100%;height:100%}</style></head>"
                f"<body>{svg}</body></html>"
            )
            page.set_content(html_doc, wait_until="load")
            png_path = OUT / f"{name}.png"
            pdf_path = OUT / f"{name}.pdf"
            page.locator("svg").screenshot(path=str(png_path), omit_background=True)
            page.pdf(path=str(pdf_path), width=f"{width}px", height=f"{height}px", print_background=True, page_ranges="1")
            shutil.copy2(png_path, PUBLIC / png_path.name)
            shutil.copy2(pdf_path, PUBLIC / pdf_path.name)
            shutil.copy2(svg_path, PUBLIC / svg_path.name)
            page.close()
            print(f"Rendered {name}: PNG ({png_path.stat().st_size // 1024} KB) + PDF ({pdf_path.stat().st_size // 1024} KB)")
        browser.close()


if __name__ == "__main__":
    main()
