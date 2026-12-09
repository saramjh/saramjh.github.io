"""Browser geometry regression for portfolio design system and legacy theme collisions.
Run with: python3.9 tests/portfolio_layout_smoke.py [base_url]
Requires playwright + chromium in local development environment.
"""
import os
import re
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'http://127.0.0.1:4317'
PAGES = ('/portfolio/', '/portfolio/recognition/', '/portfolio/koreaves/', '/portfolio/space-atlas/', '/portfolio/spoonie/', '/portfolio/sigub/', '/portfolio/ai-agent-systems/', '/koreaves-external-resources-ko/')

# Match the actual confirmed recognition ledger and the article's selected IDs.
ROOT = Path(__file__).resolve().parents[1]
LEDGER = (ROOT / '_data' / 'recognitions.yml').read_text(encoding='utf-8')


def confirmed_evidence():
    records = []
    for block in re.split(r'(?m)^- id: ', LEDGER)[1:]:
        fields = dict(re.findall(r'(?m)^  (project|type|status): (.+)$', block))
        if fields.get('status') == 'confirmed':
            records.append({'id': block.splitlines()[0].strip(), **fields})
    assert records, 'No confirmed external evidence found in source ledger'
    assert len({record['id'] for record in records}) == len(records), 'Duplicate external evidence IDs'
    return records


EVIDENCE = confirmed_evidence()
FEATURED_HOME_LISTINGS = ("ncase-space-atlas-programs", "webapps-spoonie-listing")
FEATURED_HOME_COVERAGE = ("trendhunter-scratch-lottery-2025",)
POST = (ROOT / '_posts' / 'folio-koreaves-resources-ko' / '2026-11-02-folio-koreaves-resources-ko.md').read_text(encoding='utf-8')
EVIDENCE_IDS_MATCH = re.search(r'(?m)^evidence_ids: \[([^\]]+)\]$', POST)
assert EVIDENCE_IDS_MATCH, 'Milestone article evidence list missing'
POST_EVIDENCE_IDS = {value.strip() for value in EVIDENCE_IDS_MATCH.group(1).split(',')}


def expected_evidence_count(path):
    if path == '/portfolio/':
        return sum(item['type'] == 'publication' or item['id'] in FEATURED_HOME_LISTINGS or item['id'] in FEATURED_HOME_COVERAGE for item in EVIDENCE)
    if path == '/portfolio/recognition/':
        return len(EVIDENCE)
    if path == '/koreaves-external-resources-ko/':
        return sum(item['project'] == 'koreaves' and item['id'] in POST_EVIDENCE_IDS for item in EVIDENCE)
    if path.startswith('/portfolio/'):
        project = path.strip('/').split('/')[-1]
        return sum(item['project'] == project for item in EVIDENCE)
    return 0

