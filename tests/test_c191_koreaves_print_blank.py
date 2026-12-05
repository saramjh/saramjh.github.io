"""Protect the paper-first use case of the original bilingual evidence worksheet."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / 'assets/css/koreaves-gis-evidence-worksheet.css')
JS = (ROOT / 'assets/js/koreaves-gis-evidence-worksheet.js')

class C191BlankPaperPrint(unittest.TestCase):
    def test_two_distinct_visitor_print_choices_and_ten_writing_spaces(self):
        for lang, action in (('en', 'Print blank worksheet'), ('ko', '빈 활동지 인쇄')):
            text = (ROOT / f'koreaves-gis-evidence-worksheet-{lang}/index.html').read_text('utf8')
            self.assertIn(f'<button type="button" data-action="print-blank">{action}</button>', text)
            self.assertIn('data-action="print"', text)
            self.assertIn('data-action="clear"', text)
            self.assertEqual(text.count('class="worksheet-blank-lines"'), 10)
            self.assertEqual(text.count('data-preview-for='),10)
            self.assertIn('ads: false', text)
            self.assertIn('https://koreaves.com/gis/',text)
            self.assertIn('https://koreaves.com/guide/',text)
            self.assertNotIn('type="submit"',text)

    def test_paper_space_has_distinct_short_and_long_answer_height(self):
        css=CSS.read_text('utf8')
        self.assertIn('form[data-worksheet-ready="true"][data-print-mode="blank"]',css)
        self.assertIn('.worksheet-blank-lines',css)
        self.assertIn('textarea + .worksheet-print-value + .worksheet-blank-lines',css)
        self.assertIn('min-height:12mm',css)
        self.assertIn('min-height:29mm',css)
        self.assertIn('print-color-adjust:exact',css)
        self.assertIn('form:not([data-worksheet-ready="true"])',css)

    def test_privacy_and_cancellation_restore_edited_responses(self):
        source=JS.read_text('utf8')
        self.assertIn("[data-action=\"print-blank\"]",source)
        self.assertIn("form.setAttribute('data-print-mode', 'blank')",source)
        self.assertIn('afterprint',source)
        self.assertIn("form.removeAttribute('data-print-mode')",source)
        for bad in ['fetch(', 'localStorage', 'sessionStorage', '.innerHTML', 'sendBeacon', 'document.cookie']:
            self.assertNotIn(bad,source)

if __name__ == '__main__':unittest.main()
