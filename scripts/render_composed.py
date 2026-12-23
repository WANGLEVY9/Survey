#!/usr/bin/env python3
"""Rasterize the composed conceptual SVGs to high-resolution PNGs (assets + public copy)."""

import re
import shutil
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "figures"
PUBLIC = ROOT / "docs" / "assets" / "figures"
NAMES = ("survey-overview", "taxonomy", "research-agenda", "fm-timeline")


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name in NAMES:
            svg = (OUT / f"{name}.svg").read_text(encoding="utf-8")
            match = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
            width, height = (int(float(v)) for v in match.groups())
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=2)
            page.set_content(f"<body style='margin:0'>{svg}</body>")
            page.locator("svg").screenshot(path=str(OUT / f"{name}.png"))
            shutil.copy2(OUT / f"{name}.png", PUBLIC / f"{name}.png")
            page.close()
            print("Rendered", name)
        browser.close()


if __name__ == "__main__":
    main()