"""First-party evidence for maintainer-merged regional map contribution PR #2."""
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PR = 'https://github.com/wangzcl/awesome-interactive-earth-viz/pull/2'
README = 'https://github.com/wangzcl/awesome-interactive-earth-viz/blob/main/README.md'
EVIDENCE_ID = 'awesome-interactive-earth-viz-regional-koreaves-merged'
PAGES = {
    'ko': ('_posts/folio-koreaves-resources-ko/2026-11-02-folio-koreaves-resources-ko.md',
           '/koreaves-external-resources-ko/'),
    'en': ('_posts/folio-koreaves-resources-en/2026-11-02-folio-koreaves-resources-en.md',
           '/koreaves-external-resources-en/'),
}

class MergedMapContributionEvidence(unittest.TestCase):
    def test_one_exact_external_merged_pr_recognition(self):
        content = (ROOT / '_data/recognitions.yml').read_text('utf8')
        matches = [x for x in content.split('\n- id: ')[1:]
                   if x.splitlines()[0].strip() == EVIDENCE_ID]
        self.assertEqual(len(matches), 1)
        entry = {'id': EVIDENCE_ID}
        for line in matches[0].splitlines()[1:]:
            if ':' in line and line[:1] == ' ':
                k, v = line.strip().split(':', 1)
                entry[k] = v.strip().strip('\"')
        for key, expected in [('type','listing'),('project','koreaves'),('status','confirmed'),('url',PR)]:
            self.assertEqual(entry.get(key), expected)
        self.assertEqual(str(entry.get('date')), '2026-11-23')
        for language, (_, path) in PAGES.items():
            self.assertEqual(entry.get('case_' + language), path)
        # The original recognition mobile list is text-dense; keep this exact
        # added source concise and put full context on existing bilingual pages.
        self.assertLessEqual(len(entry.get('title', '')), 62)
        self.assertLessEqual(len(entry.get('detail', '')), 110)
        self.assertLessEqual(len(entry.get('detail_ko', '')), 100)

    def test_ko_en_existing_articles_describe_same_original_accepted_contribution(self):
        for language, (path, permalink) in PAGES.items():
            with self.subTest(lang=language):
                text = (ROOT / path).read_text('utf8')
                self.assertIn(PR, text)
                self.assertIn(README, text)
                self.assertEqual(text.count(EVIDENCE_ID), 2)  # exactly once in frontmatter and once in the source-linked body
                self.assertIn('https://koreaves.com/gis/', text)
                self.assertIn('modified: 2026-12-05', text)
                self.assertIn('permalink: ' + permalink, text)

    def test_count_updated_without_separate_duplicated_achievement_posts(self):
        ko = (ROOT / PAGES['ko'][0]).read_text('utf8')
        en = (ROOT / PAGES['en'][0]).read_text('utf8')
        self.assertIn('열두 가지 연결', ko)
        self.assertIn('Twelve public source pages', en)
        self.assertNotIn('Ten public source pages', en)

if __name__ == '__main__':
    unittest.main()
