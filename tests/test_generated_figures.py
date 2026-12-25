import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "assets" / "figures"
PUBLIC_FIGURES = ROOT / "docs" / "assets" / "figures"


class GeneratedFigureTests(unittest.TestCase):
    def test_all_three_formats_are_nonempty_and_have_valid_signatures(self):
        for stem in ("publication-timeline", "research-landscape", "domain-rq-matrices", "citation-landscape", "simulator-usage", "dataset-usage", "model-families", "rq3-reliability"):
            png = FIGURES / f"{stem}.png"
            pdf = FIGURES / f"{stem}.pdf"
            svg = FIGURES / f"{stem}.svg"
            self.assertEqual(png.read_bytes()[:8], b"\x89PNG\r\n\x1a\n", stem)
            self.assertGreater(png.stat().st_size, 20_000, stem)
            self.assertEqual(pdf.read_bytes()[:4], b"%PDF", stem)
            self.assertGreater(pdf.stat().st_size, 5_000, stem)
            root = ET.parse(svg).getroot()
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")

    def test_publication_svg_contains_current_year_counts(self):
        summary = json.loads((ROOT / "data" / "summary.json").read_text(encoding="utf-8"))
        content = (FIGURES / "publication-timeline.svg").read_text(encoding="utf-8")
        for year, count in summary["years"].items():
            self.assertIn(f">{year}<", content)
            self.assertIn(f">{count}<", content)
        self.assertIn("Research output has expanded rapidly since 2023", content)

    def test_landscape_and_matrix_labels_cover_current_assignments(self):
        summary = json.loads((ROOT / "data" / "summary.json").read_text(encoding="utf-8"))
        assignments = json.loads((ROOT / "data" / "assignments.json").read_text(encoding="utf-8"))["assignments"]
        landscape = (FIGURES / "research-landscape.svg").read_text(encoding="utf-8")
        matrix = (FIGURES / "domain-rq-matrices.svg").read_text(encoding="utf-8")
        for table in summary["tables"][:9]:
            self.assertIn(f">{table['studies']} studies", landscape)
        cells = {}
        for item in assignments:
            if item["table_title"] == "Hallucination Handling":
                continue
            key = (item["domain"], item["table_title"], item["paper_id"])
            cells[key] = True
        pair_counts = {}
        for domain, table, _ in cells:
            pair_counts[(domain, table)] = pair_counts.get((domain, table), 0) + 1
        for count in pair_counts.values():
            self.assertIn(f">{count}<", matrix)
        self.assertIn("Distinct studies", matrix)

    def test_citation_svg_contains_top_counts(self):
        papers = json.loads((ROOT / "data" / "papers.json").read_text(encoding="utf-8"))["papers"]
        ranked = sorted([paper for paper in papers if paper.get("citation_count") is not None],
                        key=lambda paper: paper["citation_count"], reverse=True)[:15]
        content = (FIGURES / "citation-landscape.svg").read_text(encoding="utf-8")
        for paper in ranked:
            self.assertIn(f">{paper['citation_count']}  ·  {paper['year']}<", content)

    def test_public_assets_match_master_assets(self):
        for source in FIGURES.glob("*"):
            if source.suffix not in (".svg", ".png"):
                continue
            public = PUBLIC_FIGURES / source.name
            self.assertTrue(public.exists(), source.name)
            self.assertEqual(source.read_bytes(), public.read_bytes(), source.name)


if __name__ == "__main__":
    unittest.main()
