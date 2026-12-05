"""The original Korean portfolio controls must read naturally in Korean."""
from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / '_site'
KO = ('koreaves-published-contributions-ko', 'koreaves-external-resources-ko')
EN = ('koreaves-published-contributions-en', 'koreaves-external-resources-en')


class Labels(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = ''
        self.attrs = {}
        self.nodes = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'html':
            self.lang = d.get('lang') or ''
        classes = (d.get('class') or '').split()
        for cls in ('folio-nav-brand','folio-skip-link','milestone-aside',
                    'folio-related-reading','blog-inline-ad'):
            if cls in classes:
                self.attrs.setdefault(cls, []).append(d)
        if any(x in classes for x in ('folio-backline','folio-aside-label','milestone-meta')):
            self.current = {'classes': classes, 'text': ''}

    def handle_data(self, data):
        if self.current is not None:
            self.current['text'] += data

    def handle_endtag(self, tag):
        if self.current and tag in ('div', 'p'):
            self.nodes.append(self.current)
            self.current = None


def page(slug):
    parser = Labels()
    parser.feed((ROOT / slug / 'index.html').read_text(encoding='utf8'))
    return parser


@unittest.skipUnless(ROOT.is_dir(), "Rendered Jekyll site is tested after the Build job step")
class KoreanPortfolioShellRenderedTest(unittest.TestCase):
    def test_original_korean_portfolio_navigation_accessible_names(self):
        for slug in KO:
            with self.subTest(slug=slug):
                p = page(slug)
                self.assertEqual(p.lang, 'ko')
                self.assertEqual(p.attrs['folio-nav-brand'][0]['aria-label'],
                                 'DevTestudinidae 포트폴리오 홈')
                self.assertEqual(p.attrs['folio-skip-link'][0].get('href'), '#main-content')
                html = (ROOT / slug / 'index.html').read_text(encoding='utf8')
                self.assertIn('본문으로 건너뛰기</a>', html)
                self.assertNotIn('Skip to main content</a>', html)

    def test_korean_milestone_context_and_related_sections_are_labeled(self):
        for slug in KO:
            with self.subTest(slug=slug):
                p = page(slug)
                self.assertEqual(p.attrs['milestone-aside'][0]['aria-label'], '글 탐색 및 맥락')
                self.assertEqual(p.attrs['folio-related-reading'][0]['aria-label'], '관련 글')
                html = (ROOT / slug / 'index.html').read_text(encoding='utf8')
                self.assertIn('원출처', html)
                self.assertIn('작업 목록', html)
                self.assertIn('href="/portfolio/recognition/ko/"', html)
                self.assertNotIn('Article context</p>', html)

    def test_original_korean_article_ad_accessible_name_is_localized(self):
        p = page('shrimp-tomato-pasta-one-serving')
        self.assertEqual(p.lang, 'ko')
        self.assertGreater(len(p.attrs.get('blog-inline-ad', [])), 0)
        self.assertTrue(all(ad.get('aria-label') == '광고'
                            for ad in p.attrs['blog-inline-ad']))

    def test_english_original_navigation_semantics_remain_unchanged(self):
        for slug in EN:
            with self.subTest(slug=slug):
                p = page(slug)
                self.assertEqual(p.lang, 'en')
                self.assertEqual(p.attrs['folio-nav-brand'][0]['aria-label'],
                                 'DevTestudinidae portfolio home')
                self.assertEqual(p.attrs['milestone-aside'][0]['aria-label'],
                                 'Article navigation and context')
                self.assertEqual(p.attrs['folio-related-reading'][0]['aria-label'],
                                 'Related articles')
                self.assertIn('href="/portfolio/recognition/"',
                              (ROOT / slug / 'index.html').read_text(encoding='utf8'))
                self.assertIn('Skip to main content</a>',
                              (ROOT / slug / 'index.html').read_text(encoding='utf8'))


if __name__ == '__main__':
    unittest.main()
