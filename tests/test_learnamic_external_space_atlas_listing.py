"""Exact source-bounded listing, not a claim of dated editorial coverage or adoption."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = (ROOT / '_data/recognitions.yml').read_text(encoding='utf-8')


class LearnamicOriginalListing(unittest.TestCase):
    def test_one_exact_verified_directory_record_without_invented_date(self):
        rows = re.findall(r'(?ms)^- id: ([a-z0-9-]+)\n(.*?)(?=^- id: |\Z)', LEDGER)
        matches = [(rid, body) for rid, body in rows if rid == 'learnamic-space-atlas-reference']
        self.assertEqual(len(matches), 1)
        record = matches[0][1]
        self.assertIn('  project: space-atlas\n', record)
        self.assertIn('  type: listing\n', record)
        self.assertIn('  status: confirmed\n', record)
        self.assertIn('  source: "Learnamic"\n', record)
        self.assertIn('  url: "https://www.learnamic.com/learning-resources/space-atlas"\n', record)
        self.assertIn('  verified_at: "2026-12-03"\n', record)
        self.assertNotIn('\n  date: ', record, 'source page does not establish publication date')
        self.assertIn('  detail_ko: ', record)
        self.assertNotIn('  image:', record, 'do not copy third-party media')

    def test_two_original_context_pages_link_the_same_source(self):
        for locale, other in (("ko", "en"), ("en", "ko")):
            path = ROOT / "_posts" / f"space-atlas-learnamic-resource-{locale}" / f"2026-12-03-space-atlas-learnamic-resource-{locale}.md"
            content = path.read_text("utf8")
            self.assertIn(f"permalink: /space-atlas-learnamic-resource-{locale}/", content)
            self.assertIn(f"alternate_url: /space-atlas-learnamic-resource-{other}/", content)
            self.assertIn("https://www.learnamic.com/learning-resources/space-atlas", content)
            self.assertIn("/assets/images/portfolio/space-atlas-moon-phases.png", content)
            self.assertIn("date: 2026-12-03", content)
            self.assertNotIn("\ufffd", content)
            self.assertNotIn("????", content)
        for field, locale in (("case_ko", "ko"), ("case_en", "en")):
            self.assertIn(f'  {field}: "/space-atlas-learnamic-resource-{locale}/"', LEDGER)

    def test_unique_url_and_id_and_a_real_source_scope(self):
        ids = re.findall(r'(?m)^- id: ([a-z0-9-]+)$', LEDGER)
        urls = re.findall(r'(?m)^  url: "([^"]+)"$', LEDGER)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(urls), len(set(urls)))
        self.assertGreater(len(ids), 33)


if __name__ == '__main__':
    unittest.main()
