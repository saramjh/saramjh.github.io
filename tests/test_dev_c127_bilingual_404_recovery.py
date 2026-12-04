"""Ensure the existing first-party 404 gives native bilingual recovery options."""
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET
import os
import unittest

ROOT = Path(__file__).resolve().parents[1]


class MainContent(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_main = False
        self.links = []
        self.languages = []
        self.main_text = []
        self.ids = []
        self.headings = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'main':
            self.in_main = True
        if self.in_main:
            if tag == 'a':
                self.links.append(a)
            if tag == 'span' and a.get('lang'):
                self.languages.append(a['lang'])
            if tag == 'h1':
                self.headings.append(tag)

    def handle_data(self, data):
        if self.in_main:
            self.main_text.append(data.strip())

    def handle_endtag(self, tag):
        if tag == 'main':
            self.in_main = False


class Bilingual404Recovery(unittest.TestCase):
    def test_existing_custom_error_response_has_short_bilingual_help(self):
        content = (ROOT / '_layouts/404.html').read_text('utf8')
        front = (ROOT / '404.md').read_text('utf8')
        self.assertIn('permalink: "/404.html"', front)
        self.assertIn('robots: "noindex, follow"', front)
        self.assertIn('sitemap: false', front)
        self.assertIn('title: Page not found', front)
        self.assertEqual(content.count('href="#main-content"'), 1)
        self.assertEqual(content.count('id="main-content"'), 1)
        parsed = MainContent()
        parsed.feed(content)
        self.assertEqual(len(parsed.headings), 1)
        self.assertIn('en', parsed.languages)
        self.assertIn('ko', parsed.languages)
        self.assertIn('Page not found.', parsed.main_text)
        self.assertIn('페이지를 찾을 수 없습니다.', parsed.main_text)
        destinations = [x.get('href') for x in parsed.links]
        self.assertEqual(destinations,
                         ['{{ site.url }}', "{{ '/archive/' | relative_url }}"])
        self.assertNotIn('Seems you lost from my journey.', content)

    def test_real_build_is_one_original_unindexed_404_and_not_seo_rewrite(self):
        old = os.environ.get('DEV_C127_OLD_BUILD')
        new = os.environ.get('DEV_C127_NEW_BUILD')
        if not old or not new:
            self.skipTest('Production binary comparison requires old/new build paths')
        before, after = Path(old), Path(new)
        before_pages = sorted(before.rglob('*.html'))
        after_pages = sorted(after.rglob('*.html'))
        self.assertEqual(len(before_pages), 240)
        self.assertEqual(len(after_pages), len(before_pages))
        changed = {
            str(f.relative_to(before))
            for f in before_pages
            if f.read_bytes() != (after / f.relative_to(before)).read_bytes()
        }
        self.assertEqual(changed, {'404.html'})
        for path in ('robots.txt', 'assets/search.json'):
            self.assertEqual((before / path).read_bytes(), (after / path).read_bytes())

        def sitemap_entries(path):
            tree = ET.fromstring(path.read_bytes())
            ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
            entries = {}
            for item in tree.findall(f'{ns}url'):
                loc = item.find(f'{ns}loc').text
                lastmod = item.find(f'{ns}lastmod')
                self.assertNotIn(loc, entries)
                entries[loc] = lastmod.text if lastmod is not None else None
            return entries

        old_urls = sitemap_entries(before / 'sitemap.xml')
        new_urls = sitemap_entries(after / 'sitemap.xml')
        self.assertEqual(old_urls.keys(), new_urls.keys())
        self.assertNotIn('https://saramjh.github.io/404.html', new_urls)
        for url, lastmod in old_urls.items():
            if url.endswith('/assets/docs/resume_JihunOh.pdf'):
                # Jekyll-sitemap takes this binary asset's checkout mtime,
                # which differs across independent Git worktrees.
                self.assertIsNotNone(new_urls[url])
                continue
            self.assertEqual(lastmod, new_urls[url], url)
        html = (after / '404.html').read_text('utf8')
        self.assertIn('content="noindex, follow"', html)
        self.assertNotIn('c127-missing-route-validation', html)
        parsed = MainContent()
        parsed.feed(html)
        self.assertIn('main-content', parsed.ids)
        self.assertIn('ko', parsed.languages)
        self.assertIn('en', parsed.languages)
        self.assertEqual([a.get('href') for a in parsed.links],
                         ['https://saramjh.github.io', '/archive/'])


if __name__ == '__main__':
    unittest.main()
