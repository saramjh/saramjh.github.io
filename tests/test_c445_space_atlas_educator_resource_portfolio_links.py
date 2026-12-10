"""Source-bound direct educator-resource links from the original Dev portfolio."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "_projects/space-atlas.md"
ORIGINAL_COMMIT = "8830e3a40b00ac8a64bdfde3fe4f0820a05570e0"
SOURCE_PATHS = (
    "/",
    "/earth/seasons/",
    "/moon/phases/",
    "/moon/eclipses/",
    "/solar-system/distance-scale/",
    "/solar-system/gravity-and-orbits/",
)


class SourceBoundEducatorNavigation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = SOURCE.read_text("utf8")

    def test_original_first_party_release_is_attributed(self):
        self.assertIn(
            "https://github.com/saramjh/space_atlas_student/commit/" + ORIGINAL_COMMIT,
            self.page,
        )
        self.assertIn("December 9 source update", self.page)

    def test_all_six_existing_lesson_anchors_once(self):
        for route in SOURCE_PATHS:
            target = "https://spaceatlasedu.org" + route + "#educator-resources"
            with self.subTest(route=route):
                self.assertEqual(self.page.count("](" + target + ")"), 1)
        self.assertEqual(self.page.count("#educator-resources"), 6)

    def test_reader_questions_grouped_in_reusable_markdown(self):
        self.assertIn("## Find teaching materials from a free lesson", self.page)
        for label in ("**Moon and Earth:**", "**Scale and motion:**", "**Start from the homepage:**"):
            self.assertIn(label, self.page)
        self.assertNotIn("<style", self.page)
        self.assertNotIn("<script", self.page)

    def test_free_models_not_confused_with_paid_teacher_kits(self):
        self.assertIn("interactive models are free to open", self.page)
        self.assertIn("optional **paid classroom kits**", self.page)
        self.assertIn("separate from the free simulations", self.page)
        self.assertIn("not teacher adoption or learning outcomes", self.page)

    def test_existing_original_credit_and_lock_statements_preserved(self):
        for source in (
            "https://ncase.org/programs/",
            "https://eusci.org.uk/2026/11/10/three-space-diagrams-three-missing-clues/",
            "/space-atlas-ncase-programs-en/",
            "/space-atlas-ncase-programs-ko/",
            "/space-atlas-share-my-lesson-en/",
            "/space-atlas-share-my-lesson-ko/",
            "They do not establish school endorsement, classroom adoption or learning outcomes.",
        ):
            with self.subTest(source=source):
                self.assertIn(source, self.page)

    def test_original_route_and_indexable_modified_date(self):
        self.assertIn("slug: space-atlas", self.page)
        self.assertIn("last_modified_at: 2026-12-11", self.page)
        self.assertIn("layout: project", self.page)

    def test_short_direct_b2c1_explanation_and_no_corrupt_unicode(self):
        self.assertNotIn("\ufffd", self.page)
        self.assertNotRegex(self.page, r"\?{6,}")
        new = self.page.split("## Find teaching materials from a free lesson", 1)[1].split(
            "## Accepted open-source resource-list contributions", 1
        )[0]
        self.assertGreater(len(new), 600)
        self.assertLess(len(new), 1800)
        self.assertNotRegex(new.lower(), r"game[- ]changing|supercharge|revolutionis|unprecedented")


if __name__ == "__main__":
    unittest.main()
