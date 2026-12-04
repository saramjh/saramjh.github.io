"""Regression: the original dated archive exposes a date for every linked article."""
import os
import re
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "archive.html").read_text("utf8")
ITEM = re.compile(r'<article class="post-item">.*?</article>', re.S)
DATE = re.compile(r'<time class="post-item-date" datetime="(\d{4}-\d{2}-\d{2})">(\d{4}-\d{2}-\d{2})</time>')


class C119ArchiveDates(unittest.TestCase):
    def test_original_template_uses_semantic_calendar_date(self):
        self.assertIn('datetime="{{ post.date | date: \'%Y-%m-%d\' }}"', SOURCE)
        self.assertIn("{{ post.date | date: '%Y-%m-%d' }}</time>", SOURCE)
        self.assertEqual(SOURCE.count('<time class="post-item-date"'), 1)
        self.assertIn('href="{{ post.url }}"', SOURCE)

    def test_build_preserves_every_other_page_and_archive_links(self):
        before = os.environ.get("DEV_C119_BASELINE_SITE_DIR")
        after = os.environ.get("DEV_C119_SITE_DIR")
        if not (before and after):
            self.skipTest("Set baseline and candidate build directories")
        before, after = Path(before), Path(after)
        old_pages = sorted(before.rglob("*.html"))
        self.assertEqual(len(old_pages), 240)
        for p in old_pages:
            relative = p.relative_to(before)
            new_file = after / relative
            self.assertTrue(new_file.is_file(), str(relative))
            if relative != Path("archive/index.html"):
                self.assertEqual(p.read_bytes(), new_file.read_bytes(), str(relative))
        old = (before / "archive/index.html").read_text("utf8")
        new = (after / "archive/index.html").read_text("utf8")
        old_items, new_items = ITEM.findall(old), ITEM.findall(new)
        self.assertEqual(len(old_items), 220)
        self.assertEqual(len(new_items), len(old_items))
        found_dates = []
        for old_item, new_item in zip(old_items, new_items):
            matches = DATE.findall(new_item)
            self.assertEqual(len(matches), 1, new_item[:110])
            attr, displayed = matches[0]
            self.assertEqual(displayed, attr)
            date.fromisoformat(attr)
            found_dates.append(attr)
            # Removing only the new time element leaves existing original article markup.
            self.assertEqual(
                re.sub(r'\s*<time class="post-item-date" datetime="\d{4}-\d{2}-\d{2}">\d{4}-\d{2}-\d{2}</time>', '', new_item),
                old_item,
            )
        self.assertEqual(found_dates, sorted(found_dates, reverse=True))
        # Original search results, script, year groups and all 220 links remain intact.
        self.assertEqual(new.count('id="search-result-status"'), old.count('id="search-result-status"'))
        self.assertEqual(len(re.findall(r'<h2>\s*20\d\d\s*</h2>', new)), 3)
        self.assertEqual(len(re.findall(r'<h2>\s*20\d\d\s*</h2>', old)), 3)
        print("C119_ARCHIVE_DATES", len(found_dates), "dates; 239 other HTML unchanged", flush=True)


if __name__ == "__main__":
    unittest.main()
