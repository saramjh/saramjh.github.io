#!/usr/bin/env python3
"""Real keyboard-loop regression for the original fullscreen navigation."""
import os
import sys
from playwright.sync_api import sync_playwright

base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "https://saramjh.github.io"
routes = ("/", "/archive/", "/tags/", "/portfolio/")
selectors = "a[href], button:not([disabled]), input:not([disabled]), [tabindex]:not([tabindex='-1'])"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True, channel=os.getenv("BLOG_TEST_BROWSER_CHANNEL") or None)
    for route in routes:
        width = 280 if route in ("/", "/portfolio/") else 375
        context = browser.new_context(viewport={"width": width, "height": 840}, locale="en-US")
        page = context.new_page()
        page.route("**/googletagmanager.com/**", lambda request: request.abort())
        page.route("**/clarity.ms/**", lambda request: request.abort())
        response = page.goto(base + route, wait_until="domcontentloaded", timeout=30000)
        assert response.status == 200, (route, response.status)
        trigger = page.locator("#menu-trigger")
        trigger.check(force=True)
        page.wait_for_function("document.querySelector('#menu-trigger').getAttribute('aria-expanded') === 'true'")
        assert page.locator("body > .wrapper, body > .folio").first.get_attribute("inert") is not None
        boundary = page.evaluate(
            """(selector) => {
               const nav = document.querySelector('nav.menu');
               const items = [...nav.querySelectorAll(selector)].filter(item => item.getClientRects().length > 0);
               return {first: items[0] === document.querySelector('#menu-trigger') ? 'toggle' : items[0].outerHTML.slice(0,90),
                   last: items[items.length-1].getAttribute('href'), count: items.length};
            }""", selectors)
        assert boundary["count"] >= 7, (route, boundary)

        page.evaluate(
            """(selector) => {
               const nav = document.querySelector('nav.menu');
               const stops = [...nav.querySelectorAll(selector)].filter(item => item.getClientRects().length > 0);
               stops[stops.length - 1].focus();
            }""", selectors)
        page.keyboard.press("Tab")
        result = page.evaluate(
            """(selector) => {
               const nav = document.querySelector('nav.menu');
               const stops = [...nav.querySelectorAll(selector)].filter(item => item.getClientRects().length > 0);
               return {isFirst: document.activeElement === stops[0], inside: nav.contains(document.activeElement)};
            }""", selectors)
        assert result == {"isFirst": True, "inside": True}, ("forward", route, result)

        page.keyboard.press("Shift+Tab")
        result = page.evaluate(
            """(selector) => {
               const nav = document.querySelector('nav.menu');
               const stops = [...nav.querySelectorAll(selector)].filter(item => item.getClientRects().length > 0);
               return {isLast: document.activeElement === stops[stops.length - 1], inside: nav.contains(document.activeElement)};
            }""", selectors)
        assert result == {"isLast": True, "inside": True}, ("reverse", route, result)

        page.keyboard.press("Escape")
        assert not trigger.is_checked(), ("escape checkbox", route)
        assert trigger.get_attribute("aria-expanded") == "false"
        assert page.evaluate("document.activeElement === document.querySelector('#menu-trigger')")
        assert page.locator("body > .wrapper, body > .folio").first.get_attribute("inert") is None
        print("PASS", route, "width", width, "navStops", boundary["count"], "forward/reverse loop; escape restores focus", flush=True)

        trigger.check(force=True)
        page.set_viewport_size({"width": 1024, "height": 840})
        page.wait_for_function("document.querySelector('#menu-trigger').checked === false")
        assert page.locator("body > .wrapper, body > .folio").first.get_attribute("inert") is None
        context.close()
    browser.close()
print("PASS mobile/portfolio navigation focus loop and desktop breakpoint reset")
