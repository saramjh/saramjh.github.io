"""Verify genuine FreshExpire blog archive queries without changing article copy.

The blog's published Jekyll search.json indexes frontmatter, not article bodies.
These keywords are scoped to source-backed dates/storage/recall explanations.
"""
import hashlib
import json
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "ko": {
        "slug": "freshexpire-source-first-food-lookup-ko",
        "date": "2026-12-10",
        "queries": ("유통기한", "보관방법", "식품 회수"),
        "body_sha256": "caa9b600a19e8c90fdb82133bcbfbe3891bfd1bb6144e062ce65dda54bc3f72b",
    },
    "en": {
        "slug": "freshexpire-source-first-food-lookup-en",
        "date": "2026-12-10",
        "queries": ("expiry date", "food expiration", "storage conditions"),
        "body_sha256": "031af59db323ee85806ff669f82c0b478866cd160c30f40ba975d0eb48869bc6",
    },
}


def source_parts(case):
    p = ROOT / "_posts" / case["slug"] / (case["date"] + "-" + case["slug"] + ".md")
    data = p.read_text(encoding="utf-8")
    begin, front, body = data.split("---", 2)
    assert begin == ""
    return front, body


def indexed_text(item):
    # Mirrors the keys read by the existing assets/js/archive-search.js.
    return " ".join(str(item.get(key) or "") for key in
                    ("title", "description", "tags", "searchTerms", "descriptionKo", "kindKo")).casefold()


def matches_query(item, query):
    text = indexed_text(item)
    return all(term in text for term in query.casefold().split())


class C342FreshExpireNativeArchiveSearch(unittest.TestCase):
    def test_source_frontmatter_has_exact_scoped_hidden_synonyms(self):
        for lang, case in CASES.items():
            with self.subTest(lang=lang):
                fm, body = source_parts(case)
                self.assertEqual(fm.count("\narchive_search_terms:\n"), 1)
                block = fm.split("\narchive_search_terms:\n", 1)[1].split("\n\n", 1)[0]
                terms = re.findall(r'^\s{2}- "([^"]+)"$', block, flags=re.MULTILINE)
                self.assertEqual(tuple(terms), case["queries"])
                self.assertIn("published: true", fm)
                self.assertIn("alternate_lang:", fm)
                self.assertIn("alternate_url:", fm)
                self.assertIn("seo:", fm)

    def test_original_bilingual_article_bodies_unchanged(self):
        for lang, case in CASES.items():
            with self.subTest(lang=lang):
                _, body = source_parts(case)
                self.assertEqual(hashlib.sha256(body.encode("utf8")).hexdigest(),
                                 case["body_sha256"])

    def test_existing_jekyll_search_index_template_is_only_channel(self):
        index = (ROOT / "assets/search.json").read_text(encoding="utf8")
        js = (ROOT / "assets/js/archive-search.js").read_text(encoding="utf8")
        self.assertIn("post.archive_search_terms", index)
        self.assertIn('"searchTerms"', index)
        self.assertIn("item.searchTerms", js)
        self.assertIn("matchesTerm(item.searchText, word)", js)

    def test_rendered_index_finds_exact_source_articles_by_real_reader_terms(self):
        destination = os.environ.get("DEV_C342_BUILD_DIR")
        if not destination:
            self.skipTest("Set DEV_C342_BUILD_DIR to validate the actual Jekyll index")
        dest = Path(destination)
        items = json.loads((dest / "assets/search.json").read_text(encoding="utf8"))
        self.assertGreaterEqual(len(items), 267)  # Existing baseline; future posts may grow the index.
        self.assertEqual(len({x["url"] for x in items}), len(items))
        for lang, case in CASES.items():
            with self.subTest(lang=lang):
                target_url = "/" + case["slug"] + "/"
                matching_records = [item for item in items if item.get("url") == target_url]
                self.assertEqual(len(matching_records), 1)
                record = matching_records[0]
                self.assertEqual(record["lang"], lang)
                self.assertIn("searchTerms", record)
                for query in case["queries"]:
                    self.assertTrue(matches_query(record, query),
                                    (lang, query, record.get("searchTerms")))
                self.assertTrue((dest / case["slug"] / "index.html").is_file())
        self.assertGreaterEqual(len([x for x in items
                                     if str(x.get("url", "")).startswith(
                                         "/portfolio/recognition/#evidence-")]), 38)


if __name__ == "__main__":
    unittest.main()
