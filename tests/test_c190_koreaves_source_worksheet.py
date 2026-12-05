"""Source-bound and accessible standalone KoreAves map-evidence worksheet."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
EN = ROOT / 'koreaves-gis-evidence-worksheet-en/index.html'
KO = ROOT / 'koreaves-gis-evidence-worksheet-ko/index.html'
JS = ROOT / 'assets/js/koreaves-gis-evidence-worksheet.js'
CSS = ROOT / 'assets/css/koreaves-gis-evidence-worksheet.css'
POSTS = {
    'en': ROOT / '_posts/folio-koreaves-resources-en/2026-11-02-folio-koreaves-resources-en.md',
    'ko': ROOT / '_posts/folio-koreaves-resources-ko/2026-11-02-folio-koreaves-resources-ko.md',
}

class C190KoreAvesWorksheet(unittest.TestCase):
    def test_both_original_source_centric_usable_worksheet_pages(self):
        for lang, path in (('en', EN), ('ko', KO)):
            body = path.read_text('utf8')
            self.assertIn('lang: '+lang, body)
            self.assertIn('layout: portfolio', body)
            self.assertIn('portfolio_ui: true', body)
            self.assertIn('ads: false', body)
            self.assertIn('alternate_lang: '+('ko' if lang == 'en' else 'en'), body)
            self.assertIn('permalink: /koreaves-gis-evidence-worksheet-'+lang+'/', body)
            self.assertIn('https://koreaves.com/gis/', body)
            self.assertIn('https://koreaves.com/guide/', body)
            self.assertIn('https://koreaves.com/methodology/', body)
            self.assertIn('https://koreaves.com/dataset/', body)
            self.assertIn('https://www.egu.eu/education/resources/595/koreaves-explore-south-korean-bird-evidence-using-regional-gis/', body)
            self.assertIn('assets/css/koreaves-gis-evidence-worksheet.css', body)
            self.assertIn('assets/js/koreaves-gis-evidence-worksheet.js', body)
            self.assertIn('data-evidence-worksheet', body)
            self.assertIn('type="button" data-action="print"', body)
            self.assertIn('type="button" data-action="clear"', body)
            self.assertNotIn('type="submit"', body)
            self.assertIn('data-empty-label', body)
            self.assertIn('id="species-name"', body)
            self.assertIn('id="region-a"', body)
            self.assertIn('id="region-b"', body)
            self.assertIn('id="record-source"', body)
            self.assertIn('id="inference"', body)
            self.assertIn('id="uncertainty"', body)
            fields = re.findall(r'(?:<input|<textarea)[^>]*\bid="([^"]+)"',body)
            self.assertEqual(len(fields),len(set(fields)),(lang,'duplicate accessible input ID'))
            for id in fields:
                self.assertIn('for="'+id+'"',body,(lang,id,'missing form label'))
                self.assertIn('data-preview-for="'+id+'"',body,(lang,id,'missing print mirror'))

    def test_reuses_first_party_reader_context_without_duplicate_record_or_source_claims(self):
        for lang, p in POSTS.items():
            body = p.read_text('utf8')
            self.assertIn('](/koreaves-gis-evidence-worksheet-'+lang+'/)', body)
            self.assertEqual(body.count('/koreaves-gis-evidence-worksheet-'+lang+'/'), 1)
        self.assertEqual((ROOT/'_data/recognitions.yml').read_text('utf8').count('egu-koreaves-regional-gis-educational-resource'),1)

    def test_safe_print_worksheet_no_storage_or_remote_transmission(self):
        js = JS.read_text('utf8')
        for forbidden in ('fetch(', 'XMLHttpRequest', 'localStorage', 'sessionStorage', 'navigator.sendBeacon', '.innerHTML', 'location.href', 'document.cookie'):
            self.assertNotIn(forbidden,js)
        self.assertIn('textContent', js)
        self.assertIn('window.print()',js)
        self.assertIn("form.setAttribute('data-worksheet-ready', 'true')",js)
        self.assertIn('form.reset()',js)
        css = CSS.read_text('utf8')
        self.assertIn('@media print',css)
        self.assertIn('form:not([data-worksheet-ready="true"])',css)
        self.assertIn('@media (max-width:',css)
        self.assertIn('.worksheet-print-value',css)
        self.assertIn('overflow-wrap',css)
        self.assertRegex(css,r'white-space:\s*pre-wrap')

if __name__ == '__main__': unittest.main()
