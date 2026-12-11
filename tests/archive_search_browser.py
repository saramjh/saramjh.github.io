"""Rendered archive search, browse fallback, reload and index-failure regression."""
import os
import re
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
        # GSC final query/page evidence (Nov 20–Dec 5): these real Epson
        # searches reached the existing cautionary L3106 case article, but
        # the old title/description/tag-only internal index returned nothing.
        for original_query in (
            "l3156 잉크패드 리셋",
            "엡손 l3100 잉크 패드 리셋 프로그램",
            "엡손 l3150 잉크 패드 리셋 프로그램",
            "adjprog l3100",
        ):
            field.fill(original_query)
            page.wait_for_function(
                "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
            )
            assert '/epson-waste-ink-pad-reset-without-key/' in (
                page.locator('#search-results a').evaluate_all(
                    "elements => elements.map(el => el.getAttribute('href'))"
                )
            ), ("actual source-backed Epson query not discoverable", width, original_query)
        field.fill('l3256 잉크패드 리셋')
        assert '/epson-waste-ink-pad-reset-without-key/' not in (
            page.locator('#search-results a').evaluate_all(
                "elements => elements.map(el => el.getAttribute('href'))"
            )
        ), ("never invent unsupported L3256 compatibility or model coverage", width)
        # The published 260-row archive has no genuine RAG entry. Previously
        # its seven matches came only from storage/coverage inside other words.
        field.fill("RAG")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('No matching')"
        )
        assert page.locator("#search-results li").count() == 0, (
            "RAG must not return unrelated storage or coverage articles", width
        )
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
        # Actual original GSC query names three coding assistants in the
        # existing bilingual context article; indexing only the title/description
        # previously hid both source guides from this precise archive lookup.
        field.fill("Claude Code Cursor Codex")
        page.wait_for_function(
            "() => document.querySelector('#search-result-status').textContent.includes('Articles:')"
        )
        cross_client_links = set(page.locator("#search-results a").evaluate_all(
            "elements => elements.map(el => el.getAttribute('href'))"
        ))
        assert {
            "/ai-coding-context-continuity-cokacremote/",
            "/en-ai-coding-context-continuity-cokacremote/",
        }.issubset(cross_client_links), ("cross-client guide not discoverable", width)
        assert page.locator("#evidence-search-results a").count() == 0, (
            "source guide should not be represented as earned third-party evidence", width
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
        assert offline.locator("#archive-static-projects a").count() == 6, (
            "index failure hid the six original project cases", width
        )
        assert offline.locator(
            '#archive-browse-section a[href="/portfolio/recognition/"]'
        ).count() == 1, ("external evidence hub lost when search failed", width)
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
        assert static.locator(".search-article").is_hidden(), (
            "nonfunctional search input shown without JavaScript", width
        )
        projects = set(static.locator("#archive-static-projects a").evaluate_all(
            "nodes => nodes.map(node => node.getAttribute('href'))"
        ))
        assert projects == {
            "/portfolio/koreaves/",
            "/portfolio/space-atlas/",
            "/portfolio/ai-agent-systems/",
            "/portfolio/spoonie/",
            "/portfolio/sigub/",
            "/portfolio/freshexpire/",
        }, ("the six source-owned project pages are missing without JS", width, projects)
        assert static.locator(
            '#archive-browse-section a[href="/portfolio/recognition/"]'
        ).count() == 1, ("recognition hub missing without JS", width)
        assert static.locator("#archive-browse-section article.post-item").count() > 200
        no_js.close()
    # A reader's chosen archive URL determines UI language, even when their
    # browser locale differs. Both pages retain the same original source URLs.
    for locale, route in (("en-US", "/archive/"), ("ko-KR", "/ko/archive/"),
                          ("en-US", "/ko/archive/"), ("ko-KR", "/archive/")):
        for width in (390, 1440):
            localized = browser.new_context(
                viewport={"width": width, "height": 844}, locale=locale
            )
            reader = localized.new_page()
            response = reader.goto(BASE + route, wait_until="domcontentloaded")
            assert response.status == 200
            field = reader.locator("#search-input")
            korean = route.startswith("/ko/")
            expected_label = (
                "프로젝트, 글, 외부 기록 검색" if korean
                else "Search projects, articles and verified external records"
            )
            assert field.get_attribute("aria-label") == expected_label, (
                "selected archive route locale not applied to search accessibility", locale, route, width
            )
            assert field.get_attribute("placeholder") == expected_label
            assert field.get_attribute("lang") == ("ko" if korean else None)
            assert reader.locator("#search-evidence-heading").inner_text().strip() == (
                "확인된 외부 기록" if korean else "Verified external records"
            )
            assert reader.locator("#search-article-heading").inner_text().strip() == (
                "글" if korean else "Articles"
            )
            field.fill("시급이요")
            source_links = reader.locator("#search-results a")
            source_links.first.wait_for(state="visible")
            project_links = reader.locator("#project-search-results a")
            assert project_links.count() == 1 and project_links.first.get_attribute("href") == "/portfolio/sigub/", (
                "first-party Sigub project case not directly discoverable", locale, width
            )
            expected_project_heading = "프로젝트" if korean else "Projects"
            assert reader.locator("#search-project-heading").inner_text().strip() == expected_project_heading, (
                "project result heading locale mismatch", locale, width
            )
            found_urls = source_links.evaluate_all(
                "links => links.map(link => link.getAttribute('href'))"
            )
            # New dated source articles may match the same project name.
            # Both locale modes must still expose the original product article,
            # with original source URLs and no translated replacement links.
            assert "/pay-calculator-for-part-time-job/" in found_urls, (
                "original Sigub source article disappeared from archive", locale, width
            )
            assert "/sigub-payroll-boundaries-ko/" in found_urls, (
                "new Korean Sigub article missing from Korean-title query", locale, width
            )
            status = reader.locator("#search-result-status")
            text = status.inner_text()
            pattern = (
                r"확인된 외부 기록: 0건\. (?:프로젝트: \d+건\. )?글: 전체 (\d+)건 중 (\d+)건 표시\."
                if korean else r"Verified external records: 0\. (?:Projects: \d+\. )?Articles: (\d+) of (\d+)\."
            )
            counts = re.fullmatch(pattern, text)
            assert counts, ("localized count changed", locale, width, text)
            shown, total = (
                (int(counts.group(2)), int(counts.group(1)))
                if korean else (int(counts.group(1)), int(counts.group(2)))
            )
            assert shown == len(found_urls) and total >= shown, (
                "result counts differ from original source links", locale, width
            )
            assert status.get_attribute("lang") == ("ko" if korean else None)
            # The English source has the project's Latin name, and remains
            # discoverable regardless of which UI language is active.
            field.fill("Sigub")
            latin_urls = reader.locator("#search-results a").evaluate_all(
                "links => links.map(link => link.getAttribute('href'))"
            )
            assert {
                "/sigub-payroll-boundaries-en/",
                "/sigub-payroll-boundaries-ko/",
                "/pay-calculator-for-part-time-job/",
            }.issubset(latin_urls), (
                "source language records missing from original brand query", locale, width
            )
            # Spoonie has more than 20 original entries. Test the full page
            # batch size without relying on broad substring false positives.
            field.fill("Spoonie")
            more = reader.locator("#search-more-articles")
            more.wait_for(state="visible")
            assert more.inner_text() == (
                "글 10개 더 보기" if korean else "Show 10 more articles"
            )
            field.fill("c129-very-unlikely-original-archive-result")
            assert status.inner_text() == (
                "일치하는 프로젝트, 글 또는 외부 기록이 없습니다."
                if korean else "No matching projects, articles or verified external records."
            )
            assert reader.evaluate(
                "() => document.documentElement.scrollWidth <= innerWidth"
            ), ("localized search caused horizontal scrolling", locale, width)
            if korean:
                unavailable = localized.new_page()
                unavailable.route("**/assets/search.json", lambda route: route.abort())
                unavailable.goto(BASE + route, wait_until="domcontentloaded")
                unavailable.locator("#search-input").fill("시급이요")
                unavailable.wait_for_function(
                    "() => document.querySelector('#search-result-status').textContent.includes('검색을 사용할 수 없습니다.')"
                )
                assert unavailable.locator("#archive-browse-section").is_visible(), (
                    "Korean error response must retain original dated browse fallback",
                    width,
                )
                unavailable.close()
            localized.close()

    browser.close()
print("PASS archive search filtered state, no-results, clear, reload, index failure, no-JS fallback and native Korean/English reader locale")
