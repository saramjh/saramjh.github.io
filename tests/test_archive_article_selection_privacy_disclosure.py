"""Keep the public privacy notice aligned with archive article analytics."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PRIVACY = (ROOT / "privacy.md").read_text(encoding="utf-8")
SCRIPT = (ROOT / "assets/js/archive-search.js").read_text(encoding="utf-8")


class ArchiveArticleSelectionPrivacyDisclosureTests(unittest.TestCase):
    def test_policy_names_the_live_event_and_its_fixed_custom_parameter(self):
        match = re.search(
            r"window\.gtag\('event',\s*'(?P<event>archive_article_select)'\s*,"
            r"\s*\{(?P<payload>.*?)\}\s*\);",
            SCRIPT,
            re.DOTALL,
        )
        self.assertIsNotNone(match, "The deployed archive article event is missing")
        parameter = re.search(
            r"content_type:\s*'(?P<value>[^']+)'", match.group("payload")
        )
        self.assertIsNotNone(parameter, "The event's fixed content type is missing")
        self.assertEqual(
            re.sub(r"\s+", " ", match.group("payload")).strip(),
            f"content_type: '{parameter.group('value')}'",
        )

        self.assertIn(f"`{match.group('event')}`", PRIVACY)
        self.assertIn("`content_type` value", PRIVACY)
        self.assertIn(f"`{parameter.group('value')}`", PRIVACY)
        self.assertIn("search query", PRIVACY)
        self.assertIn("selected article title", PRIVACY)
        self.assertIn("destination article URL", PRIVACY)

    def test_existing_dnt_and_missing_analytics_disclosure_remains(self):
        self.assertIn("analytics is available", PRIVACY)
        self.assertIn("Do Not Track", PRIVACY)


if __name__ == "__main__":
    unittest.main()
