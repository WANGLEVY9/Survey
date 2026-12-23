import tempfile
import unittest
from pathlib import Path

from scripts.enrich_metadata import (
    best_title_match,
    classify_url,
    extract_model_families,
    extract_models,
    parse_reference_readme,
    reconstruct_abstract,
)


class EnrichmentTests(unittest.TestCase):
    def test_reconstruct_abstract_orders_tokens(self):
        inverted = {"hello": [0], "world": [1], "again": [2]}
        self.assertEqual(reconstruct_abstract(inverted), "hello world again")

    def test_extract_models_records_evidence(self):
        models = extract_models("A GPT-4o study", "We use GPT-4o for testing. Other text.")
        names = [model["name"] for model in models]
        self.assertIn("GPT-4o", names)
        self.assertTrue(any("GPT-4o" in model["evidence"] for model in models))

    def test_model_families_are_inferred_conservatively(self):
        families = extract_model_families("A VLM benchmark", "We evaluate a vision-language model and a diffusion model.")
        self.assertIn("VLM", families)
        self.assertIn("Diffusion Model", families)

    def test_classify_url(self):
        self.assertEqual(classify_url("https://github.com/example/repo"), "code")
        self.assertEqual(classify_url("https://arxiv.org/abs/2506.11526"), "article")
        self.assertEqual(classify_url("https://example.github.io/project"), "project")

    def test_best_title_match_requires_high_similarity(self):
        paper = {"title": "ChatScene: Knowledge-Enabled Safety-Critical Scenario Generation for Autonomous Vehicles", "year": 2024}
        results = [
            {"title": "ChatScene: Knowledge-Enabled Safety-Critical Scenario Generation for Autonomous Vehicles", "publication_year": 2024},
            {"title": "A completely different paper", "publication_year": 2024},
        ]
        work, score = best_title_match(paper, results)
        self.assertIsNotNone(work)
        self.assertGreater(score, 0.92)

    def test_parse_reference_readme_extracts_code_and_family(self):
        content = '''<details open>
<summary><strong>Scenario Generation (LLM)</strong></summary>

| Paper | Date | Venue | Code | Hardware |  Citation |
|:------|:-----|:------|:-----|:---------|:---------|
| [ChatScene: Knowledge-Enabled Safety-Critical Scenario Generation for Autonomous Vehicles](https://arxiv.org/abs/2405.12345) | 2024-05 | CVPR 2024 | [GitHub](https://github.com/example/chatscene) | API | 193 |
</details>
'''
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "README.md"
            path.write_text(content, encoding="utf-8")
            records = parse_reference_readme(path)
        record = records["title:chatsceneknowledgeenabledsafetycriticalscenariogenerationforautonomousvehicles"]
        self.assertEqual(record["model_family"], "LLM")
        self.assertEqual(record["code_url"], "https://github.com/example/chatscene")
        self.assertEqual(record["hardware"], "API")


if __name__ == "__main__":
    unittest.main()
