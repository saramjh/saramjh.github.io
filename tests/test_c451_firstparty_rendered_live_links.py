"""Regression tests for the optional first-party rendered anchor audit."""
from contextlib import redirect_stdout
from pathlib import Path
import io
import json
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_firstparty_project_links import (
    HOSTS, ScopedRedirect, collect, inspect, main, project_target
)


class RenderedFirstPartyTargets(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "index.html").write_text(
            """<!doctype html><html><body>
            <p>Source-only URL in code: <code>https://spoonie.kr/recipes`</code></p>
            <p>Prose only URL https://saramjh.github.io/scratchLottery/`은</p>
            <a href="https://spoonie.kr/search?utm_source=source&amp;session=secret#result">Search</a>
            <a href="https://koreaves.com/regions/">Regions</a>
            <a href="/richChecker/">Separate app</a>
            <a href="https://example.net/visit">External unrelated</a>
            <a href="/portfolio/koreaves/">Local internal</a>
            </body></html>""", encoding="utf8")
        (self.root / "deeper").mkdir()
        (self.root / "deeper/index.html").write_text(
            '<a href="https://spoonie.kr/search?tab=posts">Search again</a>'
            '<a href="https://spaceatlasedu.org/moon/phases/">Moon</a>',
            encoding="utf8")

    def tearDown(self):
        self.temp.cleanup()

    def test_actual_html_anchors_ignore_code_text_and_prose(self):
        result = collect(self.root)
        self.assertEqual(result["pages"], 2)
        self.assertEqual(result["references"], 5)
        self.assertEqual(result["targets"].get("https://spoonie.kr/search"),
                         ["deeper/index.html", "index.html"])
        self.assertEqual(len(result["targets"]), 4)
        self.assertNotIn("https://spoonie.kr/recipes", result["targets"])

    def test_all_queries_fragments_and_tracking_dropped(self):
        self.assertEqual(
            project_target("https://spoonie.kr/search?session=secret&utm_source=x#tag"),
            "https://spoonie.kr/search")
        self.assertEqual(project_target("https://spaceatlasedu.org/moon/phases/#quiz"),
                         "https://spaceatlasedu.org/moon/phases/")

    def test_preserves_unicode_url_as_pct_encoded(self):
        self.assertEqual(project_target("https://koreaves.com/species/새/"),
                         "https://koreaves.com/species/%EC%83%88/")

    def test_firstparty_exact_host_only(self):
        for val in ("http://spoonie.kr/search", "https://sub.spoonie.kr/search",
                    "https://evilspoonie.kr/", "ftp://spoonie.kr/",
                    "https://user:pass@spoonie.kr/search", "//spoonie.kr/search",
                    "https://spoonie.kr:8443/search", "mailto:test@example.com",
                    "javascript:alert(1)", "https://example.org/",
                    "", None):
            with self.subTest(val=val):
                self.assertIsNone(project_target(val))

    def test_original_samehost_exact_app_roots_preserved(self):
        self.assertEqual(project_target("/scratchLottery/"),
                         "https://saramjh.github.io/scratchLottery/")
        self.assertEqual(project_target("https://saramjh.github.io/richChecker/"),
                         "https://saramjh.github.io/richChecker/")
        self.assertIsNone(project_target("/randomMissingProject/"))
        self.assertIsNone(project_target("https://saramjh.github.io/portfolio/koreaves/"))

    def test_default_is_local_inventory_and_no_provider_fetch(self):
        report = inspect(self.root)
        self.assertEqual(report["unique_targets"], 4)
        self.assertEqual(report["verified_200"], 0)
        self.assertFalse(report["network_checked"])
        self.assertEqual(report["provider_writes"], 0)
        self.assertEqual(report["issues"], [])

    def test_explicit_live_fetcher_only_allowlisted_exact_targets(self):
        called = []
        def get(url):
            called.append(url)
            return {"status": 200}
        report = inspect(self.root, fetcher=get, max_workers=1)
        self.assertEqual(report["verified_200"], 4)
        self.assertEqual(len(called), 4)
        self.assertTrue(all("?" not in x and "#" not in x for x in called))
        self.assertTrue(all(x.startswith("https://") for x in called))
        self.assertEqual(report["status_counts"], {"200": 4})
        self.assertEqual(len(report["url_status_sha256"]), 64)

    def test_broken_actual_anchor_is_scoped_to_original_source(self):
        def get(url):
            return {"status": 404} if url.endswith("/search") else {"status": 200}
        report = inspect(self.root, fetcher=get, max_workers=2)
        self.assertEqual(report["verified_200"], 3)
        self.assertEqual(len(report["issues"]), 1)
        self.assertEqual(report["issues"][0]["url"], "https://spoonie.kr/search")
        self.assertEqual(report["issues"][0]["source_pages"],
                         ["deeper/index.html", "index.html"])

    def test_timeout_or_unreadable_never_becomes_fake_http_404(self):
        report = inspect(self.root, fetcher=lambda u: {"status": None, "error": "TimeoutError"})
        self.assertEqual(report["verified_200"], 0)
        self.assertEqual(len(report["issues"]), 4)
        self.assertTrue(all(row["status"] is None for row in report["issues"]))

    def test_redirect_cannot_leave_firstparty_host_scope(self):
        redirect = ScopedRedirect()
        class Request:
            full_url = "https://spoonie.kr/search"
        for url in ("https://evil.example/path", "http://spoonie.kr/search",
                    "https://person:secret@spoonie.kr/"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                redirect.redirect_request(Request(), None, 302, "Redirect", {}, url)

    def test_offline_cli_has_no_browser_or_network_dependency(self):
        out = io.StringIO()
        with redirect_stdout(out):
            result = main([str(self.root)])
        self.assertEqual(result, 0)
        self.assertIn("No network requests", out.getvalue())

    def test_offline_json_cli_is_machine_readable(self):
        out = io.StringIO()
        with redirect_stdout(out):
            result = main([str(self.root), "--json"])
        self.assertEqual(result, 0)
        parsed = json.loads(out.getvalue())
        self.assertFalse(parsed["network_checked"])
        self.assertEqual(parsed["unique_targets"], 4)


if __name__ == "__main__":
    unittest.main()
