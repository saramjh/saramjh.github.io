"""A product directory profile is not the creator's separate community article.

The original public Disquiet product profile was independently opened
2026-12-05. Only the checking date is known; preserve both native URLs,
the project identity, and the meaning of an owner-managed listing.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "_data/recognitions.yml"
INCLUDE = ROOT / "_includes/portfolio-evidence.html"
ORIGINAL_KO = ROOT / "_posts/spoonie-disquiet-first-record-ko/2026-11-11-spoonie-disquiet-first-record-ko.md"
ORIGINAL_EN = ROOT / "_posts/spoonie-disquiet-first-record-en/2026-11-11-spoonie-disquiet-first-record-en.md"

def blocks():
    parts = re.split(r"(?m)^- id: ", DATA.read_text(encoding="utf-8"))[1:]
    return {part.splitlines()[0].strip(): part for part in parts}


class DisquietProductSourceTests(unittest.TestCase):
    def test_distinct_live_product_link_without_duplicate_article(self):
        records = blocks()
        self.assertEqual(len(records), 38)
        self.assertEqual(len(set(records)), 38)
        product = records["disquiet-spoonie-product-profile"]
        article = records["disquiet-spoonie-first-record"]
        self.assertRegex(product, r'(?m)^  project: spoonie$')
        self.assertRegex(product, r'(?m)^  type: listing$')
        self.assertRegex(product, r'(?m)^  status: confirmed$')
        self.assertRegex(product, r'(?m)^  title: "Spoonie \(스푸니\)"$')
        self.assertRegex(product, r'(?m)^  source: "Disquiet"$')
        self.assertRegex(
            product, r'(?m)^  url: "https://next\.disquiet\.io/products/spoonie"$'
        )
        self.assertRegex(
            article, r'(?m)^  url: "https://disquiet\.io/articles/MVsxQv"$'
        )
        self.assertRegex(article, r"(?m)^  type: publication$")
        self.assertIn("2026-10-13", article)

    def test_checked_date_is_not_fabricated_first_listing_date(self):
        product = blocks()["disquiet-spoonie-product-profile"]
        self.assertIn('verified_at: "2026-12-05"', product)
        self.assertNotRegex(product, r"(?m)^  date:")
        self.assertIn("initial listing date", product)
        self.assertIn("최초 등록일", product)
        source = INCLUDE.read_text(encoding="utf-8")
        self.assertIn("record.verified_at", source)
        self.assertIn("확인일", source)
        self.assertIn("Checked", source)

    def test_owner_managed_profile_not_independent_coverage_or_media_claim(self):
        product = blocks()["disquiet-spoonie-product-profile"]
        self.assertIn("managed by DevTestudinidae", product)
        self.assertIn("DevTestudinidae가 관리하는", product)
        self.assertIn("not given", product)
        self.assertNotIn("independent endorsement", product.lower())
        self.assertNotIn("image:", product)
        self.assertNotIn("mirror_url:", product)
        self.assertNotIn("published_at:", product)

    def test_original_bilingual_disquiet_developer_notes_remain_reachable(self):
        product = blocks()["disquiet-spoonie-product-profile"]
        self.assertIn('case_ko: "/spoonie-disquiet-first-record-ko/"', product)
        self.assertIn('case_en: "/spoonie-disquiet-first-record-en/"', product)
        for p in (ORIGINAL_EN, ORIGINAL_KO):
            self.assertTrue(p.exists(), str(p))
            self.assertIn("https://disquiet.io/articles/MVsxQv", p.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
