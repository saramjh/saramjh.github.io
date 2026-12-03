"""Keep undated project portfolio SEO separate from real dated blog posts."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HEADER = (ROOT / '_includes/header.html').read_text('utf8')
SCHEMA = (ROOT / '_includes/seo_schema.html').read_text('utf8')


class ProjectSeoDateScope(unittest.TestCase):
    def test_all_five_project_sources_are_undated_and_have_original_lastmod(self):
        sources = sorted((ROOT / '_projects').glob('*.md'))
        self.assertEqual(len(sources), 5)
        for source in sources:
            with self.subTest(source=source.name):
                fm = source.read_text('utf8').split('---', 2)[1]
                self.assertIn('layout: project', fm)
                self.assertIn('last_modified_at:', fm)
                self.assertNotIn('\ndate:', fm)

    def test_only_real_dated_articles_receive_article_opengraph(self):
        self.assertIn("{% if page.date and page.layout != 'project' %}", HEADER)
        self.assertIn('<meta property="og:type" content="article" />', HEADER)
        self.assertIn('<meta property="og:type" content="website" />', HEADER)
        self.assertIn('<meta property="article:published_time"', HEADER)
        self.assertIn('<meta property="article:modified_time"', HEADER)

    def test_project_webpage_schema_does_not_depend_on_optional_live_url(self):
        self.assertIn("{%- if page.layout == 'project' -%}", SCHEMA)
        self.assertNotIn("{%- if page.layout == 'project' and page.site_url and page.slug -%}", SCHEMA)
        self.assertIn('{% if page.site_url and page.slug %}', SCHEMA)
        self.assertIn('"@type": "WebPage"', SCHEMA)
        self.assertIn('"mainEntity"', SCHEMA)
        self.assertIn('"@type": "WebApplication"', SCHEMA)
        self.assertLess(SCHEMA.index("{%- if page.layout == 'project' -%}"), SCHEMA.index("{%- elsif page.date -%}"))
        self.assertIn('"@type": "BlogPosting"', SCHEMA)


if __name__ == '__main__':
    unittest.main()
