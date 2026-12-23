import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


class ResourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resources = json.loads((DATA / "resources.json").read_text(encoding="utf-8"))
        cls.papers = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))["papers"]

    def test_usage_counts_are_grounded_and_case_sensitive(self):
        carla = next(row for row in self.resources["simulators"] if row["name"] == "CARLA")
        expected = sum(bool(re.search(r"\bCARLA\b", paper.get("title", "") + " " + (paper.get("abstract") or ""))) for paper in self.papers)
        self.assertEqual(carla["usage"], expected)
        self.assertGreater(carla["usage"], 0)
        interaction = next((row for row in self.resources["datasets"] if row["name"] == "INTERACTION"), None)
        if interaction:
            self.assertEqual(interaction["usage"], sum(bool(re.search(r"\bINTERACTION\b", paper.get("title", "") + " " + (paper.get("abstract") or ""))) for paper in self.papers))

    def test_resource_links_are_http(self):
        for row in self.resources["simulators"] + self.resources["datasets"]:
            self.assertTrue(row["url"].startswith("https://") or row["url"].startswith("http://"), row["name"])

    def test_model_family_counts_match_papers(self):
        expected = {}
        for paper in self.papers:
            for family in paper.get("model_families", []):
                expected[family] = expected.get(family, 0) + 1
        actual = {row["name"]: row["usage"] for row in self.resources["model_families"]}
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
