"""Verify existing first-party native primary navigation landmarks without nesting."""
import os
import re
import unittest
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class NavigationStructure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.lang = ''
        self.primary = []
        self.outer = []
        self.nav_landmarks = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'html':
            self.lang = attrs.get('lang', '')
        semantic_nav = tag == 'nav' or attrs.get('role') == 'navigation'
        if attrs.get('class') == 'navbar':
            self.outer.append(attrs)
        if tag == 'nav' and attrs.get('class') == 'menu':
            self.primary.append((attrs, any(n for _, n in self.stack)))
        if semantic_nav:
            self.nav_landmarks.append(attrs)
        self.stack.append((tag, semantic_nav))

    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i][0] == tag:
                self.stack = self.stack[:i]
                break


class C116PrimaryNavigation(unittest.TestCase):
    def test_source_uses_one_named_native_nav(self):
        html = (ROOT / '_includes/navbar.html').read_text('utf8')
        self.assertIn('<div class="navbar">', html)
        self.assertNotIn('<div class="navbar" role="navigation">', html)
        self.assertIn('{% assign menu_lang = page.lang | default: site.lang | default: \'en\' %}', html)
        self.assertEqual(html.count("{% assign menu_lang = page.lang"), 1)
        self.assertIn('<nav class="menu" aria-label="', html)
        self.assertIn('주 탐색', html)
        self.assertIn('Primary navigation', html)
        self.assertIn('id="menu-trigger"', html)
        self.assertIn('aria-controls="primary-navigation"', html)

    def test_all_built_pages_keep_menu_markup_and_remove_nested_landmarks(self):
        after_dir = os.getenv('DEV_C116_SITE_DIR')
        before_dir = os.getenv('DEV_C116_BASELINE_SITE_DIR')
        if not after_dir or not before_dir:
            self.skipTest('Set DEV_C116_SITE_DIR and DEV_C116_BASELINE_SITE_DIR')
        after_dir, before_dir = Path(after_dir), Path(before_dir)
        counts = Counter()
        for prev in before_dir.rglob('*.html'):
            target = after_dir / prev.relative_to(before_dir)
            self.assertTrue(target.is_file(), str(target))
            a, b = prev.read_text('utf8'), target.read_text('utf8')
            old, new = NavigationStructure(), NavigationStructure()
            old.feed(a)
            new.feed(b)
            counts['html'] += 1
            self.assertEqual(len(old.primary), len(new.primary), str(prev))
            if not old.primary:
                self.assertNotIn('class="menu"', b, str(prev))
                continue
            counts['menus'] += 1
            self.assertEqual(len(old.primary), 1)
            self.assertEqual(len(new.primary), 1)
            self.assertEqual(len(old.outer), 1)
            self.assertEqual(len(new.outer), 1)
            self.assertEqual(old.outer[0].get('role'), 'navigation')
            self.assertNotIn('role', new.outer[0])
            self.assertTrue(old.primary[0][1], str(prev))
            self.assertFalse(new.primary[0][1], str(prev))
            self.assertFalse(old.primary[0][0].get('aria-label'))
            locale = (new.lang or 'en').split('-')[0]
            self.assertEqual(new.primary[0][0]['aria-label'],
                             '주 탐색' if locale == 'ko' else 'Primary navigation')
            # The existing menu anchors, toggle, icons and labels must retain
            # exactly the same rendered HTML subtree.
            menu_old = re.search(r'<nav class="menu">(.*?)</nav>', a, re.S)
            menu_new = re.search(r'<nav class="menu" aria-label="[^"]+">(.*?)</nav>', b, re.S)
            self.assertIsNotNone(menu_old, str(prev))
            self.assertIsNotNone(menu_new, str(prev))
            self.assertEqual(menu_old.group(1), menu_new.group(1), str(prev))
            self.assertEqual(len(new.nav_landmarks), len(old.nav_landmarks)-1, str(prev))
            self.assertEqual(old.lang, new.lang, str(prev))
            counts['ko' if locale == 'ko' else 'en'] += 1
        self.assertEqual(counts['html'], 240)
        self.assertEqual(counts['menus'], 235)
        print('C116_ORIGINAL_NAVIGATION',dict(counts),flush=True)


if __name__ == '__main__':
    unittest.main()
