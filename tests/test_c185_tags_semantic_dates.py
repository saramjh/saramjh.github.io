"""The first-party tags topic directory exposes authored dates as machine-readable dates."""
import re
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / 'tags.html'
RENDERED = ROOT / '_site/tags/index.html'
ROW = re.compile(r'<article class="post-item">(.*?)</article>', re.S)
SEMANTIC = re.compile(r'<time class="post-item-date" datetime="(\d{4}-\d{2}-\d{2})">([^<]+)</time>')


class C185TagsSemanticDates(unittest.TestCase):
    def test_original_template_retains_visible_copy_and_links_with_semantic_date(self):
        source = TEMPLATE.read_text(encoding='utf8')
        self.assertIn('<time class="post-item-date"', source)
        self.assertIn('datetime="{{ post.date | date: \'%Y-%m-%d\' }}"', source)
        self.assertIn('{{ post.date | date: "%b %d, %Y" }}</time>', source)
        self.assertNotIn('<span class="post-item-date">', source)
        self.assertIn('<a href="{{ post.url }}"', source)

    def test_rendered_original_groups_have_one_authored_date_per_article(self):
        if not RENDERED.is_file():
            self.skipTest('Generate Jekyll production site before rendered page check')
        html = RENDERED.read_text(encoding='utf8')
        rows = ROW.findall(html)
        self.assertGreater(len(rows), 400, 'English topic directory should remain complete for English posts')
        for i, row in enumerate(rows):
            occurrences = SEMANTIC.findall(row)
            self.assertEqual(len(occurrences), 1, (i, row[:260]))
            iso_day, displayed = occurrences[0]
            parsed = datetime.strptime(displayed, '%b %d, %Y')
            self.assertEqual(parsed.strftime('%Y-%m-%d'), iso_day)
            self.assertIn('<a href="/', row, 'Original source article link remains')
        self.assertIn('id="tag-topic-filter"', html)
        self.assertIn('id="tag-topic-post-groups"', html)
        print('PASS_C185_SEMANTIC_TAGS_ARTICLE_DATES', len(rows))
