"""Keep the original legacy post headings navigable by level.

These 24 posts had rendered H1→H3 or H2→H4 jumps on December 5, 2026.
Check the committed Markdown levels; Jekyll output is checked separately.
"""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "_posts"
AFFECTED = (
    "asin-code-link-generator",
    "dieter-rams-style-calculator",
    "english-cefr-b-level-test",
    "memo-via-url",
    "online-image-resizer",
    "scratch-lottery-simulation",
    "screenshot-painter",
    "calendar-sharing-via-URL",
    "kr-macbook-external-monitor-flickering-solution",
    "macbook-external-monitor-flickering-solution",
    "dataset-for-fine-tuning-editor",
    "outlier-dimension-rating-counter",
    "pomodoro-timer-en",
    "pomodoro-timer-kr",
    "squircle-simulator",
    "pay-calculator-for-part-time-job",
    "kakaotalk-shorts-autoplay-adblock-guide",
    "youtube-error-code-15",
    "en-logi-option-infinite-loading-solution",
    "en-logi-option-infinite-loading",
    "kr-logi-option-infinite-loading-solution",
    "kr-logi-option-infinite-loading",
    "billionaire-lookalike-test",
    "rich-face-test",
)
HEADING = re.compile(r"^(#{1,6})[ \t]+(.+)$", re.MULTILINE)


class LegacyPostHeadingOutlineTests(unittest.TestCase):
    def test_all_original_affected_posts_have_no_skipped_heading_level(self):
        self.assertEqual(len(AFFECTED), 24)
        self.assertEqual(len(set(AFFECTED)), 24)
        for slug in AFFECTED:
            with self.subTest(slug=slug):
                paths = list((POSTS / slug).glob("*.md"))
                self.assertEqual(len(paths), 1)
                markdown = paths[0].read_text(encoding="utf-8")
                headings = [(len(m.group(1)), m.group(2)) for m in HEADING.finditer(markdown)]
                self.assertTrue(headings)
                previous = 1
                for level, title in headings:
                    self.assertLessEqual(
                        level,
                        previous + 1,
                        f"{slug}: {previous} → {level} at {title}",
                    )
                    previous = level

    def test_end_of_post_links_is_a_top_level_article_section(self):
        for slug in AFFECTED:
            with self.subTest(slug=slug):
                paths = list((POSTS / slug).glob("*.md"))
                headings = [(len(m.group(1)), m.group(2)) for m in HEADING.finditer(
                    paths[0].read_text(encoding="utf-8")
                )]
                links = [level for level, title in headings if title.strip() == "Links"]
                if links:
                    self.assertEqual(links, [2])


if __name__ == "__main__":
    unittest.main()
