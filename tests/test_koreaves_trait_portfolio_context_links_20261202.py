"""Keep the original KoreAves project case linked to its own source-bound trait article."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class KoreAvesTraitBridge(unittest.TestCase):
    def test_first_party_portfolio_has_direct_bilingual_links(self):
        body = (ROOT / "_projects" / "koreaves.md").read_text(encoding="utf-8")
        self.assertEqual(body.count("/koreaves-trait-evidence-types-en/"), 1)
        self.assertEqual(body.count("/koreaves-trait-evidence-types-ko/"), 1)
        for lang in ("en", "ko"):
            route = f"koreaves-trait-evidence-types-{lang}"
            self.assertTrue((ROOT / "_posts" / route / f"2026-12-02-{route}.md").is_file())
        for term in ("6,120", "612", "50", "five taxonomic concepts", "source-qualified", "November 29"):
            self.assertIn(term, body)
        self.assertIn("last_modified_at: 2026-12-02", body)
        self.assertNotIn("\ufffd", body)

    def test_original_source_credits_remain_present(self):
        body = (ROOT / "_projects" / "koreaves.md").read_text(encoding="utf-8")
        for route in ("koreaves-bou-when-records-become-maps-en",
                      "koreaves-oneearth-author-achievement-en",
                      "koreaves-ecolyst-public-qa-en",
                      "koreaves-regional-catalogue-enumeration-en"):
            self.assertIn(route, body)


if __name__ == "__main__":
    unittest.main()
