"""C462: Sigub's original pay-tool articles must match the terms readers search.

The native Jekyll index contains frontmatter, not article bodies. These tests
preserve the existing articles and check only their source-backed search terms.
"""
import hashlib
import json
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = {'ko': {'slug': 'sigub-six-pay-tools-v024-ko', 'queries': ('4대보험', '근무기록', '연장수당', '휴일수당', '원천징수', '3.3% 세금'), 'bodySha256': '782970580b33dc7543bc833b9b304c5cfec6742f257d5f77d7971fee338f5d76'}, 'en': {'slug': 'sigub-six-pay-tools-v024-en', 'queries': ('night shift pay', 'overtime pay', 'holiday pay', 'take-home pay', 'withholding tax', 'social insurance', 'archived shifts'), 'bodySha256': 'e837f91cf2a7bfbe01e62642a4f1329781dc78872817cdc780dfe8ed39585061'}}


def parts(case):
    src = ROOT / "_posts" / case["slug"] / ("2026-12-11-" + case["slug"] + ".md")
    text = src.read_text(encoding="utf8")
    assert text.startswith("---\n")
    return text[4:].split("\n---\n", 1)


def index_text(record):
    return " ".join(str(record.get(k) or "") for k in
                    ("title", "description", "tags", "searchTerms", "descriptionKo", "kindKo")).casefold()


def matches(record, phrase):
    source = index_text(record)
    return all(token in source for token in phrase.casefold().split())


class SigubOriginalArticleSearchTest(unittest.TestCase):
    def test_exact_source_bound_terms_and_locale(self):
        for lang, case in CASES.items():
            with self.subTest(lang=lang):
                front, _ = parts(case)
                self.assertEqual(front.count("\narchive_search_terms:\n"), 1)
                terms = re.findall(r'^  - "([^"]+)"$', front, re.M)
                self.assertEqual(tuple(terms), tuple(case["queries"]))
                self.assertIn("permalink: /" + case["slug"] + "/", front)
                self.assertIn("alternate_lang:", front)
                self.assertIn("alternate_url:", front)
                self.assertIn("seo:", front)

    def test_original_post_bodies_untouched(self):
        for lang, case in CASES.items():
            with self.subTest(lang=lang):
                _, body = parts(case)
                digest = hashlib.sha256(body.encode("utf8")).hexdigest()
                self.assertEqual(digest, case["bodySha256"])

    def test_existing_native_index_fields_unchanged(self):
        index = (ROOT / "assets/search.json").read_text(encoding="utf8")
        script = (ROOT / "assets/js/archive-search.js").read_text(encoding="utf8")
        self.assertIn("post.archive_search_terms", index)
        self.assertIn('"searchTerms"', index)
        self.assertIn("item.searchTerms", script)
        self.assertIn("matchesTerm(item.searchText, word)", script)

    def test_actual_compiled_index_matches_real_queries(self):
        target = os.environ.get("DEV_C462_BUILD_DIR")
        if not target:
            self.skipTest("Set DEV_C462_BUILD_DIR for rendered Jekyll integration QA")
        output = Path(target)
        data = json.loads((output / "assets/search.json").read_text(encoding="utf8"))
        self.assertGreaterEqual(len(data), 280)
        for lang, case in CASES.items():
            with self.subTest(lang=lang):
                uri = "/" + case["slug"] + "/"
                record = [entry for entry in data if entry.get("url") == uri]
                self.assertEqual(len(record), 1)
                self.assertEqual(record[0].get("lang"), lang)
                for phrase in case["queries"]:
                    self.assertTrue(matches(record[0], phrase), (lang, phrase))
                self.assertTrue((output / case["slug"] / "index.html").is_file())


if __name__ == "__main__":
    unittest.main()
