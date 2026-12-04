"""First-party date-adjacent post links use existing routes and one language."""
import os
import re
import unittest
from collections import Counter
from datetime import datetime
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAV_RE = re.compile(r'<nav class="post-nav" aria-label="([^"]+)">(.*?)</nav>', re.S)
LINK_RE = re.compile(r'<a class="post-nav-item (post-nav-prev|post-nav-next)" href="([^"]+)" lang="([^"]+)">\s*<div class="nav-arrow">(.*?)</div>\s*<span class="post-title">(.*?)</span>\s*</a>', re.S)
LANG_RE = re.compile(r'<html lang="([^"]+)"')
DATE_RE = re.compile(r'<meta property="article:published_time" content="([^"]+)"')
MAIN_RE = re.compile(r'<main\b[^>]*>.*?</main>', re.S)

class C115PostNavigation(unittest.TestCase):
    def test_source_reuses_first_party_navigation_and_filters_redirects(self):
        include = (ROOT / '_includes/chronological_post_navigation.html').read_text('utf8')
        default = (ROOT / '_layouts/default.html').read_text('utf8')
        post = (ROOT / '_layouts/post.html').read_text('utf8')
        nav = (ROOT / '_includes/navigation.html').read_text('utf8')
        self.assertIn('nav_candidate.redirect_to == nil', include)
        self.assertIn('nav_candidate.sitemap != false', include)
        self.assertIn('nav_candidate_locale == nav_locale', include)
        self.assertIn('nav_candidate.url == page.url', include)
        self.assertIn('include navigation.html previous=nav_older_post next=nav_newer_post locale=nav_locale', include)
        self.assertIn('page.date and page.id and page.redirect_to == nil', default)
        self.assertEqual(default.count('include chronological_post_navigation.html'), 1)
        self.assertEqual(post.count('include chronological_post_navigation.html'), 1)
        self.assertIn('include.previous.url | relative_url', nav)
        self.assertIn('include.next.url | relative_url', nav)
        self.assertIn('이전 글', nav)
        self.assertIn('다음 글', nav)
        self.assertIn('Previous', nav)
        self.assertIn('Next', nav)

    def test_rendered_216_standard_posts_keep_original_main_and_same_language_links(self):
        current = os.getenv('DEV_C115_SITE_DIR')
        original = os.getenv('DEV_C115_BASELINE_SITE_DIR')
        if not current or not original:
            self.skipTest('Set original and modified first-party site-build directories')
        source = Path(original)
        release = Path(current)
        records = []
        for old in source.glob('*/index.html'):
            html_old = old.read_text('utf8')
            if 'BlogPosting' not in html_old:
                continue
            target = release / old.parent.name / 'index.html'
            self.assertTrue(target.is_file(), str(target))
            html_new = target.read_text('utf8')
            language = LANG_RE.search(html_new).group(1)
            old_main = MAIN_RE.search(html_old)
            new_main = MAIN_RE.search(html_new)
            self.assertIsNotNone(old_main, old.parent.name)
            self.assertIsNotNone(new_main, old.parent.name)
            self.assertEqual(old_main.group(0), new_main.group(0), old.parent.name)
            self.assertNotIn('class="post-nav"', html_old, old.parent.name)
            nav_match = NAV_RE.search(html_new)
            records.append((old.parent.name, language, html_new, nav_match))
        self.assertEqual(len(records), 220)
        all_languages = Counter(lang for _, lang, _, _ in records)
        self.assertEqual(dict(all_languages), {'ko': 115, 'en': 105})
        active = [x for x in records if x[3] is not None]
        self.assertEqual(len(active), 216)
        total_links = 0
        for slug, lang, html_new, nav_match in active:
            nav_label = unescape(nav_match.group(1))
            self.assertEqual(nav_label, '이전 글과 다음 글' if lang == 'ko' else 'Previous and next articles')
            links = LINK_RE.findall(nav_match.group(2))
            self.assertGreaterEqual(len(links), 1, slug)
            self.assertLessEqual(len(links), 2, slug)
            self.assertEqual(len(links), len(set(link[0] for link in links)), slug)
            total_links += len(links)
            date_match = DATE_RE.search(html_new)
            self.assertIsNotNone(date_match, slug)
            current_date = datetime.fromisoformat(date_match.group(1))
            for direction, url, link_lang, label, title in links:
                self.assertEqual(link_lang, lang, (slug, url))
                self.assertNotEqual(url, '/' + slug + '/', slug)
                self.assertEqual(unescape(label).strip(),
                                 ('이전 글' if direction == 'post-nav-prev' else '다음 글') if lang == 'ko'
                                 else ('Previous' if direction == 'post-nav-prev' else 'Next'))
                self.assertTrue(unescape(title).strip(), slug)
                self.assertNotIn('rich-tester', url, slug)
                self.assertTrue(url.startswith('/') and url.endswith('/'), (slug, url))
                destination = release / url.lstrip('/') / 'index.html'
                self.assertTrue(destination.is_file(), (slug, url))
                dest_html = destination.read_text('utf8')
                self.assertEqual(LANG_RE.search(dest_html).group(1), lang, (slug, url))
                self.assertNotIn('http-equiv="refresh"', dest_html, (slug, url))
                dest_date_match = DATE_RE.search(dest_html)
                self.assertIsNotNone(dest_date_match, url)
                dest_date = datetime.fromisoformat(dest_date_match.group(1))
                if direction == 'post-nav-prev':
                    self.assertLessEqual(dest_date, current_date, (slug, url))
                else:
                    self.assertGreaterEqual(dest_date, current_date, (slug, url))
        self.assertGreater(total_links, 420)
        # Four separate milestone portfolio layouts deliberately retain their
        # original own reading/recognition flow, with their exact main intact.
        special = [x for x in records if x[3] is None]
        self.assertEqual(len(special), 4)
        self.assertTrue(all(x[0].startswith('koreaves-') for x in special))
        print('C115_ORIGINAL_POST_NAV',len(active),total_links,dict(all_languages),flush=True)

if __name__ == '__main__':
    unittest.main()
