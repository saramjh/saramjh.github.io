"""First-party recognition: preserve GREENUS source and give readers a working GIS route."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'https://greenus.upb.ro/share.php?t=t_35802c3c02e2be7201'
GIS = 'https://koreaves.com/gis/'
ENTRY = 'greenus-koreaves-community-tool'


class GreenusLiveGISFallback(unittest.TestCase):
    def test_original_listing_entry_preserves_source_and_cites_working_tool(self):
        data = (ROOT / '_data/recognitions.yml').read_text(encoding='utf-8')
        entry = re.search(r'(?m)^- id: ' + ENTRY + r'\n(.*?)(?=^- id: |\Z)', data, re.S | re.M)
        self.assertIsNotNone(entry)
        source = entry.group(1)
        self.assertIn('url: "' + SOURCE + '"', source)
        self.assertIn('working_tool_url: "' + GIS + '"', source)
        self.assertIn('working_tool_label_en: "Open GIS"', source)
        self.assertIn('working_tool_label_ko: "GIS 열기"', source)

    def test_firstparty_include_escapes_and_labels_the_optional_outbound_link(self):
        include = (ROOT / '_includes/portfolio-evidence.html').read_text(encoding='utf-8')
        self.assertIn('record.working_tool_url', include)
        self.assertIn('record.working_tool_label_en', include)
        self.assertIn('record.working_tool_label_ko', include)
        self.assertRegex(include, r'href="\{\{ record\.working_tool_url \| escape \}\}"')
        self.assertIn('rel="noopener noreferrer"', include)

    def test_rendered_english_and_korean_cards_retain_exact_source_and_working_link(self):
        for lang, directory, label in [
            ('en', '_site/portfolio/recognition/index.html', 'Open GIS'),
            ('ko', '_site/portfolio/recognition/ko/index.html', 'GIS 열기')
        ]:
            with self.subTest(lang=lang):
                built = ROOT / directory
                if not built.is_file():
                    self.skipTest('Jekyll build runs after the first unit-test stage; rendered QA is run after build')
                html = built.read_text(encoding='utf-8')
                card = re.search(r'<li\b[^>]*id="evidence-' + ENTRY + r'"[^>]*>(.*?)</li>', html, re.S)
                self.assertIsNotNone(card)
                body = card.group(1)
                self.assertIn('href="' + SOURCE.replace('&', '&amp;') + '"', body)
                self.assertIn('href="' + GIS + '"', body)
                self.assertIn('>' + label + '</a>', body)
                self.assertEqual(body.count('href="' + GIS + '"'), 1)
                # The original publisher record remains the headline citation.
                self.assertRegex(body, r'<h3>\s*<a href="' + re.escape(SOURCE.replace('&', '&amp;')))
                self.assertIn('Developer notes:' if lang == 'en' else '개발 기록:', body)


if __name__ == '__main__':
    unittest.main()
