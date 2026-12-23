import csv
import json
import unittest
from collections import Counter
from pathlib import Path

from scripts.build import make_summary

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


class CatalogRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paper_document = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))
        cls.assignment_document = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))
        cls.papers = cls.paper_document["papers"]
        cls.assignments = cls.assignment_document["assignments"]

    def test_initial_snapshot_counts(self):
        self.assertEqual(len(self.papers), 135)
        self.assertEqual(len(self.assignments), 444)
        self.assertEqual(Counter(paper["domain"] for paper in self.papers), {"ADS": 90, "UAV": 14, "Robotics": 29, "Cross-domain": 2})
        self.assertEqual(Counter(paper["year"] for paper in self.papers), {2022: 1, 2023: 7, 2024: 36, 2025: 59, 2026: 32})

    def test_generated_summary_matches_canonical_data(self):
        expected = make_summary(self.paper_document, self.assignments)
        actual = json.loads((DATA / "summary.json").read_text(encoding="utf-8"))
        self.assertEqual(actual, expected)

    def test_identifiers_are_unique(self):
        self.assertEqual(len({paper["id"] for paper in self.papers}), len(self.papers))
        self.assertEqual(len({paper["citation_key"] for paper in self.papers}), len(self.papers))
        self.assertEqual(len({item["id"] for item in self.assignments}), len(self.assignments))

    def test_every_paper_has_a_resolvable_record_url(self):
        for paper in self.papers:
            self.assertTrue(paper["url"].startswith(("https://", "http://")), paper["id"])

    def test_rq_table_coverage(self):
        self.assertEqual({item["rq"] for item in self.assignments}, {"RQ1", "RQ2", "RQ3"})
        counts = Counter(item["table_title"] for item in self.assignments)
        self.assertEqual(counts["Test Scenario Generation"], 134)
        self.assertEqual(counts["Prompt Engineering"], 164)
        self.assertEqual(counts["Hallucination Handling"], 30)

    def test_csv_exports_have_exact_row_counts(self):
        with (DATA / "papers.csv").open(encoding="utf-8-sig", newline="") as handle:
            self.assertEqual(len(list(csv.DictReader(handle))), len(self.papers))
        with (DATA / "assignments.csv").open(encoding="utf-8-sig", newline="") as handle:
            self.assertEqual(len(list(csv.DictReader(handle))), len(self.assignments))

    def test_bibtex_export_has_one_entry_per_paper(self):
        content = (DATA / "papers.bib").read_text(encoding="utf-8")
        self.assertEqual(content.count("\n@"), len(self.papers))
        for paper in self.papers:
            self.assertIn("Catalog ID: " + paper["id"], content)

    def test_browser_data_is_current(self):
        browser = json.loads((ROOT / "docs" / "data" / "catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(len(browser["papers"]), len(self.papers))
        self.assertEqual(len(browser["assignments"]), len(self.assignments))
        self.assertEqual(browser["summary"], make_summary(self.paper_document, self.assignments))

    def test_catalog_and_readme_contain_every_paper_row(self):
        catalog = (ROOT / "CATALOG.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(sum(line.startswith("| [") for line in catalog.splitlines()), len(self.papers))
        generated = readme.split("<!-- BEGIN GENERATED CATALOG -->", 1)[1].split("<!-- END GENERATED CATALOG -->", 1)[0]
        self.assertEqual(sum(line.startswith("| [") for line in generated.splitlines()), len(self.papers))

    def test_catalog_includes_code_hardware_column(self):
        catalog = (ROOT / "CATALOG.md").read_text(encoding="utf-8")
        self.assertIn("| Code / Hardware |", catalog)

    def test_readme_resources_section_is_generated(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        generated = readme.split("<!-- BEGIN GENERATED RESOURCES -->", 1)[1].split("<!-- END GENERATED RESOURCES -->", 1)[0]
        self.assertIn("Simulation platforms", generated)
        self.assertIn("Datasets", generated)
        self.assertIn("Model families", generated)

    def test_candidates_cannot_be_auto_accepted(self):
        document = json.loads((DATA / "candidates.json").read_text(encoding="utf-8"))
        for candidate in document["candidates"]:
            self.assertIn(candidate["review_status"], {"pending", "rejected", "deferred"})


if __name__ == "__main__":
    unittest.main()
