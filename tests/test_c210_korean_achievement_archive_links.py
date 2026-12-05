"""Korean articles should open the existing Korean evidence archive directly."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / '_posts'
EN_ARCHIVE = '/portfolio/recognition/'
KO_ARCHIVE = '/portfolio/recognition/ko/'


def source_posts(lang):
    for path in POSTS.glob('*/*.md'):
        text = path.read_text(encoding='utf8')
        parts = text.split('---', 2)
        if len(parts) < 3:
            continue
        if re.search(r'(?m)^lang:\s*' + re.escape(lang) + r'\s*$', parts[1]):
            yield path, parts[2]


class KoreanAchievementArchiveLinksTest(unittest.TestCase):
    def test_every_korean_post_recognition_link_opens_korean_archive(self):
        bad = []
        visited = 0
        for path, body in source_posts('ko'):
            visited += 1
            if re.search(r'/portfolio/recognition/(?!ko/)', body):
                bad.append(str(path.relative_to(ROOT)))
        self.assertGreaterEqual(visited, 100, 'Never silently skip the real Korean post corpus')
        self.assertEqual(bad, [], 'Korean articles must not direct readers to the English recognition archive')

    def test_korean_recognition_archive_is_a_real_first_party_destination(self):
        html = (ROOT / 'portfolio/recognition/ko/index.html').read_text(encoding='utf8')
        self.assertIn('lang: ko', html)
        self.assertIn('recognition', html)

    def test_english_source_articles_remain_linked_to_english_archive(self):
        recognized = 0
        for path, body in source_posts('en'):
            if EN_ARCHIVE in body:
                recognized += 1
                self.assertNotIn(KO_ARCHIVE, body, str(path))
        self.assertGreaterEqual(recognized, 2)


if __name__ == '__main__':
    unittest.main()
