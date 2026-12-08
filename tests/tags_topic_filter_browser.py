import os
import sys
from playwright.sync_api import sync_playwright

base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:4317"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        headless=True,
        channel=os.environ.get("BLOG_TEST_BROWSER_CHANNEL") or None,
    )
    for width in (280, 375, 1440):
        page = browser.new_page(viewport={"width": width, "height": 800})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        response = page.goto(base + "/tags/", wait_until="domcontentloaded", timeout=20000)
        assert response.status == 200
        field = page.locator("#tag-topic-query")
        panel = page.locator("#tag-topic-filter")
        tag_links = page.locator("#tag-topic-links .tag-item")
        groups = page.locator("#tag-topic-post-groups .tag-topic-group")
        assert panel.is_visible()
        expected_group_count = groups.count()
        expected_link_count = tag_links.count()
        assert expected_group_count == expected_link_count - 1
        assert expected_group_count > 100
        reveal = page.locator("#tag-topic-expand-links")
        assert reveal.is_visible()
        assert page.locator("#tag-topic-links .tag-item:visible").count() == 25, "show only 24 topic chips plus all on first visit"
        assert page.locator("#tag-topic-links").evaluate("node => node.getBoundingClientRect().height") < 900
        reveal.click()
        assert page.locator("#tag-topic-links .tag-item:visible").count() == expected_link_count
        assert reveal.is_hidden()
        # The complete source is still present, while the new native summary
        # keeps the 634 article groups folded on an empty-query first visit.
        details = page.locator("#tag-topic-article-details")
        assert details.count() == 1 and not details.evaluate("node => node.open")
        assert page.locator("#tag-topic-post-groups .tag-topic-group:visible").count() == 0
        initial_height = page.evaluate("document.documentElement.scrollHeight")
        details.locator("summary").click()
        assert details.evaluate("node => node.open")
        assert page.locator("#tag-topic-post-groups .tag-topic-group:visible").count() == groups.count()
        expanded_height = page.evaluate("document.documentElement.scrollHeight")
        assert initial_height * 4 < expanded_height, (width, initial_height, expanded_height)
        details.locator("summary").click()
        assert not details.evaluate("node => node.open")
        assert page.locator("#tag-topic-post-groups .tag-topic-group:visible").count() == 0
        # The root HTML language is English; original Korean/English titles
        # inside mixed-language groups must carry their own source language.
        ko = page.locator('#tag-topic-post-groups article.post-item a[href$="-ko/"]')
        en = page.locator('#tag-topic-post-groups article.post-item a[href$="-en/"]')
        assert ko.count() >= 100 and en.count() >= 100
        assert ko.evaluate_all("nodes => nodes.every(node => node.lang === 'ko')")
        assert en.evaluate_all("nodes => nodes.every(node => node.lang === 'en')")

        field.fill("__unmatched_topic_928736")
        assert details.evaluate("node => node.open"), "search did not reveal the original article directory"
        assert page.locator("#tag-topic-status").inner_text().startswith("0 of ")
        assert page.locator("#tag-topic-links .tag-item:visible").count() == 0
        assert page.locator("#tag-topic-post-groups .tag-topic-group:visible").count() == 0
        assert page.locator("#tag-topic-post-groups article:visible").count() == 0

        field.fill("recipe")
        matched_links = page.locator("#tag-topic-links .tag-item:visible")
        matched_groups = page.locator("#tag-topic-post-groups .tag-topic-group:visible")
        assert matched_links.count() > 0
        assert matched_groups.count() == matched_links.count()
        assert matched_groups.first.locator("h2[id]").is_visible()
        matched_links.first.click()
        assert page.evaluate("window.location.hash") != ""
        # A native fragment link must give keyboard focus to the destination
        # heading. A scroll-only jump otherwise leaves focus on BODY.
        assert page.evaluate("""() => {
            const heading = document.getElementById(decodeURIComponent(location.hash.slice(1)));
            return heading && document.activeElement === heading && heading.tabIndex === -1;
        }"""), ("topic deep link did not focus its heading", width)

        page.reload(wait_until="domcontentloaded")
        assert field.input_value() == "recipe"
        assert page.locator("#tag-topic-post-groups .tag-topic-group:visible").count() == matched_links.count()
        field.fill("")
        assert page.locator("#tag-topic-post-groups .tag-topic-group:visible").count() == groups.count()
        assert page.locator("#tag-topic-links .tag-item:visible").count() == tag_links.count()
        assert not errors, (width, errors)
        page.close()

        no_js = browser.new_context(
            viewport={"width": width, "height": 800},
            java_script_enabled=False,
        )
        static = no_js.new_page()
        fallback = static.goto(base + "/tags/", wait_until="domcontentloaded", timeout=20000)
        assert fallback.status == 200
        assert static.locator("#tag-topic-filter").is_hidden()
        assert static.locator("#tag-topic-expand-links").is_hidden()
        assert static.locator("#tag-topic-article-details").evaluate("node => node.open"), "no-JS source must remain fully expanded"
        assert static.locator("#tag-topic-post-groups .tag-topic-group:visible").count() == expected_group_count
        assert static.locator("#tag-topic-links .tag-item:visible").count() == expected_link_count
        no_js.close()
    browser.close()
print("PASS topic groups match search; clear/reload/hash/no-JS and 280/375/1440 widths")