with sync_playwright() as p:
    # CI checks against the browser already installed on the GitHub runner.
    # Local runs keep Playwright's bundled Chromium unless explicitly opted in.
    browser_channel = os.environ.get("BLOG_TEST_BROWSER_CHANNEL") or None
    browser = p.chromium.launch(headless=True, channel=browser_channel)
    # Non-portfolio keyboard bypass must work on the original blog layouts.
    # Test only built first-party pages; no external navigation or real analytics.
    for viewport in (390, 768, 1440):
        for route in ('/', '/about/', '/archive/', '/epson-waste-ink-pad-reset-without-key/'):
            page = browser.new_page(viewport={'width': viewport, 'height': 900})
            page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
            page.route('https://www.clarity.ms/**', lambda route: route.abort())
            response = page.goto(BASE + route, wait_until='domcontentloaded', timeout=20000)
            assert response.status == 200, (viewport, route, 'original blog skip route unavailable')
            bypass = page.locator('.site-skip-link')
            assert bypass.count() == 1, (viewport, route, 'skip link missing')
            assert bypass.get_attribute('href') == '#main-content'
            expected_label = ('본문으로 건너뛰기' if route.startswith('/epson-')
                              else 'Skip to main content')
            assert bypass.inner_text().strip() == expected_label, (
                viewport, route, 'wrong blog-language skip label')
            assert bypass.bounding_box()['y'] < 0, (viewport, route, 'skip link visible without focus')
            page.keyboard.press('Tab')
            assert bypass.evaluate('el => document.activeElement === el'), (
                viewport, route, 'skip link not first keyboard focus')
            bounds = bypass.bounding_box()
            assert bounds and bounds['y'] >= 0 and bounds['x'] >= 0, (
                viewport, route, 'skip link not revealed on focus', bounds)
            page.keyboard.press('Enter')
            page.wait_for_function("document.activeElement?.id === 'main-content'", timeout=5000)
            assert page.evaluate("window.location.hash") == '#main-content'
            page.close()
            print('PASS original blog keyboard bypass', viewport, route)
    # C232: a real static Korean home, linked reciprocally from the existing
    # English home. The language switch and project links must not need JS.
    for viewport in (390, 768, 1440):
        for route, lang in (('/', 'en-US'), ('/ko/', 'ko')):
            page = browser.new_page(viewport={'width': viewport, 'height': 900})
            page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
            page.route('https://www.clarity.ms/**', lambda route: route.abort())
            response = page.goto(BASE + route, wait_until='domcontentloaded', timeout=20000)
            assert response.status == 200, (viewport, route, 'home route unavailable')
            assert page.locator('html').get_attribute('lang') == lang
            assert page.locator('.project-showcase-link').count() == 7
            assert page.locator('.post-item-title a').count() == 100
            assert page.locator('details.older-posts-disclosure').count() == 1
            assert page.locator('details.older-posts-disclosure').evaluate('node => node.open') is False
            assert page.locator('link[rel="canonical"]').get_attribute('href') == (
                'https://saramjh.github.io/ko/' if lang == 'ko' else 'https://saramjh.github.io/')
            assert page.locator('link[rel="alternate"][hreflang="ko"]').get_attribute('href') == (
                'https://saramjh.github.io/ko/')
            assert page.locator('link[rel="alternate"][hreflang="en-US"]').get_attribute('href') == (
                'https://saramjh.github.io/')
            assert page.locator('link[rel="alternate"][hreflang="x-default"]').get_attribute('href') == (
                'https://saramjh.github.io/')
            assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2
            switch = page.locator('.home-language-switch a')
            assert switch.count() == 1
            bounds = switch.bounding_box()
            assert bounds and bounds['height'] >= 44 and bounds['x'] >= 0
            assert bounds['x'] + bounds['width'] <= viewport + 2
            light_style = switch.evaluate("""el => {
                const style = getComputedStyle(el);
                const rgb = value => value.match(/[0-9.]+/g).slice(0, 3).map(Number).map(v => v / 255);
                const luminance = value => {
                    const [r, g, b] = rgb(value).map(v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
                    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
                };
                const fg = luminance(style.color);
                const bg = luminance(getComputedStyle(document.body).backgroundColor);
                return {
                    paddingLeft: style.paddingLeft,
                    paddingRight: style.paddingRight,
                    color: style.color,
                    contrast: (Math.max(fg, bg) + 0.05) / (Math.min(fg, bg) + 0.05)
                };
            }""")
            assert light_style['paddingLeft'] == '8px' and light_style['paddingRight'] == '8px', (
                viewport, route, 'language switch spacing must follow the 4px grid', light_style)
            assert light_style['contrast'] >= 4.5, (
                viewport, route, 'light-theme language link contrast', light_style)
            page.evaluate("document.body.setAttribute('data-theme', 'dark')")
            dark_style = switch.evaluate("""el => {
                const style = getComputedStyle(el);
                const rgb = value => value.match(/[0-9.]+/g).slice(0, 3).map(Number).map(v => v / 255);
                const luminance = value => {
                    const [r, g, b] = rgb(value).map(v => v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
                    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
                };
                const fg = luminance(style.color);
                const bg = luminance(getComputedStyle(document.body).backgroundColor);
                return {
                    color: style.color,
                    background: getComputedStyle(document.body).backgroundColor,
                    contrast: (Math.max(fg, bg) + 0.05) / (Math.min(fg, bg) + 0.05)
                };
            }""")
            assert dark_style['color'] == 'rgb(255, 82, 119)', (
                viewport, route, 'existing dark theme link token not applied', dark_style)
            assert dark_style['contrast'] >= 4.5, (
                viewport, route, 'dark-theme language link contrast', dark_style)
            page.evaluate("document.body.removeAttribute('data-theme')")
            if lang == 'ko':
                assert page.get_by_role('navigation', name='주 탐색', exact=True).count() == 1
                assert page.locator('.post-item-title a').evaluate_all(
                    "links => links.every(link => link.lang === 'ko')")
                assert switch.get_attribute('href') == '/'
                assert page.locator('#projects-heading').inner_text() == '프로젝트와 서비스'
            else:
                assert switch.get_attribute('href') == '/ko/'
                assert page.locator('#projects-heading').inner_text() == 'Projects & Services'
            selection_check = page.evaluate("""() => {
              const switchLink = document.querySelector('.home-language-switch a');
              const calls = [];
              const oldGtag = window.gtag;
              const oldDnt = window.doNotTrack;
              window.gtag = function(){ calls.push(Array.from(arguments)); };
              switchLink.addEventListener('click', event => event.preventDefault(), {once:true});
              switchLink.click();
              const enabled = calls.slice();
              window.doNotTrack = '1';
              switchLink.addEventListener('click', event => event.preventDefault(), {once:true});
              switchLink.click();
              const afterDnt = calls.length;
              window.doNotTrack = oldDnt;
              window.gtag = undefined;
              switchLink.addEventListener('click', event => event.preventDefault(), {once:true});
              switchLink.click();
              const afterMissingGa4 = calls.length;
              window.gtag = oldGtag;
              return {enabled,afterDnt,afterMissingGa4,href:switchLink.getAttribute('href')};
            }""")
            assert selection_check['enabled'] == [['event','select_content',{
                'content_type':'homepage_language_switch_'+('ko_to_en' if lang == 'ko' else 'en_to_ko'),
                'item_id':'ko_to_en' if lang == 'ko' else 'en_to_ko'
            }]], (viewport,route,'home locale event',selection_check)
            assert selection_check['afterDnt'] == 1 and selection_check['afterMissingGa4'] == 1, (
                viewport,route,'DNT/missing-GA4 guard',selection_check)
            assert selection_check['href'] == ('/' if lang == 'ko' else '/ko/'), (
                viewport,route,'native link destination changed',selection_check)
            if viewport == 390:
                switch.click()
                page.wait_for_url('**/ko/' if lang != 'ko' else BASE + '/')
                assert page.locator('html').get_attribute('lang') == ('ko' if lang != 'ko' else 'en-US')
            page.close()
            print('PASS static C232 Korean home reciprocal source and mobile', viewport, route)
    # The Korean static page is also available without JavaScript, which
    # leaves original links and the native details/summary accessible.
    fallback = browser.new_page(java_script_enabled=False, viewport={'width': 390, 'height': 900})
    response = fallback.goto(BASE + '/ko/', wait_until='domcontentloaded', timeout=20000)
    assert response.status == 200
    assert fallback.locator('#projects-heading').inner_text() == '프로젝트와 서비스'
    assert fallback.locator('.project-showcase-link').count() == 7
    assert fallback.locator('.post-item-title a').count() == 100
    fallback.get_by_text('이전 글 더 보기', exact=True).click()
    assert fallback.locator('details.older-posts-disclosure').evaluate('node => node.open') is True
    fallback.close()
    print('PASS static C232 Korean home with JavaScript disabled')
    # C116: one labeled native primary navigation landmark, no redundant
    # outer landmark. Check both locales and the original portfolio layout.
    for viewport in (390, 1440):
        for route, language in (('/', 'en'),
                                ('/koreaves-bird-evidence-atlas/', 'ko'),
                                ('/koreaves-bird-evidence-atlas-en/', 'en'),
                                ('/portfolio/', 'en')):
            page = browser.new_page(viewport={'width': viewport, 'height': 900})
            page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
            page.route('https://www.clarity.ms/**', lambda route: route.abort())
            response = page.goto(BASE + route, wait_until='domcontentloaded', timeout=20000)
            assert response.status == 200, (viewport, route)
            expected_name = '주 탐색' if language == 'ko' else 'Primary navigation'
            primary = page.get_by_role('navigation', name=expected_name, exact=True)
            assert primary.count() == 1, (viewport, route, 'missing/duplicate native primary landmark')
            assert primary.get_attribute('class') == 'menu'
            assert page.locator('.navbar').get_attribute('role') is None
            trigger = primary.locator('#menu-trigger')
            assert trigger.count() == 1
            assert trigger.get_attribute('aria-controls') == 'primary-navigation'
            assert trigger.get_attribute('aria-label') == (
                '탐색 메뉴 열기 또는 닫기' if language == 'ko' else 'Toggle navigation menu')
            assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2
            page.close()
            print('PASS first-party named native primary navigation',viewport,route)
    # C117: checked historical task entries in the original Sigub article
    # must have names bound to the actual source titles. Do not alter the
    # static completion state or the existing task list rendering.
    checklist_source = (ROOT / '_posts/pay-calculator-for-part-time-job'
                        / '2025-07-08-pay-calculator-for-part-time-job.md').read_text(encoding='utf-8')
    source_titles = re.findall(
        r'(?m)^\s+- \[x\] \{: aria-label="완료: ([^\"]+)" \}\*\*',
        checklist_source)
    assert len(source_titles) == 14 and len(set(source_titles)) == 14
    for viewport in (390, 1440):
        page = browser.new_page(viewport={'width': viewport, 'height': 900})
        page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        page.route('https://www.clarity.ms/**', lambda route: route.abort())
        response = page.goto(BASE + '/pay-calculator-for-part-time-job/',
                             wait_until='domcontentloaded', timeout=20000)
        assert response.status == 200
        controls = page.locator('input.task-list-item-checkbox')
        assert controls.count() == 14
        for title in source_titles:
            name = '완료: ' + title
            control = page.get_by_role('checkbox', name=name, exact=True)
            assert control.count() == 1, (viewport, 'missing/duplicate accessible source title', name)
            assert control.is_checked() and control.is_disabled(), (viewport, name)
        assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2
        page.close()
        print('PASS original source-bound checklist accessible names', viewport, len(source_titles))
    # C115: the existing post-nav component must be genuinely reachable on
    # standard first-party posts without changing locale or widening mobile.
    for viewport in (390, 1440):
        for route, language in (('/calendar-sharing-via-URL/', 'ko'),
                                ('/koreaves-bird-evidence-atlas-en/', 'en')):
            page = browser.new_page(viewport={'width': viewport, 'height': 900})
            page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
            page.route('https://www.clarity.ms/**', lambda route: route.abort())
            response = page.goto(BASE + route, wait_until='domcontentloaded', timeout=20000)
            assert response.status == 200, (viewport, route, 'source post missing')
            assert page.locator('html').get_attribute('lang') == language
            nav = page.locator('nav.post-nav')
            assert nav.count() == 1, (viewport, route, 'original post navigation not wired')
            assert nav.get_attribute('aria-label') == ('이전 글과 다음 글' if language == 'ko'
                                                        else 'Previous and next articles')
            anchors = nav.locator('a.post-nav-item')
            assert 1 <= anchors.count() <= 2
            for link in anchors.all():
                href = link.get_attribute('href')
                assert href.startswith('/') and href.endswith('/') and href != route
                assert link.get_attribute('lang') == language
                link.scroll_into_view_if_needed()
                bounds = link.bounding_box()
                assert bounds and bounds['height'] >= 30 and bounds['width'] >= 120
                assert bounds['x'] >= -2 and bounds['x'] + bounds['width'] <= viewport + 2
            assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2
            if viewport == 390:
                first = anchors.first
                target = first.get_attribute('href')
                first.click()
                page.wait_for_url('**' + target)
                assert page.locator('html').get_attribute('lang') == language
                assert page.locator('nav.post-nav a.post-nav-item').count() >= 1
            page.close()
            print('PASS first-party same-language chronological post navigation',viewport,route)
    # Both original-source archive languages must be reachable from the actual
    # homepage. This uses local pages only; analytics/network calls are blocked.
    for viewport in (390, 768, 1440):
        page = browser.new_page(viewport={'width': viewport, 'height': 900})
        page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        page.route('https://www.clarity.ms/**', lambda route: route.abort())
        response = page.goto(BASE+'/', wait_until='domcontentloaded', timeout=20000)
        assert response.status == 200, (viewport, 'original homepage missing')
        links = page.locator('.project-showcase-proof-link[data-recognition-locale]')
        assert links.count() == 2, (viewport, 'bilingual archive entry missing')
        assert [a.get_attribute('href') for a in links.all()] == [
            '/portfolio/recognition/', '/portfolio/recognition/ko/'
        ]
        assert page.locator('.project-showcase-link').count() == 7
        for link in links.all():
            link.scroll_into_view_if_needed()
            rect = link.bounding_box()
            assert rect and rect['width'] > 40 and rect['height'] >= 40
            assert rect['x'] >= 0 and rect['x']+rect['width'] <= viewport+2, (
                viewport, 'archive link outside mobile viewport', rect)
        assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2, (
            viewport, 'homepage archive navigation widened screen')
        if viewport == 390:
            ko = page.locator('.project-showcase-proof-link[data-recognition-locale="ko"]')
            assert ko.get_attribute('hreflang') == 'ko'
            ko.click()
            page.wait_for_url('**/portfolio/recognition/ko/')
            assert page.locator('html').get_attribute('lang') == 'ko'
            assert page.locator('#folio-records .folio-evidence-item').count() == len(EVIDENCE)
        print('PASS homepage bilingual source-backed archive navigation',viewport)
        page.close()
    # Real Chrome keyboard bypass regression for the portfolio-only layout.
    # This runs against the built local site, never a visitor or public profile.
    for viewport in (390, 768, 1440):
        for route in ('/portfolio/', '/portfolio/recognition/'):
            page = browser.new_page(viewport={'width': viewport, 'height': 900})
            page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
            page.route('https://www.clarity.ms/**', lambda route: route.abort())
            response = page.goto(BASE + route, wait_until='domcontentloaded', timeout=20000)
            assert response.status == 200, (viewport, route, 'portfolio skip route unavailable')
            bypass = page.locator('.folio-skip-link')
            assert bypass.count() == 1, (viewport, route, 'skip link missing')
            assert bypass.get_attribute('href') == '#main-content'
            assert bypass.bounding_box()['y'] < 0, (viewport, route, 'skip link visible without focus')
            page.keyboard.press('Tab')
            assert bypass.evaluate('el => document.activeElement === el'), (
                viewport, route, 'skip link not first keyboard focus')
            bounds = bypass.bounding_box()
            assert bounds and bounds['y'] >= 0 and bounds['x'] >= 0, (
                viewport, route, 'focused skip link is off screen', bounds)
            page.keyboard.press('Enter')
            page.wait_for_function("document.activeElement?.id === 'main-content'", timeout=5000)
            assert page.evaluate("window.location.hash") == '#main-content', (
                viewport, route, 'skip link did not reach main target')
            page.close()
            print('PASS portfolio keyboard bypass', viewport, route)
    for viewport in (390, 768, 1440):
        for path in PAGES:
            page = browser.new_page(viewport={'width': viewport, 'height': 900})
            errors = []
            page.on('pageerror', lambda exc: errors.append(f'JS: {exc}'))
            response = page.goto(BASE + path, wait_until='domcontentloaded', timeout=20000)
            assert response.status == 200, (viewport, path, response.status)
            assert page.locator('main h1').count() == 1, (viewport, path, 'h1')
            info = page.evaluate('''() => ({
              docWidth: document.documentElement.scrollWidth,
              viewportWidth: window.innerWidth,
              ads: document.querySelectorAll('script[src*="pagead2.googlesyndication.com"], meta[name="google-adsense-account"], ins.adsbygoogle').length
            })''')
            assert info['docWidth'] <= viewport + 2, (viewport, path, 'overflow', info)
            assert (info['ads'] == 0) == path.startswith('/portfolio/'), (viewport, path, 'ads', info)
            # A public contact email is accessible without auto-sending a message.
            # Test the real rendered Liquid config, not a guessed root site.email.
            if path == '/portfolio/':
                contact = page.locator('.folio-hero .folio-contact-cta')
            elif path.startswith('/portfolio/') and path != '/portfolio/recognition/':
                contact = page.locator('.folio-project-page .folio-next .folio-contact-cta')
            else:
                contact = None
            if contact is not None:
                assert contact.count() == 1, (viewport, path, 'missing/duplicate contact')
                assert contact.get_attribute('href') == 'mailto:devtestudinidae@gmail.com', (viewport, path, 'wrong contact owner')
                assert contact.is_visible(), (viewport, path, 'contact not visible')
                box = contact.bounding_box()
                assert box and box['width'] >= 85, (viewport, path, 'contact too small', box)
                assert box['x'] >= -2 and box['x'] + box['width'] <= viewport + 2, (viewport, path, 'contact viewport overflow', box)
            records = page.locator('.folio-evidence-item')
            expected = expected_evidence_count(path)
            assert records.count() == expected, (viewport, path, 'evidence count', expected, records.count())
            if expected:
                for record in records.all():
                    coords = record.evaluate('''e => {
                      const b=(s)=>{const r=e.querySelector(s).getBoundingClientRect();return {left:r.left,top:r.top,right:r.right,bottom:r.bottom,width:r.width,height:r.height}};
                      return {row:e.getBoundingClientRect().height, before:getComputedStyle(e,'::before').content, label:b('.folio-evidence-kind'), main:b('.folio-evidence-main'), date:e.querySelector('.folio-evidence-date')?b('.folio-evidence-date'):null};
                    }''')
                    assert coords['before'] in ('none','normal'), (viewport, path, 'spurious CSS counter', coords)
                    assert coords['main']['width'] >= 180, (viewport, path, 'collapsed evidence text', coords)
                    assert coords['row'] < (290 if viewport == 390 else 180), (viewport, path, 'excessive row height', coords)
                    if viewport >= 681:
                        assert coords['main']['left'] > coords['label']['right'], (viewport, path, 'type/content overlap', coords)
                        assert coords['main']['left'] - coords['label']['right'] <= 70 + (170 if viewport >= 1020 else 142), (viewport, path, 'phantom grid column', coords)
                        if coords['date']:
                            assert coords['date']['left'] > coords['main']['left'], (viewport, path, 'date wrong grid column', coords)
                            assert abs(coords['date']['top'] - coords['main']['top']) < 22, (viewport, path, 'date wrong row', coords)
                    else:
                        assert coords['label']['bottom'] <= coords['main']['top'], (viewport, path, 'mobile metadata overlap', coords)
                        if coords['date']:
                            if record.locator('.folio-evidence-date-verified').count():
                                assert coords['date']['bottom'] <= coords['main']['top'], (viewport, path, 'mobile checked-date row', coords)
                                assert coords['date']['left'] > coords['label']['right'], (viewport, path, 'mobile checked-date category overlap', coords)
                            else:
                                assert coords['date']['top'] >= coords['main']['bottom'], (viewport, path, 'mobile publication-date row', coords)
            if path == '/portfolio/':
                # In a screen-reader links list, five bare "Read case study"
                # labels hide their distinct destinations. Keep the original
                # visible copy and href, but expose the project name in the
                # accessible name on every responsive layout.
                cards = page.locator('.folio-project-card')
                assert cards.count() == 5, (viewport, 'portfolio card count')
                names, targets = [], []
                for card in cards.all():
                    name = card.locator('h3 a').inner_text().replace('↗', '').strip()
                    link = card.locator('a.folio-project-detail')
                    assert link.count() == 1, (viewport, name, 'case link missing')
                    accessible = f'Read {name} case study'
                    assert link.get_attribute('aria-label') == accessible, (
                        viewport, name, 'case link does not name project')
                    assert page.get_by_role('link', name=accessible, exact=True).count() == 1, (
                        viewport, name, 'case link accessible name mismatch')
                    assert re.sub(r'\s+', ' ', link.inner_text()).strip() == 'Read case study →', (
                        viewport, name, 'visual CTA text changed')
                    href = card.locator('h3 a').get_attribute('href')
                    assert link.get_attribute('href') == href, (viewport, name, 'destination changed')
                    assert link.is_visible(), (viewport, name, 'original CTA hidden')
                    names.append(accessible)
                    targets.append(href)
                assert len(set(names)) == len(set(targets)) == 5, (viewport, 'duplicate destination/name')
                assert page.get_by_role('link', name='Read case study', exact=True).count() == 0
                print('PASS original portfolio distinct accessible case links', viewport)
                measured=page.locator('#measured-search')
                assert measured.count()==1, (viewport,'first-party Search Console result panel missing')
                assert measured.locator('.folio-search-tally strong').inner_text().strip()=='300'
                assert '3,601 impressions' in measured.locator('.folio-search-tally p').inner_text()
                rows=measured.locator('.folio-search-ranking dl>div')
                assert rows.count()==3
                assert [x.strip() for x in rows.locator('dd').all_inner_texts()]==[
                    '120 clicks','88 clicks','73 clicks']
                assert [x.get_attribute('href') for x in rows.locator('dt a').all()]==[
                    '/scratchLottery/','/epson-waste-ink-pad-reset-without-key/','/richChecker/']
                assert measured.locator('a[href="/independent-tools-google-search-results-en/"]').count()==1
                assert measured.locator('a[href="/independent-tools-google-search-results-ko/"]').count()==1
                bounds=measured.bounding_box()
                assert bounds and bounds['width']>250 and bounds['x']>=-2 and bounds['x']+bounds['width']<=viewport+2, (viewport,'search proof overflow',bounds)
                # The homepage keeps authored publications first, then a selected
                # third-party feature and exactly two verified resource listings.
                home_rows = page.locator('.folio-evidence-item').evaluate_all(
                    '(items) => items.map(item => ({id:item.dataset.evidenceId,type:item.dataset.evidenceType}))')
                publication_count = sum(item['type'] == 'publication' for item in EVIDENCE)
                assert [item['type'] for item in home_rows] == (
                    ['publication'] * publication_count
                    + ['coverage'] * len(FEATURED_HOME_COVERAGE)
                    + ['listing'] * len(FEATURED_HOME_LISTINGS)
                ), (viewport, 'homepage evidence types', home_rows)
                assert tuple(item['id'] for item in home_rows if item['type'] == 'coverage') == (
                    FEATURED_HOME_COVERAGE
                ), (viewport, 'homepage source-bound feature ID', home_rows)
                assert tuple(item['id'] for item in home_rows if item['type'] == 'listing') == (
                    FEATURED_HOME_LISTINGS
                ), (viewport, 'homepage source-bound listing IDs', home_rows)
                # Synthetic selections only. Prevent real navigation and network measurement.
                tracked = page.evaluate("""() => {
                  const cards = Array.from(document.querySelectorAll('.folio-writing-card'));
                  const contextual = document.querySelector('.folio-section-end a[data-case-id]');
                  if (!contextual) throw new Error('Missing the source-backed contextual case link');
                  const calls = [];
                  const priorGtag = window.gtag;
                  const priorDoNotTrack = window.doNotTrack;
                  window.doNotTrack = '0';
                  window.gtag = function() { calls.push(Array.from(arguments)); };
                  cards.forEach(function(link) {
                    link.addEventListener('click', e => e.preventDefault(), {once:true});
                    link.click();
                  });
                  contextual.addEventListener('click', e => e.preventDefault(), {once:true});
                  contextual.click();
                  const collected = calls.slice();
                  // Both link types must honor Do Not Track, including the new context link.
                  window.doNotTrack = '1';
                  contextual.addEventListener('click', e => e.preventDefault(), {once:true});
                  contextual.click();
                  cards[0].addEventListener('click', e => e.preventDefault(), {once:true});
                  cards[0].click();
                  const countAfterDnt = calls.length;
                  // No gtag should remain a valid browsing configuration.
                  window.doNotTrack = '0';
                  window.gtag = undefined;
                  contextual.addEventListener('click', e => e.preventDefault(), {once:true});
                  contextual.click();
                  cards[0].addEventListener('click', e => e.preventDefault(), {once:true});
                  cards[0].click();
                  window.gtag = priorGtag;
                  window.doNotTrack = priorDoNotTrack;
                  return {
                    ids: cards.map(e => e.dataset.caseId),
                    hrefs: cards.map(e => e.getAttribute('href')),
                    contextId: contextual.dataset.caseId,
                    contextHref: contextual.getAttribute('href'),
                    emitted: collected,
                    countAfterDnt: countAfterDnt,
                    totalCount: calls.length
                  };
                }""")
                ids = [
                    'space_atlas_eusci_essay',
                    'koreaves_published_contributions',
                    'koreaves_resource_lists',
                    'spoonie_privacy_cache_transition',
                    'freshexpire_source_first_public',
                    'utf8_caption_integrity',
                    'jekyll_dnt_analytics_loader',
                    'playwright_runner_chrome_ci',
                ]
                assert tracked['ids'] == ids, (viewport, 'portfolio case IDs', tracked)
                expected_hrefs = [
                    '/space-atlas-eusci-diagrams-en/',
                    '/koreaves-published-contributions-en/',
                    '/koreaves-external-resources-en/',
                    '/spoonie-privacy-cache-transition-en/',
                    '/freshexpire-source-first-food-lookup-en/',
                    '/utf8-caption-hash-is-not-text-quality-en/',
                    '/jekyll-dnt-analytics-compress-regression-en/',
                    '/playwright-github-actions-runner-chrome-en/',
                ]
                assert tracked['hrefs'] == expected_hrefs, (viewport, 'portfolio case links', tracked)
                assert len(set(tracked['ids'])) == len(ids), (viewport, 'duplicate case ID')
                assert tracked['contextId'] == 'jekyll_eu_consent_revocation', (viewport, 'contextual ID', tracked)
                assert tracked['contextHref'] == '/jekyll-eu-consent-revocation-en/', (viewport, 'contextual target', tracked)
                assert len(tracked['emitted']) == 9, (viewport, 'case events count', tracked)
                assert tracked['emitted'] == [
                    ['event', 'select_content', {
                        'content_type': 'portfolio_case_study', 'item_id': item_id
                    }] for item_id in ids + ['jekyll_eu_consent_revocation']
                ], (viewport, 'case and contextual source IDs', tracked)
                assert tracked['countAfterDnt'] == 9, (viewport, 'DNT guard failed', tracked)
                assert tracked['totalCount'] == 9, (viewport, 'gtag unavailable guard failed', tracked)
            if path == '/portfolio/space-atlas/':
                # Exercise the original source URL in Chrome, without navigation
                # or an actual GA4 provider request.
                outbound = page.evaluate("""() => {
                  const expected = 'https://spaceatlasedu.org/earth/seasons/?utm_source=saramjh_portfolio&utm_medium=referral&utm_campaign=space_atlas_earth_seasons';
                  const link = [...document.querySelectorAll('.folio-project-article a[href]')]
                    .find(a => a.getAttribute('href') === expected);
                  if (!link) throw new Error('Original UTM source is missing');
                  const priorGtag = window.gtag;
                  const priorDnt = window.doNotTrack;
                  const calls = [];
                  window.doNotTrack = '0';
                  window.gtag = function(){ calls.push(Array.from(arguments)); };
                  function safeClick(){
                    link.addEventListener('click', e => e.preventDefault(), {once:true});
                    link.click();
                  }
                  safeClick();
                  const enabled = calls.slice();
                  window.doNotTrack = '1';
                  safeClick();
                  const afterDnt = calls.length;
                  window.doNotTrack = '0';
                  window.gtag = undefined;
                  safeClick();
                  const afterMissingGA4 = calls.length;
                  window.gtag = priorGtag;
                  window.doNotTrack = priorDnt;
                  return {href:link.getAttribute('href'),enabled,afterDnt,afterMissingGA4};
                }""")
                assert outbound['enabled'] == [['event', 'portfolio_space_atlas_click', {
                    'content_type': 'portfolio_outbound_project',
                    'item_id': 'space_atlas_earth_seasons'
                }]], (viewport, 'original Space Atlas source outbound event', outbound)
                assert outbound['afterDnt'] == 1, (viewport, 'outbound DNT leakage', outbound)
                assert outbound['afterMissingGA4'] == 1, (viewport, 'outbound missing GA4 guard', outbound)
            if path == '/portfolio/recognition/':
                # New c432 bilingual developer-note links reuse the existing GA4
                # event route; every test click stays inside this page.
                case_event = page.evaluate("""() => {
                  const item = document.querySelector('.folio-evidence-item[data-evidence-id="birds-photo-10000"]');
                  const sourceLink = item.querySelector('.folio-evidence-main h3 a');
                  const ko = item.querySelector('.folio-evidence-context a[data-case-lang="ko"]');
                  const en = item.querySelector('.folio-evidence-context a[data-case-lang="en"]');
                  if (!sourceLink || !ko || !en) throw new Error('Missing source-bound bilingual evidence links');
                  const calls = [];
                  const oldGtag = window.gtag;
                  const oldDnt = window.doNotTrack;
                  window.doNotTrack = '0';
                  window.gtag = function(){ calls.push(Array.from(arguments)); };
                  function safeClick(link) {
                    link.addEventListener('click', event => event.preventDefault(), {once:true});
                    link.click();
                  }
                  safeClick(sourceLink); safeClick(ko); safeClick(en);
                  const enabledCalls = calls.slice();
                  window.doNotTrack = '1';
                  safeClick(ko); safeClick(en);
                  const afterDnt = calls.length;
                  window.doNotTrack = '0';
                  window.gtag = undefined;
                  safeClick(ko); safeClick(en);
                  const afterMissingGA4 = calls.length;
                  window.gtag = oldGtag;
                  window.doNotTrack = oldDnt;
                  return {enabledCalls,afterDnt,afterMissingGA4,hrefs:[ko.getAttribute('href'),en.getAttribute('href')]};
                }""")
                assert case_event['enabledCalls'] == [
                    ['event', 'select_content', {
                        'content_type': 'portfolio_external_evidence',
                        'item_id': 'birds-photo-10000'
                    }],
                    ['event', 'select_content', {
                        'content_type': 'portfolio_evidence_case',
                        'item_id': 'birds-photo-10000:ko'
                    }],
                    ['event', 'select_content', {
                        'content_type': 'portfolio_evidence_case',
                        'item_id': 'birds-photo-10000:en'
                    }]
                ], (viewport, 'source and case selection events', case_event)
                assert case_event['afterDnt'] == 3, (viewport, 'case DNT failed', case_event)
                assert case_event['afterMissingGA4'] == 3, (viewport, 'case missing GA4 guard failed', case_event)
                assert case_event['hrefs'] == [
                    '/koreaves-published-contributions-ko/',
                    '/koreaves-published-contributions-en/'
                ], (viewport, 'source-bounded case hrefs', case_event)
                # Original source-selection / archive filtering contract remains.
                # Synthetic click: verify an event without opening a real external tab.
                evidence_event = page.evaluate("""() => {
                  const item = document.querySelector('.folio-evidence-item');
                  const link = item.querySelector('.folio-evidence-main h3 a');
                  const calls = [];
                  const prior = window.gtag;
                  window.gtag = function() { calls.push(Array.from(arguments)); };
                  link.addEventListener('click', function(e) { e.preventDefault(); }, {once: true});
                  link.click();
                  window.gtag = prior;
                  return {id: item.dataset.evidenceId, href: link.href, target: link.target, calls: calls};
                }""")
                assert evidence_event['id'] in {item['id'] for item in EVIDENCE}, (viewport, 'unknown evidence ID')
                assert evidence_event['target'] == '_blank', (viewport, 'external navigation contract')
                assert len(evidence_event['calls']) == 1, (viewport, 'GA4 event not emitted once')
                assert evidence_event['calls'][0] == ['event', 'select_content', {
                    'content_type': 'portfolio_external_evidence',
                    'item_id': evidence_event['id']
                }], (viewport, 'event lacks exact source ID')
                assert page.locator('.folio-evidence-item:visible').count() == len(EVIDENCE)
                page.locator('[data-filter="coverage"]').click()
                assert page.url.endswith('/portfolio/recognition/#coverage')
                assert page.locator('.folio-evidence-item:visible').count() == sum(item['type'] == 'coverage' for item in EVIDENCE)
                page.locator('[data-filter="publication"]').click()
                pub_count = sum(item['type'] == 'publication' for item in EVIDENCE)
                assert page.url.endswith('/portfolio/recognition/#publication')
                assert page.locator('.folio-evidence-item:visible').count() == pub_count
                page.locator('[data-filter="collaboration"]').click()
                assert page.url.endswith('/portfolio/recognition/#collaboration')
                assert page.locator('.folio-evidence-item:visible').count() == 0
                assert page.locator('#folio-filter-empty').is_visible()
                # A shared URL and browser history must restore the same view.
                page.go_back()
                page.wait_for_function("document.querySelector('[data-filter=publication]').getAttribute('aria-pressed') === 'true'")
                assert page.url.endswith('/portfolio/recognition/#publication')
                assert page.locator('.folio-evidence-item:visible').count() == pub_count
                page.goto(BASE + '/portfolio/recognition/#listing', wait_until='domcontentloaded')
                page.wait_for_function("document.querySelector('[data-filter=listing]').getAttribute('aria-pressed') === 'true'")
                assert page.locator('.folio-evidence-item:visible').count() == sum(item['type'] == 'listing' for item in EVIDENCE)
                # A real browser must distinguish the selected filter from
                # an inactive or merely hovered filter at every viewport.
                state = page.evaluate("""() => {
                    const button = type => document.querySelector('.folio-filter[data-filter="' + type + '"]');
                    const css = element => {
                        const s = getComputedStyle(element);
                        return {background:s.backgroundColor, color:s.color, border:s.borderTopColor,
                                pressed:element.getAttribute('aria-pressed')};
                    };
                    return {listing:css(button('listing')), all:css(button('all'))};
                }""")
                assert state['listing'] == {
                    'background': 'rgb(179, 199, 255)',
                    'color': 'rgb(16, 26, 54)',
                    'border': 'rgb(179, 199, 255)',
                    'pressed': 'true'
                }, (viewport, 'selected listing contrast', state)
                assert state['all']['pressed'] == 'false', (viewport, 'inactive all state', state)
                assert state['all']['background'] != state['listing']['background'], (
                    viewport, 'inactive filter falsely highlighted', state)
                page.locator('[data-filter="all"]').click()
                assert page.url.endswith('/portfolio/recognition/#all')
                assert page.locator('.folio-evidence-item:visible').count() == len(EVIDENCE)
                # Derive counts from the same confirmed source ledger used to
                # render each row; adding a verified entry changes no UI contract.
                koreaves_count = sum(x['project'] == 'koreaves' for x in EVIDENCE)
                koreaves_listings = sum(x['project'] == 'koreaves' and x['type'] == 'listing' for x in EVIDENCE)
                assert koreaves_count >= 19 and koreaves_listings >= 11
                # Original source types and projects intersect without altering evidence links.
                page.locator('[data-project-filter="koreaves"]').click()
                assert page.url.endswith('/portfolio/recognition/#project-koreaves')
                assert page.locator('.folio-evidence-item:visible').count() == koreaves_count
                page.locator('[data-filter="listing"]').click()
                assert page.url.endswith('/portfolio/recognition/#project-koreaves--listing')
                assert page.locator('.folio-evidence-item:visible').count() == koreaves_listings
                assert page.locator('[data-project-filter="koreaves"]').get_attribute('aria-pressed') == 'true'
                page.go_back()
                page.wait_for_function("document.querySelector('[data-filter=all]').getAttribute('aria-pressed') === 'true'")
                assert page.locator('.folio-evidence-item:visible').count() == koreaves_count
                page.locator('[data-project-filter="all"]').click()
                assert page.url.endswith('/portfolio/recognition/#all')
                assert page.locator('.folio-evidence-item:visible').count() == len(EVIDENCE)
                page.locator('.folio-evidence-list').scroll_into_view_if_needed()
                page.screenshot(path=f'/tmp/folio-evidence-fixed-{viewport}.png')
                # Each source must have a stable archive fragment that is
                # directly shareable without changing source or GA4 semantics.
                links = page.locator('.folio-evidence-item').evaluate_all("""items => items.map(row => {
                    const link = row.querySelector('.folio-evidence-permalink');
                    return {id:row.id,source:row.dataset.evidenceId,
                      href:link?.getAttribute('href'),label:link?.getAttribute('aria-label')};
                })""")
                assert len(links) == len(EVIDENCE), (viewport, 'permalink count', links)
                assert len({row['id'] for row in links}) == len(EVIDENCE), (viewport, 'permalink IDs')
                for row in links:
                    assert row['id'] == 'evidence-' + row['source'], (viewport, 'wrong source-bound ID', row)
                    assert row['href'] == '/portfolio/recognition/#' + row['id'], (viewport, 'wrong canonical target', row)
                    assert row['label'] and row['source'], (viewport, 'no accessible permalink label', row)
                anchor = 'evidence-greenus-koreaves-community-tool'
                page.goto(BASE + '/portfolio/recognition/#' + anchor, wait_until='load')
                page.wait_for_function("document.getElementById('evidence-greenus-koreaves-community-tool') !== null")
                target = page.locator('#' + anchor)
                assert target.is_visible(), (viewport, 'deep-linked GREENUS row hidden')
                assert page.locator('.folio-evidence-item:visible').count() == len(EVIDENCE), (
                    viewport, 'evidence fragment incorrectly activated category filter')
                assert page.locator('[data-filter="all"]').get_attribute('aria-pressed') == 'true', (
                    viewport, 'fragment must not change original filter state')
                bounds = target.bounding_box()
                assert bounds and bounds['y'] < 900 and bounds['y'] + bounds['height'] > 0, (
                    viewport, 'record fragment did not bring target into view', bounds)
            if errors:
                # Distinguish malformed Jekyll inline source from a fetched
                # script error before modifying the original site again.
                inline_errors = page.evaluate('''() => [...document.scripts]
                  .filter(el => !el.src && (!el.type || el.type === 'text/javascript'))
                  .map((el, i) => {
                    try { new Function(el.textContent); return null; }
                    catch (e) { return {index:i,reason:String(e),
                      first:el.textContent.slice(0,100),
                      last:el.textContent.slice(-100)}; }
                  }).filter(Boolean)''')
                raise AssertionError((viewport,path,errors,inline_errors))
            print('PASS',viewport,path)
            page.close()
    # Root-portfolio analytics must respect an explicit browser Do Not Track signal.
    # No real analytics network calls or production clicks are made by this check.
    for dnt in ('1', '0'):
        context = browser.new_context()
        init = """(() => {
          const dnt = '__DNT__';
          Object.defineProperty(navigator, 'doNotTrack', {configurable:true, get: () => dnt});
          window.doNotTrack = dnt;
          window.requestIdleCallback = (callback) => {
            callback({didTimeout:false,timeRemaining:() => 50});
            return 1;
          };
        })();""".replace('__DNT__', dnt)
        context.add_init_script(init)
        page = context.new_page()
        page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        page.route('https://www.clarity.ms/**', lambda route: route.abort())
        response = page.goto(BASE + '/portfolio/', wait_until='domcontentloaded', timeout=20000)
        assert response.status == 200, ('DNT browser setup', dnt)
        info = page.evaluate("""() => ({
          dnt: navigator.doNotTrack,
          ga: document.querySelectorAll('script[data-blog-ga]').length,
          clarity: document.querySelectorAll('script[data-blog-clarity]').length,
          hasGtag: typeof window.gtag === 'function'
        })""")
        assert info['dnt'] == dnt, ('DNT browser signal', info)
        assert info['ga'] == (0 if dnt == '1' else 1), ('GA loader DNT contract', info)
        assert info['clarity'] == (0 if dnt == '1' else 1), ('Clarity DNT contract', info)
        assert info['hasGtag'] == (dnt == '0'), ('gtag DNT contract', info)
        print('PASS root analytics DNT', dnt, info)
        context.close()
    # Same original CI Chrome instance checks the author-owned bilingual
    # probability story. The 390px art must remain legible as a real,
    # separately composed 390x780 source, not a scaled 1200px diagram.
    for viewport in (390, 768, 1440):
        ctx = browser.new_context(viewport={'width': viewport, 'height': 900})
        ctx.add_init_script("""() => {
            Object.defineProperty(navigator, 'doNotTrack', {
                configurable: true, get: () => '1'
            });
            window.doNotTrack = '1';
        }""")
        ctx.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        ctx.route('https://www.clarity.ms/**', lambda route: route.abort())
        page = ctx.new_page()
        route = '/scratch-lottery-simulation-ko/'
        resp = page.goto(BASE + route, wait_until='load', timeout=20000)
        assert resp.status == 200, (viewport, route, resp.status)
        geom = page.evaluate("""() => {
            const figure = document.querySelector('figure');
            const source = figure?.querySelector('picture source');
            const img = figure?.querySelector('picture img');
            if (!source || !img) throw new Error('Missing responsive original probability diagram');
            return {
                pageWidth: document.documentElement.scrollWidth,
                imageSrc: img.currentSrc,
                naturalWidth: img.naturalWidth,
                naturalHeight: img.naturalHeight,
                renderedWidth: img.getBoundingClientRect().width,
                sourceMedia: source.getAttribute('media'),
                headline: document.body.innerText.includes('연속으로 실패하면'),
                eventCount: document.body.innerText.includes('4,773')
            };
        }""")
        expect_name = 'independent-draws-mobile.svg' if viewport <= 560 else 'independent-draws.svg'
        expect_size = (390, 780) if viewport <= 560 else (1200, 630)
        assert geom['imageSrc'].endswith(expect_name), (viewport, 'wrong image source', geom)
        assert (geom['naturalWidth'], geom['naturalHeight']) == expect_size, (
            viewport, 'original SVG not decoded', geom)
        assert geom['renderedWidth'] <= viewport, (viewport, 'image horizontal overflow', geom)
        assert geom['pageWidth'] <= viewport + 2, (viewport, 'document horizontal overflow', geom)
        assert geom['sourceMedia'] == '(max-width: 560px)', (viewport, 'wrong mobile source', geom)
        assert geom['headline'] and geom['eventCount'], (viewport, 'live reader facts missing', geom)
        print('PASS ScratchLottery KO responsive original illustration', viewport, geom['imageSrc'])
        ctx.close()
    # Search the built JSON through the existing archive UI; this is an
    # on-site navigation check, not a search-engine indexing claim.
    for viewport in (390, 1440):
        page = browser.new_page(viewport={'width': viewport, 'height': 900})
        page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        page.route('https://www.clarity.ms/**', lambda route: route.abort())
        response = page.goto(BASE + '/archive/', wait_until='domcontentloaded', timeout=20000)
        assert response.status == 200, (viewport, 'archive search response')
        # The old minified search capped all results at ten before sorting.
        # Broad queries used to bury original evidence behind blog articles.
        for query, expected_evidence in [('KoreAves', 13), ('Spoonie', 4), ('Space Atlas', 9)]:
            page.locator('#search-input').fill(query)
            evidence = page.locator('#evidence-search-results a')
            page.wait_for_function(
                "expected => document.querySelectorAll('#evidence-search-results a').length >= expected",
                arg=expected_evidence,
                timeout=10000)
            assert evidence.count() >= expected_evidence, (
                viewport, query, 'verified achievements still hidden by ten-article limit')
            articles = page.locator('#search-results a')
            assert 0 < articles.count() <= 10, (viewport, query, 'article result cap changed')
            assert page.locator('#search-evidence-section').is_visible(), (
                viewport, query, 'evidence group hidden')
            assert page.locator('#search-article-section').is_visible(), (
                viewport, query, 'article group hidden')
            width = page.evaluate('document.documentElement.scrollWidth')
            assert width <= viewport + 2, (viewport, query, 'horizontal overflow', width)
        # Readers must reach older article matches without losing all confirmed
        # external evidence or replacing the intentionally compact first page.
        page.locator('#search-input').fill('Spoonie')
        articles = page.locator('#search-results a')
        more = page.locator('#search-more-articles')
        assert articles.count() == 10, (viewport, 'initial article count')
        assert more.is_visible(), (viewport, 'additional matching articles unavailable')
        assert page.locator('#evidence-search-results a').count() == 4
        prior = articles.count()
        for _ in range(20):
            if not more.is_visible():
                break
            more.click()
            assert articles.count() > prior, (viewport, 'show more did not reveal entries')
            prior = articles.count()
        assert not more.is_visible(), (viewport, 'article results not exhaustible')
        assert prior > 10, (viewport, 'search still hides older matching articles')
        assert 'of ' + str(prior) in page.locator('#search-result-status').inner_text()
        assert page.locator('#evidence-search-results a').count() == 4
        assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2
        # Reload must not erase a reader's search or their already expanded
        # article results. The query is retained in this entry, not the URL.
        assert '?q=' not in page.url, (viewport, 'archive query leaked into URL')
        page.reload(wait_until='domcontentloaded', timeout=20000)
        page.wait_for_function(
            "expected => document.querySelectorAll('#search-results a').length === expected",
            arg=prior, timeout=10000)
        assert page.locator('#search-input').input_value() == 'Spoonie', (
            viewport, 'archive search lost after reload')
        assert page.locator('#evidence-search-results a').count() == 4, (
            viewport, 'original evidence missing after reload')
        assert page.url.endswith('/archive/'), (viewport, 'archive query leaked into URL')
        page.locator('#search-input').fill('KoreAves')
        assert 0 < articles.count() <= 10, (viewport, 'query did not reset article count')
        # Jekyll HTML-escapes apostrophes and ampersands in its JSON source.
        # The visible title is decoded; the searchable corpus must be as well.
        for query, original_url in (
            ("Spoonie's", '/spoonie-search-discovery-en/'),
            ("NCASE's", '/space-atlas-ncase-programs-en/'),
            ('Spoonie 사이트맵 XML 오류: 이미지 URL의 &를 수정한 이유',
             '/spoonie-sitemap-xml-image-escaping-ko/'),
        ):
            page.locator('#search-input').fill(query)
            target = page.locator(f'#search-results a[href="{original_url}"]')
            target.wait_for(state='visible', timeout=10000)
            assert target.count() == 1, (
                viewport, query, 'original HTML-escaped title missing from archive search')
            assert page.locator('#search-article-section').is_visible()
        page.locator('#search-input').fill('GREENUS')
        direct = page.locator('#evidence-search-results a[href="/portfolio/recognition/#evidence-greenus-koreaves-community-tool"]')
        direct.wait_for(state='visible', timeout=10000)
        assert direct.count() == 1, (viewport, 'duplicate GREENUS search result')
        direct.click()
        page.wait_for_url('**/portfolio/recognition/#evidence-greenus-koreaves-community-tool')
        item = page.locator('#evidence-greenus-koreaves-community-tool')
        assert item.is_visible(), (viewport, 'GREENUS result target not visible')
        assert page.locator('[data-filter="all"]').get_attribute('aria-pressed') == 'true', (
            viewport, 'external evidence fragment accidentally changed category')
        print('PASS verified external evidence search and direct link', viewport)
        page.close()
    # Source-bound EDS Book notebook figures are native responsive art.
    # An actual browser must choose the 390px illustration rather than
    # downscaling the 1152px desktop grid and hiding its source caveat.
    for viewport in (390, 1440):
        context = browser.new_context(viewport={'width': viewport, 'height': 900})
        context.add_init_script("""() => {
          Object.defineProperty(navigator, 'doNotTrack', {configurable:true,get:()=>'1'});
          window.doNotTrack='1';
        }""")
        context.route('https://www.googletagmanager.com/**',lambda route:route.abort())
        context.route('https://www.clarity.ms/**',lambda route:route.abort())
        page=context.new_page()
        for lang in ('ko','en'):
            route='/eds-book-bird-occurrence-notebook-preparation-'+lang+'/'
            resp=page.goto(BASE+route,wait_until='load',timeout=20000)
            assert resp.status==200,(viewport,lang,'source article unavailable')
            img=page.locator('picture img[src*="/eds-notebook-grid-20261115/"]')
            assert img.count()==1,(viewport,lang,'wrong image count')
            img.scroll_into_view_if_needed()
            img.evaluate('img => img.decode()')
            state=img.evaluate('img=>({current:img.currentSrc,naturalWidth:img.naturalWidth,naturalHeight:img.naturalHeight,renderedWidth:img.getBoundingClientRect().width,alt:img.alt,pageWidth:document.documentElement.scrollWidth})')
            assert state['naturalWidth']==(390 if viewport==390 else 1152),(viewport,lang,'wrong responsive source',state)
            assert state['naturalHeight']==(1000 if viewport==390 else 680),(viewport,lang,'wrong image height',state)
            assert state['renderedWidth']<=viewport,(viewport,lang,'image overflow',state)
            assert state['pageWidth']<=viewport+2,(viewport,lang,'document overflow',state)
            assert state['alt'] and ('50' in state['alt']), (viewport,lang,'missing source-grounded alt',state)
            print('PASS EDS source-bound responsive image',viewport,lang)
        context.close()
    # Editorially curated context: the EDS Book post should lead the reader
    # to relevant bird-data sources, not unrelated posts sharing 'Python'.
    expected_eds_related = {
        'en': ['/koreaves-bird-evidence-atlas-en/',
               '/koreaves-unsustainable-bird-map-en/',
               '/koreaves-external-resources-en/'],
        'ko': ['/koreaves-bird-evidence-atlas/',
               '/koreaves-unsustainable-bird-map-ko/',
               '/koreaves-external-resources-ko/'],
    }
    for viewport in (390, 1440):
        page = browser.new_page(viewport={'width': viewport, 'height': 900})
        page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        page.route('https://www.clarity.ms/**', lambda route: route.abort())
        for lang, expected in expected_eds_related.items():
            url = '/eds-book-bird-occurrence-notebook-preparation-'+lang+'/'
            response = page.goto(BASE+url,wait_until='domcontentloaded',timeout=20000)
            assert response.status == 200, (viewport,lang,'EDS article unavailable')
            related = page.locator('.related-posts a')
            observed = related.evaluate_all('els => els.map(a => new URL(a.href).pathname)')
            assert observed == expected, (viewport,lang,'off-topic or wrong-language reading path',observed)
            assert page.evaluate('document.documentElement.scrollWidth') <= viewport+2, (
                viewport,lang,'related links cause horizontal overflow')
            for item in related.all():
                assert item.inner_text().strip(),(viewport,lang,'empty source title')
            print('PASS source-curated EDS related reading',viewport,lang,observed)
        page.close()
    # Mobile keyboard focus must stay within the overlay on both site layouts:
    # normal pages have .wrapper; portfolio pages use .folio plus .folio-footer.
    for viewport in (390, 768):
        for route in ('/', '/portfolio/'):
            page = browser.new_page(viewport={'width': viewport, 'height': 900})
            page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
            page.route('https://www.clarity.ms/**', lambda route: route.abort())
            response = page.goto(BASE+route, wait_until='domcontentloaded', timeout=20000)
            assert response.status == 200, (viewport, route, 'mobile nav unavailable')
            toggle = page.locator('#menu-trigger')
            toggle.check(force=True)
            assert toggle.is_checked()
            assert toggle.get_attribute('aria-expanded') == 'true'
            assert page.locator('#primary-navigation').is_visible()
            regions = 'body > .wrapper, body > .folio, body > .folio-footer, body > .folio-skip-link, body > .site-skip-link'
            assert page.evaluate(
                'sel => {const areas=[...document.querySelectorAll(sel)];return areas.length>0&&areas.every(node=>node.inert)}',
                regions), (viewport,route,'background still focusable')
            for _ in range(12):
                page.keyboard.press('Tab')
                assert not page.evaluate(
                    'document.activeElement?.closest(".wrapper, .folio, .folio-footer") !== null'), (
                        viewport,route,'focus behind full-screen nav')
            page.keyboard.press('Escape')
            assert not toggle.is_checked(), (viewport,route,'Escape did not close')
            assert toggle.get_attribute('aria-expanded') == 'false'
            assert page.evaluate(
                'sel => [...document.querySelectorAll(sel)].every(node=>!node.inert)',
                regions), (viewport,route,'background focus not restored')
            assert toggle.evaluate('node => document.activeElement === node'), (
                viewport,route,'focus did not return to toggle')
            toggle.check(force=True)
            page.set_viewport_size({'width': 1024, 'height': 900})
            # CSS media-query change events can arrive after the resize call.
            # Wait for the actual transition, not one synchronous tick.
            page.wait_for_function('''() => {
                const toggle = document.querySelector('#menu-trigger');
                const areas = document.querySelectorAll(
                    'body > .wrapper, body > .folio, body > .folio-footer, body > .folio-skip-link, body > .site-skip-link');
                return !window.matchMedia('(max-width: 768px)').matches &&
                    !toggle.checked && toggle.getAttribute('aria-expanded') === 'false' &&
                    [...areas].every(node => !node.inert);
            }''', timeout=5000)
            assert not toggle.is_checked(), (viewport,route,'desktop resize left overlay open')
            assert page.evaluate(
                'sel => [...document.querySelectorAll(sel)].every(node=>!node.inert)',
                regions), (viewport,route,'desktop resize stranded inert page')
            print('PASS mobile menu focus isolation, Escape and resize',viewport,route)
            page.close()
    # With 500+ tag choices, readers should find the intended topic without
    # losing original direct fragments or the complete article groups.
    for viewport in (390, 1440):
        page = browser.new_page(viewport={'width': viewport, 'height': 900})
        errors = []
        page.on('pageerror', lambda exc: errors.append(str(exc)))
        page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        page.route('https://www.clarity.ms/**', lambda route: route.abort())
        response = page.goto(BASE+'/tags/', wait_until='domcontentloaded', timeout=20000)
        assert response.status == 200, (viewport, 'topic index unavailable')
        panel = page.locator('#tag-topic-filter')
        assert panel.is_visible(), (viewport, 'topic search not enhanced')
        links = page.locator('#tag-topic-links .tag-item')
        original = links.count()
        assert original > 500, (viewport, 'unexpected source tag count', original)
        articles = page.locator('.post-item')
        article_count = articles.count()
        assert article_count > 900, (viewport, 'source articles removed', article_count)
        assert page.locator('#tag-topic-status').inner_text() == f'24 of {original - 1} topics shown'
        assert page.locator('#tag-topic-links .tag-item:visible').count() == 25
        assert page.locator('#tag-topic-expand-links').is_visible()
        search = page.locator('#tag-topic-query')
        search.fill('koreaves')
        found = page.locator('#tag-topic-links .tag-item:visible')
        assert 0 < found.count() < original, (viewport,'topic filtering ineffective')
        names = found.all_inner_texts()
        assert all('koreaves' in name.casefold() for name in names), (viewport,'wrong topics visible',names)
        assert page.locator('#tag-topic-status').inner_text() == (
            f'{found.count()} of {original - 1} topics')
        # Searching 579 topics must not be lost to refresh; no URL query is added.
        before_count = found.count()
        page.reload(wait_until='domcontentloaded', timeout=20000)
        search = page.locator('#tag-topic-query')
        assert search.input_value() == 'koreaves', (viewport, 'topic query lost on reload')
        found = page.locator('#tag-topic-links .tag-item:visible')
        assert found.count() == before_count
        assert page.locator('#tag-topic-status').inner_text() == (
            f'{before_count} of {original - 1} topics')
        assert page.url.endswith('/tags/'), (viewport, 'topic query leaked to URL', page.url)
        first_href = found.first.get_attribute('href')
        assert first_href.startswith('#')
        assert page.evaluate(
            'href => Boolean(document.getElementById(decodeURIComponent(href.slice(1))))',
            first_href), (viewport,'existing tag fragment target missing',first_href)
        # Native #tag navigation has a NEW history entry; preserve the same
        # filtered search across its refresh and restore the previous entry.
        found.first.click()
        assert page.url.endswith(first_href), (viewport, 'tag deep link broken', page.url)
        page.reload(wait_until='domcontentloaded', timeout=20000)
        search = page.locator('#tag-topic-query')
        assert search.input_value() == 'koreaves', (viewport, 'tag hash refresh dropped filter')
        assert page.locator('#tag-topic-links .tag-item:visible').count() == before_count
        page.go_back(wait_until='domcontentloaded')
        assert page.url.endswith('/tags/'), (viewport, 'tag Back target changed', page.url)
        assert search.input_value() == 'koreaves', (viewport, 'tag Back lost previous filter')
        search.fill('no-topic-matches-c727-2026')
        assert page.locator('#tag-topic-links .tag-item:visible').count() == 0
        assert page.locator('#tag-topic-status').inner_text() == f'0 of {original - 1} topics'
        search.fill('')
        assert page.locator('#tag-topic-links .tag-item:visible').count() == original
        assert articles.count() == article_count, (viewport,'tag search removed source articles')
        assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2
        assert not errors, (viewport,'topic search JS exceptions',errors)
        print('PASS topic finder and all original anchors',viewport,original,article_count)
        page.close()
    # The project images must stay inside their grid cards even below 360px.
    # A 150px minimum height previously widened 280/320px links beyond the card.
    for viewport in (280, 320, 360):
        page = browser.new_page(viewport={'width': viewport, 'height': 900})
        response = page.goto(BASE+'/portfolio/', wait_until='domcontentloaded', timeout=20000)
        assert response.status == 200, (viewport, 'project portfolio unavailable')
        links = page.locator('.folio-project-card a.folio-project-image')
        assert links.count() >= 5, (viewport, 'project cards missing')
        for link in links.all():
            geometry = link.evaluate("""a => {
              const image = a.getBoundingClientRect();
              const card = a.closest('.folio-project-card').getBoundingClientRect();
              return {right:image.right, cardRight:card.right, left:image.left,
                      width:image.width, height:image.height};
            }""")
            assert geometry['right'] <= geometry['cardRight'] + 1, (
                viewport, 'thumbnail extends beyond project card', geometry)
            assert geometry['width'] >= 180 and geometry['height'] >= 140, (
                viewport, 'thumbnail lost its useful click area', geometry)
            link.scroll_into_view_if_needed()
            target = link.evaluate("""a => {
              const r=a.getBoundingClientRect();
              const el=document.elementFromPoint(Math.min(innerWidth-25,r.right-8),
                  r.top + r.height/2);
              return el===a || a.contains(el);
            }""")
            assert target, (viewport, 'thumbnail link clipped or blocked')
        print('PASS project thumbnail bounds and hit targets', viewport, links.count())
        page.close()
    # No JavaScript: the original complete tag navigation must remain usable.
    nojs = browser.new_context(viewport={'width': 390, 'height': 900},
                              java_script_enabled=False)
    page = nojs.new_page()
    response = page.goto(BASE+'/tags/', wait_until='domcontentloaded', timeout=20000)
    assert response.status == 200
    assert page.locator('#tag-topic-filter').is_hidden()
    assert page.locator('#tag-topic-links .tag-item:visible').count() > 500
    page.close()
    nojs.close()
    # Korean archive uses the same original source links and evidence IDs.
    # Run only against the built local preview with ephemeral headless Chrome.
    for viewport in (390, 768, 1440):
        page = browser.new_page(viewport={'width': viewport, 'height': 900})
        page.route('https://www.googletagmanager.com/**', lambda route: route.abort())
        page.route('https://www.clarity.ms/**', lambda route: route.abort())
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        response = page.goto(BASE + '/portfolio/recognition/ko/', wait_until='load', timeout=20000)
        assert response.status == 200, (viewport, 'Korean recognition route not rendered')
        assert page.locator('html').get_attribute('lang') == 'ko'
        assert page.locator('link[rel="canonical"]').get_attribute('href') == (
            'https://saramjh.github.io/portfolio/recognition/ko/')
        assert page.locator('link[rel="alternate"][hreflang="en"]').get_attribute('href') == (
            'https://saramjh.github.io/portfolio/recognition/')
        assert page.locator('link[rel="alternate"][hreflang="ko"]').get_attribute('href') == (
            'https://saramjh.github.io/portfolio/recognition/ko/')
        rows = page.locator('#folio-records .folio-evidence-item')
        assert rows.count() == len(EVIDENCE), (viewport, 'Korean records missing')
        source_ids = rows.evaluate_all(
            '(nodes) => nodes.map(n => n.dataset.evidenceId)')
        assert set(source_ids) == {r['id'] for r in EVIDENCE}, (viewport, 'source IDs differ')
        assert page.locator('.folio-evidence-permalink').count() == len(EVIDENCE)
        assert all((page.locator('.folio-evidence-permalink').nth(i).get_attribute('href')
                    == '/portfolio/recognition/ko/#evidence-' + source_ids[i])
                   for i in range(len(EVIDENCE))), (viewport, 'Korean share links incorrect')
        assert page.locator('#folio-filter-count').inner_text() == f'출처 확인 기록 {len(EVIDENCE)}건 표시'
        page.locator('.folio-filter[data-filter="citation"]').click()
        assert page.url.endswith('/portfolio/recognition/ko/#citation')
        citation = page.locator('#folio-records .folio-evidence-item:visible')
        assert citation.count() == 1, (viewport, 'source citation filter must show one real record')
        assert citation.first.get_attribute('data-evidence-id') == 'daily-korea-suncheon-koreaves-citation'
        assert citation.first.locator('.folio-evidence-main h3 a').first.get_attribute('href') == (
            'https://dailykorea.net/en/travel/suncheon-bay-first-birdwatching/')
        assert page.locator('#folio-filter-count').inner_text() == '출처 확인 기록 1건 표시'
        page.locator('.folio-filter[data-filter="listing"]').click()
        assert page.locator('#folio-filter-count').inner_text() == f'출처 확인 기록 {sum(row["type"] == "listing" for row in EVIDENCE)}건 표시'
        assert page.locator('#folio-records .folio-evidence-item:visible').count() == sum(row['type'] == 'listing' for row in EVIDENCE)
        assert page.url.endswith('/portfolio/recognition/ko/#listing')
        page.locator('.folio-filter[data-filter="coverage"]').click()
        assert page.locator('#folio-filter-count').inner_text() == '출처 확인 기록 2건 표시'
        page.locator('.folio-filter[data-filter="collaboration"]').click()
        assert page.locator('#folio-records .folio-evidence-item:visible').count() == 0
        assert page.locator('#folio-filter-empty').is_visible()
        page.locator('.folio-filter[data-filter="all"]').click()
        assert page.locator('#folio-records .folio-evidence-item:visible').count() == len(EVIDENCE)
        # The owner-managed Disquiet product profile is a fourth Spoonie
        # source, distinct from the original Disquiet developer article.
        spoonie_records = sum(row['project'] == 'spoonie' for row in EVIDENCE)
        spoonie_listings = sum(
            row['project'] == 'spoonie' and row['type'] == 'listing'
            for row in EVIDENCE)
        page.locator('.folio-project-filter[data-project-filter="spoonie"]').click()
        assert page.url.endswith('/portfolio/recognition/ko/#project-spoonie')
        assert page.locator('#folio-records .folio-evidence-item:visible').count() == spoonie_records
        page.locator('.folio-filter[data-filter="listing"]').click()
        assert page.locator('#folio-filter-count').inner_text() == (
            f'출처 확인 기록 {spoonie_listings}건 표시')
        assert page.locator('#evidence-disquiet-spoonie-product-profile').is_visible()
        assert page.url.endswith('/portfolio/recognition/ko/#project-spoonie--listing')
        page.locator('.folio-project-filter[data-project-filter="all"]').click()
        assert page.url.endswith('/portfolio/recognition/ko/#listing')
        assert page.locator('#folio-records .folio-evidence-item:visible').count() == sum(row['type'] == 'listing' for row in EVIDENCE)
        page.locator('.folio-filter[data-filter="all"]').click()
        assert page.locator('#folio-records .folio-evidence-item:visible').count() == len(EVIDENCE)
        assert page.evaluate('document.documentElement.scrollWidth') <= viewport + 2, (
            viewport, 'Korean mobile horizontal overflow')
        assert not errors, (viewport, 'Korean archive JavaScript errors', errors)
        if viewport == 390:
            korean_sources = rows.evaluate_all("""(nodes) => nodes.map(n =>
                [n.dataset.evidenceId, n.querySelector('.folio-evidence-main h3 a').getAttribute('href')])""")
            english = browser.new_page(viewport={'width': 390, 'height': 900})
            english.route('https://www.googletagmanager.com/**', lambda route: route.abort())
            resp = english.goto(BASE + '/portfolio/recognition/', wait_until='load', timeout=20000)
            assert resp.status == 200
            english_sources = english.locator('#folio-records .folio-evidence-item').evaluate_all("""(nodes) => nodes.map(n =>
                [n.dataset.evidenceId, n.querySelector('.folio-evidence-main h3 a').getAttribute('href')])""")
            assert english_sources == korean_sources, 'Korean archive source URLs must equal English'
            english.close()
            # A visitor choosing a project and record kind must not lose that
            # exact source set when switching the original bilingual archive.
            page.locator('.folio-project-filter[data-project-filter="spoonie"]').click()
            page.locator('.folio-filter[data-filter="listing"]').click()
            switch = page.locator('#folio-recognition-locale-switch')
            assert switch.get_attribute('href') == (
                '/portfolio/recognition/#project-spoonie--listing')
            switch.click()
            page.wait_for_url('**/portfolio/recognition/#project-spoonie--listing')
            assert page.locator('html').get_attribute('lang') == 'en'
            assert page.locator('#folio-records .folio-evidence-item:visible').count() == spoonie_listings
            assert page.locator('#evidence-disquiet-spoonie-product-profile').is_visible()
            assert page.locator('#folio-recognition-locale-switch').get_attribute('href') == (
                '/portfolio/recognition/ko/#project-spoonie--listing')
            page.locator('#folio-recognition-locale-switch').click()
            page.wait_for_url('**/portfolio/recognition/ko/#project-spoonie--listing')
            assert page.locator('html').get_attribute('lang') == 'ko'
            assert page.locator('#folio-records .folio-evidence-item:visible').count() == spoonie_listings
            assert page.locator('#evidence-disquiet-spoonie-product-profile').is_visible()
        print('PASS Korean recognition source, locale, filter, mobile', viewport)
        page.close()
    browser.close()
print('PASS all browser geometry checks')
