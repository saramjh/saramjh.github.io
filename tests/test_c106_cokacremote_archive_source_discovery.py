"""Original bilingual archive tags must cover the verified upstream GitHub query."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAIRS = {
    'ko': ROOT / '_posts/ai-coding-context-continuity-cokacremote/2026-10-05-ai-coding-context-continuity-cokacremote.md',
    'en': ROOT / '_posts/en-ai-coding-context-continuity-cokacremote/2026-10-05-en-ai-coding-context-continuity-cokacremote.md',
}

class CokacremoteGitHubDiscovery(unittest.TestCase):
    def test_original_source_is_discoverable_without_rewriting_content(self):
        for lang, path in PAIRS.items():
            with self.subTest(lang=lang):
                body = path.read_text(encoding='utf-8')
                frontmatter = body.split('---', 2)[1]
                fields = re.search(r'(?m)^tags: (\[.+\])$', frontmatter)
                self.assertIsNotNone(fields)
                search_text = ' '.join((
                    re.search(r'(?m)^title: (.+)$', frontmatter).group(1),
                    re.search(r'(?m)^description: (.+)$', frontmatter).group(1),
                    fields.group(1),
                )).lower()
                self.assertTrue(all(word in search_text for word in ('cokacremote','github')))
                self.assertEqual(frontmatter.count('"GitHub"'), 1)
                self.assertIn('https://github.com/kstost/cokacremote', body)
                self.assertIn('https://github.com/saramjh/cokacremote-desktop', body)
                modified = re.findall(r'(?m)^modified: (\d{4}-\d{2}-\d{2})$', frontmatter)
                self.assertEqual(len(modified), 1)
                self.assertGreaterEqual(modified[0], '2026-12-04')
                self.assertEqual(re.findall(r'(?m)^last_modified_at: (\d{4}-\d{2}-\d{2})$', frontmatter), modified)
                self.assertNotIn('\ufffd', body)

    def test_existing_archive_uses_single_article_tags_source(self):
        js = (ROOT / 'assets/js/archive-search.js').read_text(encoding='utf-8')
        index = (ROOT / 'assets/search.json').read_text(encoding='utf-8')
        self.assertIn('post.tags | join:', index)
        self.assertIn('item.title, item.description, item.tags', js)
        self.assertIn('words.every(', js)
        self.assertIn('EVIDENCE_PREFIX', js)

if __name__ == '__main__':unittest.main()
