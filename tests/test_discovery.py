import unittest

from scripts.discover import catalog_keys, candidate_keys, merge_candidates, normalize_title, work_to_candidate


class DiscoveryTests(unittest.TestCase):
    def test_title_normalization_handles_version_punctuation(self):
        self.assertEqual(normalize_title("DriveGen: A Test"), "drivegenatest")
        self.assertEqual(normalize_title("DriveGen—A Test"), "drivegenatest")

    def test_openalex_record_conversion_preserves_identifiers(self):
        work = {
            "id": "https://openalex.org/W1",
            "title": "A testing study",
            "publication_year": 2026,
            "publication_date": "2026-12-01",
            "doi": "https://doi.org/10.1000/Example",
            "type": "article",
            "primary_location": {
                "landing_page_url": "https://arxiv.org/abs/2612.12345",
                "pdf_url": "https://arxiv.org/pdf/2612.12345",
                "source": {"display_name": "arXiv"},
            },
            "authorships": [{"author": {"display_name": "A. Researcher"}}],
        }
        candidate = work_to_candidate(work, "ADS", "2026-12-22")
        self.assertEqual(candidate["doi"], "10.1000/example")
        self.assertEqual(candidate["arxiv"], "2612.12345")
        self.assertEqual(candidate["review_status"], "pending")
        self.assertEqual(candidate["discovered_by"], ["ADS"])
        self.assertIn("doi:10.1000/example", candidate_keys(candidate))

    def test_merge_excludes_known_canonical_records(self):
        known = catalog_keys([{"title": "Existing paper", "doi": "10.1000/existing", "arxiv": ""}])
        incoming = [{"title": "Existing paper", "doi": "10.1000/existing", "arxiv": "", "discovered_by": ["ADS"], "review_status": "pending"}]
        self.assertEqual(merge_candidates([], incoming, known), [])

    def test_merge_combines_discovery_domains_without_changing_review_state(self):
        existing = [{
            "openalex_id": "W1", "title": "A testing study", "doi": "10.1000/test", "arxiv": "",
            "discovered_by": ["ADS"], "discovered_on": "2026-12-01", "review_status": "deferred", "review_note": "Check full text",
        }]
        incoming = [{
            "openalex_id": "W1", "title": "A testing study", "doi": "10.1000/test", "arxiv": "",
            "discovered_by": ["Robotics"], "discovered_on": "2026-12-22", "review_status": "pending",
        }]
        merged = merge_candidates(existing, incoming, set())
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["discovered_by"], ["ADS", "Robotics"])
        self.assertEqual(merged[0]["review_status"], "deferred")
        self.assertEqual(merged[0]["review_note"], "Check full text")


if __name__ == "__main__":
    unittest.main()
