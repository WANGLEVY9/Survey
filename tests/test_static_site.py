import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.references = []
        self.labels_for = []
        self.inputs = []
        self.blank_links = []
        self.h1_count = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "h1":
            self.h1_count += 1
        if tag == "label" and "for" in attrs:
            self.labels_for.append(attrs["for"])
        if tag in ("input", "select", "textarea") and "id" in attrs:
            self.inputs.append(attrs["id"])
        if tag in ("img", "script", "link", "a"):
            key = "src" if tag in ("img", "script") else "href"
            if attrs.get(key):
                self.references.append(attrs[key])
        if tag == "a" and attrs.get("target") == "_blank":
            self.blank_links.append(attrs)


class StaticSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = AuditParser()
        cls.parser.feed((DOCS / "index.html").read_text(encoding="utf-8"))

    def test_ids_and_form_labels(self):
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))
        self.assertEqual(self.parser.h1_count, 1)
        for input_id in self.parser.inputs:
            if input_id == "global-search":
                continue
            self.assertIn(input_id, self.parser.labels_for)

    def test_external_blank_links_are_safe(self):
        for attrs in self.parser.blank_links:
            self.assertIn("noopener", attrs.get("rel", ""))
            self.assertIn("noreferrer", attrs.get("rel", ""))

    def test_local_assets_exist(self):
        for reference in self.parser.references:
            parsed = urlparse(reference)
            if parsed.scheme or reference.startswith(("#", "mailto:", "data:")):
                continue
            path = unquote(parsed.path)
            if not path or path == "./":
                continue
            self.assertTrue((DOCS / path).exists(), reference)

    def test_concept_svgs_have_accessible_titles_and_descriptions(self):
        for name in ("repo-hero.svg", "concept-panorama.svg", "survey-overview.svg", "fm-timeline.svg", "taxonomy.svg", "research-agenda.svg"):
            root = ET.parse(ROOT / "assets" / "figures" / name).getroot()
            namespace = {"svg": "http://www.w3.org/2000/svg"}
            self.assertIsNotNone(root.find("svg:title", namespace), name)
            self.assertIsNotNone(root.find("svg:desc", namespace), name)

    def test_no_framework_or_third_party_script_dependency(self):
        scripts = [reference for reference in self.parser.references if reference.endswith(".js")]
        self.assertEqual(scripts, ["app.js"])


if __name__ == "__main__":
    unittest.main()
