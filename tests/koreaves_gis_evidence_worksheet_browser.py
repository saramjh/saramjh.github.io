"""Real Chrome: bilingual GIS source worksheet, safe print mirroring and mobile layout."""
import os
import sys
from playwright.sync_api import sync_playwright
BASE = sys.argv[1].rstrip('/') if len(sys.argv)>1 else 'http://127.0.0.1:4317'

with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,channel=os.environ.get('BLOG_TEST_BROWSER_CHANNEL') or None)
    for width in (390,1280):
        for lang in ('en','ko'):
            page=browser.new_page(viewport={'width':width,'height':840})
            page.add_init_script('window.print = () => {window.__printed = (window.__printed || 0) + 1;}')
            errors=[]
            page.on('pageerror',lambda error:errors.append(str(error)))
            url=BASE+'/koreaves-gis-evidence-worksheet-'+lang+'/'
            r=page.goto(url,wait_until='domcontentloaded',timeout=20000)
            assert r.status==200,(url,r.status)
            assert page.locator('html').get_attribute('lang')==lang
            assert page.locator('#worksheet-title').is_visible()
            assert page.locator('[data-evidence-worksheet]').count()==1
            assert page.locator('script[src*="adsbygoogle"]').count()==0
            assert page.locator('meta[name="google-adsense-account"]').count()==0
            assert page.locator('[data-evidence-worksheet]').get_attribute('data-worksheet-ready')=='true'
            assert page.locator('.worksheet-step').count()==4
            assert page.locator('.worksheet-field label').count()==10
            assert page.locator('.worksheet-print-value').count()==10
            assert page.locator('.worksheet-blank-lines').count()==10
            assert page.locator('[data-action="print-blank"]').is_visible()
            assert page.locator('a[href="https://koreaves.com/gis/"]').count()==1
            assert page.locator('a[href="https://koreaves.com/guide/"]').count()>=1
            assert page.locator('link[rel="alternate"][hreflang="'+('ko' if lang=='en' else 'en')+'"]').count()==1
            assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 2'),(width,lang,'horizontal overflow')
            name='붉은머리오목눈이' if lang=='ko' else 'Vinous-throated Parrotbill'
            page.locator('#species-name').fill(name)
            page.locator('#region-a').fill('Chungcheongnam-do')
            note='Verified record; details remain source-dependent.\nSecond line.'
            page.locator('#source-note').fill(note)
            page.locator('#record-source').fill('https://example.org/source?a=one&b=two')
            assert page.locator('[data-preview-for="species-name"]').text_content()==name
            assert page.locator('[data-preview-for="source-note"]').text_content()==note
            assert page.locator('[data-preview-for="record-source"]').text_content()=='https://example.org/source?a=one&b=two'
            page.locator('[data-action="print-blank"]').click()
            assert page.evaluate('window.__printed')==1
            assert page.locator('[data-evidence-worksheet]').get_attribute('data-print-mode')=='blank'
            page.emulate_media(media='print')
            assert page.locator('[data-preview-for="source-note"]').is_hidden()
            assert page.locator('.worksheet-blank-lines').first.is_visible()
            assert page.locator('.worksheet-blank-lines').nth(6).evaluate('el => parseFloat(getComputedStyle(el).minHeight)')>40
            assert page.locator('.worksheet-blank-lines').nth(7).evaluate('el => parseFloat(getComputedStyle(el).minHeight)')>100
            assert page.locator('#source-note').is_hidden()
            page.emulate_media(media='screen')
            page.evaluate('window.dispatchEvent(new Event("afterprint"))')
            assert page.locator('[data-evidence-worksheet]').get_attribute('data-print-mode') is None
            assert page.locator('#species-name').input_value()==name
            assert page.locator('#source-note').input_value()==note
            page.locator('[data-action="print"]').click()
            assert page.evaluate('window.__printed')==2
            page.emulate_media(media='print')
            assert page.locator('[data-preview-for="source-note"]').is_visible()
            assert not page.locator('#source-note').is_visible()
            assert page.locator('[data-preview-for="source-note"]').text_content()==note
            assert page.locator('[data-preview-for="species-name"]').text_content()==name
            assert page.locator('[data-preview-for="source-note"]').evaluate('el => getComputedStyle(el).whiteSpace')=='pre-wrap'
            page.emulate_media(media='screen')
            page.locator('[data-action="clear"]').click()
            assert page.locator('#species-name').input_value()==''
            assert page.locator('[data-preview-for="source-note"]').text_content()==('(미기록)' if lang=='ko' else '(not recorded)')
            assert not errors,(width,lang,errors)
            page.close()
    # JS-disabled readers can still fill and print native form controls.
    static_context=browser.new_context(viewport={'width':390,'height':840},java_script_enabled=False)
    static=static_context.new_page()
    static.goto(BASE+'/koreaves-gis-evidence-worksheet-en/',wait_until='domcontentloaded')
    assert static.locator('#species-name').is_visible()
    static.locator('#species-name').fill('Example bird')
    static.emulate_media(media='print')
    assert static.locator('#species-name').is_visible(), 'No-JS print must not erase entries'
    assert not static.locator('[data-preview-for="species-name"]').is_visible()
    static_context.close()
    browser.close()
print('PASS C191 Chrome 390/1280 EN/KO: distinct blank vs completed prints, handwriting spaces, preserved text, reset and no-JS fallback')
