"""Original Space Atlas portfolio source and native six-PR recognition link QA."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "_projects" / "space-atlas.md"
SOURCE_EN = ROOT / "_posts" / "space-atlas-community-list-merges-en" / "2026-11-16-space-atlas-community-list-merges-en.md"
SOURCE_KO = ROOT / "_posts" / "space-atlas-community-list-merges-ko" / "2026-11-16-space-atlas-community-list-merges-ko.md"
SIX = (
    "https://github.com/StudentSuite/awesome-study-resources/pull/404",
    "https://github.com/hamid-moghadam/awesome-interactive-learning/pull/2",
    "https://github.com/augustunbear/awesome-MINT-Kids-Resources/pull/2",
    "https://github.com/vorburger/kids-edutainment-links/pull/11",
    "https://github.com/wbierbower/awesome-physics/pull/19",
    "https://github.com/muriloime/awesome-homeschooling/pull/9",
)


class SpaceAtlasSixMergedLists(unittest.TestCase):
    def test_original_project_case_is_a_source_bound_summary(self):
        source = PROJECT.read_text(encoding="utf8")
        self.assertIn("last_modified_at: 2026-12-09", source)
        self.assertIn("six pull requests I submitted were merged", source)
        self.assertIn("independently maintained education and science resource lists", source)
        self.assertIn("classroom use and learning outcomes have not been measured", source)
        self.assertIn("https://spaceatlasedu.org/", source)
        self.assertNotIn("endorsed by six schools", source)

    def test_original_en_ko_sources_and_native_records_exist(self):
        en = SOURCE_EN.read_text(encoding="utf8")
        ko = SOURCE_KO.read_text(encoding="utf8")
        source = PROJECT.read_text(encoding="utf8")
        self.assertIn("permalink: /space-atlas-community-list-merges-en/", en)
        self.assertIn("permalink: /space-atlas-community-list-merges-ko/", ko)
        self.assertIn("](/space-atlas-community-list-merges-en/)", source)
        self.assertIn("](/space-atlas-community-list-merges-ko/)", source)
        for url in SIX:
            with self.subTest(native_record=url):
                self.assertIn(url, en)
        for url in (SIX[0], SIX[4]):
            self.assertIn(url, source)

    def test_source_does_not_count_url_correction_twice(self):
        en = SOURCE_EN.read_text(encoding="utf8")
        source = PROJECT.read_text(encoding="utf8")
        self.assertIn("https://github.com/augustunbear/awesome-MINT-Kids-Resources/pull/5", en)
        self.assertIn("not counted as another placement", source)
        self.assertNotIn("seven independently", source)


if __name__ == "__main__":
    unittest.main()
