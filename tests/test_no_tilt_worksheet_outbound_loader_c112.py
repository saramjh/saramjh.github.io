"""Scoped original-blog GA4 event, not a child/workshop usage metric."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FOOTER = (ROOT / '_includes/footer.html').read_text(encoding='utf8')
JS = (ROOT / 'assets/js/no-tilt-worksheet-outbound.js').read_text(encoding='utf8')
SOURCES = {
    'ko': ROOT / '_posts/earth-seasons-no-tilt-experiment-ko/2026-11-15-earth-seasons-no-tilt-experiment-ko.md',
    'en': ROOT / '_posts/earth-seasons-no-tilt-experiment-en/2026-11-15-earth-seasons-no-tilt-experiment-en.md',
}
TARGET='https://spaceatlasedu.org/assets/handouts/earth-seasons-no-tilt.html'

class ScopedWorksheetLinkSelectionTest(unittest.TestCase):
    def test_original_bilingual_artifact_source_unchanged(self):
        for locale, path in SOURCES.items():
            with self.subTest(locale=locale):
                text=path.read_text('utf8')
                self.assertEqual(text.count(TARGET),3)
                self.assertIn(f'lang: {locale}',text)
                self.assertIn('date: 2026-11-15',text)

    def test_loader_only_for_exact_five_resource_surfaces_and_existing_ga_opt_out(self):
        self.assertEqual(FOOTER.count('src="/assets/js/no-tilt-worksheet-outbound.js"'),1)
        self.assertIn("page.url == '/earth-seasons-no-tilt-experiment-ko/'",FOOTER)
        self.assertIn("page.url == '/earth-seasons-no-tilt-experiment-en/'",FOOTER)
        self.assertIn("page.url == '/space-atlas-homeschool4free-earth-seasons-ko/'",FOOTER)
        self.assertIn("page.url == '/space-atlas-homeschool4free-earth-seasons-en/'",FOOTER)
        self.assertIn("page.url == '/portfolio/space-atlas/'",FOOTER)
        self.assertIn('site.google_analytics and page.tracking != false',FOOTER)
        self.assertIn("page.date or page.url == '/portfolio/space-atlas/'",FOOTER)
        self.assertNotIn('page.url contains',FOOTER)

    def test_two_new_real_first_party_resource_pages_have_exact_target(self):
        for locale in ('ko', 'en'):
            slug=f'space-atlas-homeschool4free-earth-seasons-{locale}'
            file=ROOT/'_posts'/slug/f'2026-12-03-{slug}.md'
            with self.subTest(locale=locale):
                text=file.read_text('utf8')
                self.assertEqual(text.count(TARGET),2)
                self.assertIn(f'lang: {locale}',text)
                self.assertIn('date: 2026-12-03',text)
                self.assertNotIn('tracking: false',text)

    def test_existing_project_portfolio_has_exact_first_party_worksheet_link(self):
        project=(ROOT / '_projects/space-atlas.md').read_text('utf8')
        self.assertEqual(project.count(TARGET),1)
        self.assertIn('layout: project',project)
        self.assertIn('slug: space-atlas',project)
        self.assertNotIn('tracking: false',project)

    def test_click_only_private_payload_and_exact_allowlist(self):
        self.assertIn("document.querySelectorAll('main a[href]')",JS)
        self.assertIn("url.origin !== exactOrigin",JS)
        self.assertIn("url.pathname !== exactPath",JS)
        self.assertIn("link.addEventListener('click'",JS)
        self.assertIn('navigator.doNotTrack',JS)
        self.assertIn("htmlLang === 'en-US' ? 'en' : htmlLang", JS)
        self.assertIn("window.gtag('event', 'no_tilt_worksheet_select'",JS)
        for sensitive in ('page_location:', 'link_url:', 'client_id:', 'email:', 'user_id:'):
            self.assertNotIn(sensitive,JS)
        self.assertNotIn('preventDefault(',JS)
        self.assertNotIn('localStorage',JS)
        self.assertNotIn('sendBeacon',JS)

if __name__ == '__main__': unittest.main()
