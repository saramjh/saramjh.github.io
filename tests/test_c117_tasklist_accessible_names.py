"""Source-bound accessible labels on the original Sigub completed checklist."""
from html import unescape
from pathlib import Path
import os
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / '_posts/pay-calculator-for-part-time-job/2025-07-08-pay-calculator-for-part-time-job.md'
ARTICLE = Path('pay-calculator-for-part-time-job/index.html')


def labels_from_source():
    source = SOURCE.read_text('utf8')
    found = re.findall(r'(?m)^\s+- \[x\] \{: aria-label="완료: ([^\"]+)" \}\*\*([^*]+)\*\*', source)
    return [(title, strong.rstrip(': ：').strip()) for title, strong in found]


class C117OriginalTaskLists(unittest.TestCase):
    def test_all_fourteen_existing_checked_tasks_have_source_derived_names(self):
        names = labels_from_source()
        self.assertEqual(len(names), 14)
        self.assertEqual(len(set(x for x, _ in names)), 14)
        for label, title in names:
            self.assertEqual(label, title.replace('`', ''), (label, title))
        self.assertNotIn('\ufffd', SOURCE.read_text('utf8'))

    def test_build_changed_only_fourteen_input_accessibility_attributes(self):
        old_root = os.getenv('DEV_C117_BASELINE_SITE_DIR')
        new_root = os.getenv('DEV_C117_SITE_DIR')
        if not old_root or not new_root:
            self.skipTest('Set DEV_C117_BASELINE_SITE_DIR and DEV_C117_SITE_DIR')
        old_root, new_root = Path(old_root), Path(new_root)
        pages = list(old_root.rglob('*.html'))
        self.assertEqual(len(pages), 240)
        changed = []
        for before in pages:
            relative = before.relative_to(old_root)
            after = new_root / relative
            self.assertTrue(after.is_file(), str(after))
            old_html, new_html = before.read_text('utf8'), after.read_text('utf8')
            if relative == ARTICLE:
                self.assertEqual(old_html.count('task-list-item-checkbox'), 14)
                self.assertEqual(new_html.count('task-list-item-checkbox'), 14)
                source_names = [x[0] for x in labels_from_source()]
                marks = re.findall(
                    r'<input type="checkbox" class="task-list-item-checkbox" disabled="disabled" checked="checked" aria-label="완료: ([^\"]+)" />',
                    new_html,
                )
                self.assertEqual([unescape(x) for x in marks], source_names)
                clean = re.sub(r' aria-label="완료: [^\"]+"(?= />)', '', new_html)
                self.assertEqual(clean, old_html,
                                 'Existing body, media, links, layout and metadata must be byte-identical')
                changed.append(str(relative))
            else:
                self.assertEqual(old_html, new_html, str(relative))
        self.assertEqual(changed, [str(ARTICLE)])
        print('C117_ARTICLE_ONLY_CHANGE',changed,'14 source-bound named inputs; other239 identical',flush=True)


if __name__ == '__main__':
    unittest.main()
