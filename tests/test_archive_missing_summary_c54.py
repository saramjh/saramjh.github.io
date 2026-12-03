"""Existing public posts need source-grounded archive descriptions."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SLUGS = (
    'asin-code-link-generator', 'en-logi-option-infinite-loading',
    'en-logi-option-infinite-loading-solution', 'kr-logi-option-infinite-loading',
    'kr-logi-option-infinite-loading-solution',
    'kr-macbook-external-monitor-flickering-solution',
    'macbook-external-monitor-flickering-solution', 'memo-via-url',
    'pay-calculator-for-part-time-job', 'screenshot-painter',
)

class LegacyDescriptionCoverage(unittest.TestCase):
    def test_all_original_legacy_index_entries_have_source_descriptions(self):
        for slug in SLUGS:
            with self.subTest(slug=slug):
                files = list((ROOT / '_posts' / slug).glob('*.md'))
                self.assertEqual(len(files), 1)
                fm = files[0].read_text('utf8').split('---', 2)[1]
                match = re.search(r'^description:\s*"(.+)"$', fm, re.M)
                self.assertIsNotNone(match)
                description = match.group(1)
                self.assertGreaterEqual(len(description), 65)
                self.assertLessEqual(len(description), 170)
                self.assertNotIn('???', description)
                self.assertNotIn('�', description)
                self.assertNotIn('<', description)

    def test_logitech_issue_posts_point_to_a_later_fix_not_current_unresolved_issue(self):
        for slug in ('en-logi-option-infinite-loading', 'kr-logi-option-infinite-loading'):
            fm = next((ROOT / '_posts' / slug).glob('*.md')).read_text('utf8').split('---', 2)[1]
            self.assertIn('patch' if slug.startswith('en-') else '패치', fm)

    def test_original_index_keeps_native_json_escaped_metadata(self):
        template = (ROOT / 'assets/search.json').read_text('utf8')
        self.assertIn('"description" : {{ post.description | jsonify }}', template)
        self.assertNotIn('post.excerpt | strip_html', template)

if __name__ == '__main__':
    unittest.main()
