"""Archive progressive enhancement: avoid an inert search control without JavaScript."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ArchiveNoJSSearchContract(unittest.TestCase):
    def test_nojs_search_control_is_hidden_but_static_browse_remains(self):
        archive = (ROOT / 'archive.html').read_text(encoding='utf-8')
        # No-JS user flow: the existing list is the functional fallback.
        self.assertIn('id="archive-browse-section"', archive)
        self.assertIn('id="search-input"', archive)
        self.assertRegex(archive, r'(?is)<noscript>\s*<style>\s*\.search-article\s*\{\s*display\s*:\s*none\s*;?\s*\}\s*</style>\s*</noscript>')
        self.assertNotIn('<noscript><script', archive)

    def test_original_js_search_pipeline_and_live_status_are_unchanged(self):
        archive = (ROOT / 'archive.html').read_text(encoding='utf-8')
        footer = (ROOT / '_includes/footer.html').read_text(encoding='utf-8')
        self.assertIn('id="search-result-status" role="status" aria-live="polite"', archive)
        self.assertIn('id="search-evidence-section"', archive)
        self.assertIn('id="search-article-section"', archive)
        self.assertIn('/assets/js/archive-search.js', footer)


if __name__ == '__main__':
    unittest.main()
