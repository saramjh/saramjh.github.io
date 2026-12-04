"""Rendered archive search, browse fallback, reload and index-failure regression."""
import os
import sys
from playwright.sync_api import sync_playwright

BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:4317"

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        channel=os.environ.get("BLOG_TEST_BROWSER_CHANNEL") or None,
    )
    for width in (375, 1440):
        page = browser.new_page(viewport={"width": width, "height": 780})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        response = page.goto(BASE + "/archive/", wait_until="domcontentloaded", timeout=20000)
        assert response.status == 200
        browse = page.locator("#archive-browse-section")
        field = page.locator("#search-input")
        assert browse.is_visible(), ("initial archive hidden", width)
        assert browse.locator("article").count() > 10
        assert browse.locator('a[href="/rich-tester/"]').count() == 0, (
            "legacy redirect must not appear as an archive article", width
        )
        index_response = page.request.get(BASE + "/assets/search.json")
        assert index_response.status == 200
        assert not any(row["url"] == "/rich-tester/" for row in index_response.json()), (
            "legacy redirect must not appear in article search", width
        )
        # Actual reader flow: the last Show more button disappears. A keyboard
        # user must continue at the first newly revealed article, not BODY.
        field.fill("AI")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        batch_count = 0
        while page.locator("#search-more-articles").is_visible():
            prior_count = page.locator("#search-results a").count()
            page.locator("#search-more-articles").click()
            after_count = page.locator("#search-results a").count()
            assert after_count > prior_count, ("no newly revealed articles", width)
            assert page.evaluate(
                "index => document.activeElement === document.querySelectorAll('#search-results a')[index]",
                prior_count,
            ), ("keyboard focus lost after Show more", width, prior_count)
            batch_count += 1
            assert batch_count < 50, "pagination loop"
        assert batch_count > 0 and page.locator("#search-more-articles").is_hidden()
        assert page.locator("#search-result-status").inner_text().endswith(
            f"{page.locator('#search-results a').count()}."
        ), ("final archive article count changed", width)
        field.fill("Spoonie")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        assert browse.is_hidden(), ("full archive mixed with search", width)
        assert page.locator("#search-article-section").is_visible()
        assert page.locator("#search-results li").count() > 0
        field.fill("cokacremote github")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        github_links = page.locator('#search-results a')
        assert set(github_links.evaluate_all(
            "elements => elements.map(el => el.getAttribute('href'))"
        )) == {
            '/ai-coding-context-continuity-cokacremote/',
            '/en-ai-coding-context-continuity-cokacremote/',
        }, ("published GitHub source guide is not discoverable", width)
        assert set(github_links.evaluate_all(
            "elements => elements.map(el => el.getAttribute('lang'))"
        )) == {'ko', 'en'}, ("article language metadata lost", width)
        assert page.locator('#evidence-search-results a').count() == 0, (
            "original articles must not be misclassified as external evidence", width
        )
        # A touch reader can inspect the source description without hovering a title.
        field.fill("Impeccable")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        result_links = page.locator('#search-results li a')
        descriptions = page.locator('#search-results li .archive-result-description')
        assert result_links.count() == 2 and descriptions.count() == 2, (
            "existing bilingual Impeccable summaries missing", width
        )
        for i in range(2):
            assert descriptions.nth(i).is_visible(), ("summary hidden", width, i)
            assert descriptions.nth(i).inner_text() == result_links.nth(i).get_attribute('title'), (
                "summary differs from original source description", width, i
            )
        assert page.evaluate(
            "getComputedStyle(document.querySelector('#search-results .archive-result-description')).webkitLineClamp"
        ) == '2', ("bounded summary layout missing", width)
        # The original recognition ledger has one Korean source citation.
        # Reuse its existing KO anchor and summary without duplicating index rows.
        field.fill("자료 인용")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Verified external records: 1.')"
        )
        citation = page.locator('#evidence-search-results a')
        assert citation.count() == 1, ("Korean citation query duplicated or lost", width)
        assert citation.first.get_attribute('href') == (
            '/portfolio/recognition/ko/#evidence-daily-korea-suncheon-koreaves-citation'
        ), ("Korean source citation linked to wrong archive locale", width)
        assert page.locator('#evidence-search-results .archive-result-description').first.get_attribute('lang') == 'ko'
        assert '자료 인용 1건' in page.locator('#evidence-search-results .archive-result-description').first.inner_text()
        field.fill("NCASE")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Verified external records: 1.')"
        )
        assert page.locator('#evidence-search-results a').first.get_attribute('href') == (
            '/portfolio/recognition/#evidence-ncase-space-atlas-programs'
        ), ("English source query changed existing archive link", width)
        field.fill("zz-no-matches-999")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('No matching')"
        )
        assert browse.is_hidden(), ("unfiltered posts below no-match result", width)
        assert page.locator("#search-results li").count() == 0
        field.fill("")
        assert browse.is_visible(), ("clearing search did not restore archive", width)
        field.fill("Spoonie")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        page.reload(wait_until="domcontentloaded")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        assert field.input_value() == "Spoonie", ("history query lost", width)
        assert browse.is_hidden(), ("restored query exposed full archive", width)
        # Native same-document Back/Forward changes the active history entry
        # without reloading this page or re-running its initial search setup.
        page.evaluate("() => history.pushState({unrelated:'keep'}, '', '#native-query')")
        field.fill("KoreAves")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        page.go_back()
        page.wait_for_function(
            "() => document.querySelector('#search-input').value === 'Spoonie'"
        )
        assert browse.is_hidden(), ("Back lost the archived query", width)
        page.go_forward()
        page.wait_for_function(
            "() => document.querySelector('#search-input').value === 'KoreAves'"
        )
        page.evaluate("() => history.pushState({unrelated:'keep'}, '', '#fresh-browse')")
        page.go_back()
        page.wait_for_function(
            "() => document.querySelector('#search-input').value === 'KoreAves'"
        )
        page.go_forward()
        page.wait_for_function(
            "() => document.querySelector('#search-input').value === ''"
        )
        assert browse.is_visible(), ("fresh history entry inherited stale search", width)
        assert not errors, (width, errors)
        page.close()

        offline = browser.new_page(viewport={"width": width, "height": 780})
        offline.route("**/assets/search.json", lambda route: route.abort())
        offline.goto(BASE + "/archive/", wait_until="domcontentloaded", timeout=20000)
        offline.locator("#search-input").fill("Spoonie")
        offline.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('unavailable')"
        )
        assert offline.locator("#archive-browse-section").is_visible(), (
            "index failure removed the no-JS browse fallback", width
        )
        offline.close()

        no_js = browser.new_context(
            viewport={"width": width, "height": 780},
            java_script_enabled=False,
        )
        static = no_js.new_page()
        static.goto(BASE + "/archive/", wait_until="domcontentloaded", timeout=20000)
        assert static.locator("#archive-browse-section").is_visible(), (
            "dated archive missing without JS", width
        )
        no_js.close()
    browser.close()
print("PASS archive search filtered state, no-results, clear, reload, index failure, no-JS fallback")
