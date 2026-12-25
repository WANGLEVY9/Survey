#!/usr/bin/env python3
"""Compatibility entrypoint: compose and render repo-hero via SVG + Playwright."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "compose_figures.py")])
    venv_py = ROOT / ".venv" / "bin" / "python"
    py = str(venv_py) if venv_py.exists() else sys.executable
    subprocess.check_call([py, str(ROOT / "scripts" / "render_composed.py")])


if __name__ == "__main__":
    main()
