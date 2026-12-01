from pathlib import Path
import re
import struct
import unittest

ROOT = Path(__file__).resolve().parents[1]
SLUG = "scratch-lottery-closed-games-tracker"
IMAGE = ROOT / f"_posts/{SLUG}-en/tracker-20261130-og.png"


class ScratchLotteryClosedGamesArticleTests(unittest.TestCase):
    def test_primary_original_capture_is_1200_by_630(self):
        data = IMAGE.read_bytes()
        self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertEqual(struct.unpack(">II", data[16:24]), (1200, 630))

    def test_localized_metadata_sources_and_limits(self):
        for language, alternate in (("en", "ko"), ("ko", "en")):
            with self.subTest(language=language):
                source = ROOT / f"_posts/{SLUG}-{language}/2026-11-30-{SLUG}-{language}.md"
                text = source.read_text(encoding="utf8")
                frontmatter, body = text.split("\n---\n", 1)
                self.assertTrue(frontmatter.startswith("---\n"))
                self.assertIn(f"permalink: /{SLUG}-{language}/", frontmatter)
                self.assertIn(f"alternate_url: /{SLUG}-{alternate}/", frontmatter)
                self.assertIn(f"lang: {language}", frontmatter)
                self.assertIn("date: 2026-11-30", frontmatter)
                self.assertIn("published: true", frontmatter)
                self.assertIn(f"image: /{SLUG}-en/tracker-20261130-og.png", frontmatter)
                self.assertIn("image_width: 1200", frontmatter)
                self.assertIn("image_height: 630", frontmatter)
                self.assertIn(f"/{SLUG}-{alternate}/", body)
                self.assertIn("https://github.com/saramjh/scratchLottery/pull/1", body)
                self.assertIn("https://github.com/saramjh/scratchLottery/actions/runs/46272444133", body)
                self.assertIn("https://github.com/saramjh/scratchLottery/actions/runs/46351842898", body)
                self.assertIn("https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/all.html", body)
                self.assertIn("https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/expired.html", body)
                self.assertIn("November 18" if language == "en" else "11월 18일", body)
                self.assertIn("November 28" if language == "en" else "11월 28일", body)
                self.assertIn("45", body)
                self.assertIn("46", body)
                self.assertIn("12", body)
                self.assertIn("320", body)
                self.assertIn("1440", body)
                self.assertNotIn("\ufffd", text)
                self.assertNotIn("DflgPsYkiW4", text)
                self.assertGreaterEqual(len(re.findall(r"^## ", body, re.MULTILINE)), 3)
                for run_id in ("46438721548", "46667717725"):
                    self.assertIn(f"https://github.com/saramjh/scratchLottery/actions/runs/{run_id}", body)
                self.assertIn("48", body)
                self.assertIn("December 1, 2026" if language == "en" else "2026년 12월 1일", body)
                self.assertIn("future runs" if language == "en" else "앞으로의 실행 결과", body)
                self.assertNotIn("not yet run" if language == "en" else "아직 발생하지", body)


if __name__ == "__main__":
    unittest.main()
