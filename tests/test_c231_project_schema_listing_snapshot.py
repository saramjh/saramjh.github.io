"""Original historical Jekyll JSON-LD article dates vs currently serialized listing sources."""

from collections import Counter
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "_data/recognitions.yml"
EXPECTED_CURRENT = {"koreaves": 12, "space-atlas": 11, "spoonie": 3}
EXPECTED_HISTORIC = {"koreaves": 5, "space-atlas": 1, "spoonie": 2}


def confirmed_listing_counts():
    source = DATA.read_text(encoding="utf8")
    groups = re.split(r"(?m)^- id: ", source)[1:]
    counts = Counter()
    for group in groups:
        def field(name):
            match = re.search(r"(?m)^  " + name + r":\s*([^\n]+)", group)
            return match.group(1).strip().strip('"') if match else ""
        if field("status") == "confirmed" and field("type") == "listing":
            counts[field("project")] += 1
    return counts


class ProjectSchemaDatedSnapshotTest(unittest.TestCase):
    def article(self, language):
        slug = "jekyll-project-schema-date-" + language
        return (ROOT / "_posts" / slug / ("2026-11-13-" + slug + ".md")).read_text(encoding="utf8")

    def test_today_source_ledger_matches_explicit_project_counts(self):
        counts = confirmed_listing_counts()
        for name, number in EXPECTED_CURRENT.items():
            self.assertEqual(counts[name], number, name)
        self.assertEqual(sum(EXPECTED_CURRENT.values()), 26)

    def test_bilingual_posts_keep_initial_date_and_link_current_source(self):
        en = self.article("en")
        ko = self.article("ko")
        for lang, source in [("en", en), ("ko", ko)]:
            self.assertIn("2026-11-13", source)
            self.assertIn("December 5, 2026" if lang == "en" else "2026년 12월 5일", source)
            self.assertIn("https://next.disquiet.io/products/spoonie", source)
            self.assertIn("WebApplication.subjectOf", source)
            for slug in EXPECTED_CURRENT:
                self.assertIn("/portfolio/" + slug + "/", source)
            self.assertNotIn("\ufffd", source)
            self.assertNotIn("????", source)
        self.assertIn("five such entries", en)
        self.assertIn("one for [Space Atlas]", en)
        self.assertIn("two for [Spoonie]", en)
        self.assertIn("2026년 11월 13일 배포본", ko)
        self.assertIn("KoreAves](/portfolio/koreaves/) 5건", ko)
        self.assertIn("Space Atlas](/portfolio/space-atlas/) 1건", ko)
        self.assertIn("Spoonie](/portfolio/spoonie/) 2건", ko)
        self.assertIn("12 source-page references for KoreAves", en)
        self.assertIn("11 for Space Atlas", en)
        self.assertIn("three for Spoonie", en)
        self.assertIn("KoreAves 12건, Space Atlas 11건, Spoonie 3건", ko)

    def test_no_false_coverage_or_adoption_claim(self):
        en, ko = self.article("en"), self.article("ko")
        self.assertIn("managed by DevTestudinidae", en)
        self.assertIn("DevTestudinidae가 관리하는", ko)
        self.assertIn("do not establish independent recommendations", en)
        self.assertIn("독립적인 추천", ko)
        self.assertIn("최초 등재일", ko)
        schema = (ROOT / "_includes/seo_schema.html").read_text(encoding="utf8")
        self.assertIn("where: 'type', 'listing'", schema)
        self.assertIn('"subjectOf"', schema)
        self.assertNotIn('"endorsement"', schema)


if __name__ == "__main__":
    unittest.main()
