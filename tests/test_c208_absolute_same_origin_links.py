"""First-party Jekyll absolute-link coverage, excluding independently hosted apps."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("c208_internal_links", ROOT / "scripts" / "check_internal_links.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


class AbsoluteSameOriginLinks(unittest.TestCase):
    def inspect(self, home_links, destination='<h2 id="original-section">Original section</h2>'):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            (site / "index.html").write_text('<main>' + ''.join(
                '<a href="' + x + '">Link</a>' for x in home_links
            ) + '</main>', encoding="utf8")
            (site / "archive").mkdir()
            (site / "archive" / "index.html").write_text(destination, encoding="utf8")
            return CHECK.inspect(site)

    def test_invalid_absolute_same_origin_page_does_not_silently_pass(self):
        report = self.inspect(['https://saramjh.github.io/missing-first-party-page/'])
        self.assertEqual(len(report['failures']), 1)
        self.assertIn('missing local destination', report['failures'][0])

    def test_absolute_same_origin_existing_page_and_fragment_pass(self):
        report = self.inspect(['https://saramjh.github.io/archive/#original-section'])
        self.assertEqual(report['failures'], [])
        self.assertEqual(report['checked_fragments'], 1)

    def test_invalid_absolute_same_origin_fragment_is_reported(self):
        report = self.inspect(['https://saramjh.github.io/archive/#no-such-heading'])
        self.assertEqual(len(report['failures']), 1)
        self.assertIn('missing target fragment', report['failures'][0])

    def test_external_host_and_deceptive_suffix_remain_out_of_scope(self):
        report = self.inspect(['https://external.example/page/#missing',
                               'https://saramjh.github.io.evil.example/page/'])
        self.assertEqual(report['failures'], [])
        self.assertEqual(report['checked_links'], 0)

    def test_independently_hosted_apps_are_not_claimed_by_blog_repo(self):
        report = self.inspect(['https://saramjh.github.io/scratchLottery/math/#independenceLesson',
                               'https://saramjh.github.io/richChecker-us/',
                               'https://saramjh.github.io/URLschedule',
                               'https://saramjh.github.io/pomodorotimerKR/'])
        self.assertEqual(report['failures'], [])
        self.assertEqual(report['separate_app_roots'], 4)

    def test_unverified_child_under_independent_app_is_not_implicitly_exempt(self):
        report = self.inspect(['https://saramjh.github.io/richChecker/unknown-child/'])
        self.assertEqual(report['separate_app_roots'], 0)
        self.assertEqual(len(report['failures']), 1)
        self.assertIn('missing local destination', report['failures'][0])

    def test_relative_and_root_relative_contracts_still_work(self):
        report = self.inspect(['/archive/#original-section', 'archive/#original-section'])
        self.assertEqual(report['failures'], [])
        self.assertEqual(report['checked_fragments'], 2)


if __name__ == '__main__':
    unittest.main()
