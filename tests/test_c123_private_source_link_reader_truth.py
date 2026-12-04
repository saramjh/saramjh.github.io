"""Keep private source revisions distinct from links public blog readers can open."""
import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUGS = (
    "koreaves-region-search-mobile-hotfix-en",
    "koreaves-region-search-mobile-hotfix-ko",
    "koreaves-selected-bird-share-links-en",
    "koreaves-selected-bird-share-links-ko",
)
DATES = (
    "2026-11-17",
    "2026-11-17",
    "2026-11-20",
    "2026-11-20",
)
ORIGINAL_REVISIONS = (
    "35052ecbbf4dfdc4b4a65867a06e1a00a436508e",
    "35052ecbbf4dfdc4b4a65867a06e1a00a436508e",
    "3135d7e041b1bdbf7f3f35cf70c2f7fc6640da4d",
    "3135d7e041b1bdbf7f3f35cf70c2f7fc6640da4d",
)

class PublicEvidenceReaderTest(unittest.TestCase):
    def test_four_original_bilingual_posts_no_longer_offer_private_github_as_public_evidence(self):
        for slug, date, revision in zip(SLUGS, DATES, ORIGINAL_REVISIONS):
            with self.subTest(slug=slug):
                original = ROOT / "_posts" / slug / f"{date}-{slug}.md"
                source = original.read_text("utf8")
                self.assertIn(f"permalink: /{slug}/", source)
                self.assertIn("alternate_lang:", source)
                self.assertIn(revision, source, "Preserve historical revision identity")
                self.assertNotIn("https://github.com/saramjh/koreaves/", source,
                                 "Private repository links return 404 for outside readers")
                self.assertIn("https://koreaves.com/", source)
                self.assertIn("2026" if slug.endswith("-en") else "2026", source)
                self.assertNotIn("\ufffd", source)
                self.assertNotIn("????", source)

    def test_production_build_changes_only_original_four_pages(self):
        before = os.getenv("DEV_C123_BASELINE_SITE_DIR")
        after = os.getenv("DEV_C123_SITE_DIR")
        if not before or not after:
            self.skipTest("Set baseline and candidate production directories")
        old, new = Path(before), Path(after)
        old_pages = list(old.rglob("*.html"))
        new_pages = list(new.rglob("*.html"))
        self.assertEqual(len(old_pages), 240)
        self.assertEqual(len(old_pages), len(new_pages))
        changed = {
            str(f.relative_to(old)) for f in old_pages
            if f.read_bytes() != (new / f.relative_to(old)).read_bytes()
        }
        self.assertEqual(changed, {f"{slug}/index.html" for slug in SLUGS})
        self.assertEqual(
            (old / "assets/search.json").read_bytes(),
            (new / "assets/search.json").read_bytes(),
        )
        for slug, revision in zip(SLUGS, ORIGINAL_REVISIONS):
            with self.subTest(slug=slug):
                rendered = (new / slug / "index.html").read_text("utf8")
                self.assertNotIn("https://github.com/saramjh/koreaves/", rendered)
                self.assertIn(revision, rendered)
        print("C123 four original public pages repaired; remaining 236 HTML and search index unchanged")

if __name__ == "__main__":
    unittest.main()
