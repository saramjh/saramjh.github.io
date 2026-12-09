'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const {chromium} = require('playwright-core');

const root = path.resolve(process.argv[2] || '_site');
const mime = {'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8',
  '.css':'text/css; charset=utf-8','.png':'image/png','.svg':'image/svg+xml',
  '.jpg':'image/jpeg','.webp':'image/webp','.woff2':'font/woff2'};
const server=http.createServer((req,res)=>{
  try {
    const pathname=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
    const destination=path.resolve(root,'.'+(pathname.endsWith('/')?pathname+'index.html':pathname));
    if(!destination.startsWith(root+path.sep)) {res.writeHead(403).end();return;}
    const contents=fs.readFileSync(destination);
    res.writeHead(200,{'content-type':mime[path.extname(destination)]||'application/octet-stream'}).end(contents);
  } catch(err) {res.writeHead(404).end();}
});
const pages=[['ko','/epson-waste-ink-pad-reset-without-key/'],['en','/en-epson-waste-ink-pad-reset-without-key/']];
async function main() {
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const base='http://127.0.0.1:'+server.address().port;
  const browser=await chromium.launch({headless:true,
    ...(process.env.BLOG_TEST_BROWSER_EXECUTABLE?{executablePath:process.env.BLOG_TEST_BROWSER_EXECUTABLE}:{})});
  try {
    for(const [lang,uri] of pages) for(const width of [320,390,1440]) {
      const context=await browser.newContext({viewport:{width,height:900}});
      await context.route('**/*',route=>route.request().url().startsWith(base+'/')?route.continue():route.abort());
      await context.addInitScript(()=>{Object.defineProperty(navigator,'doNotTrack',{value:'0',configurable:true});});
      const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
      const response=await page.goto(base+uri,{waitUntil:'domcontentloaded',timeout:30000});
      assert.equal(response.status(),200);
      const result=await page.evaluate(()=>{
        const scriptCount=document.querySelectorAll('script[src="/assets/js/epson-model-route-select.js"]').length;
        const routes=[...document.querySelectorAll('main nav.epson-reader-routes a[href^="#"]')];
        const captured=[];const oldGtag=window.gtag,oldDnt=window.doNotTrack;
        window.gtag=(...args)=>captured.push(args);window.doNotTrack='0';
        routes.forEach(a=>{
          a.addEventListener('click',e=>e.preventDefault(),{once:true});
          a.dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true}));
        });
        const beforeDnt=captured.length;
        window.doNotTrack='1';
        routes[0].addEventListener('click',e=>e.preventDefault(),{once:true});
        routes[0].dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true}));
        window.gtag=oldGtag;window.doNotTrack=oldDnt;
        return {scriptCount,routeCount:routes.length,captured,beforeDnt,lang:document.documentElement.lang,
          overflow:document.documentElement.scrollWidth-innerWidth};
      });
      assert.equal(result.scriptCount,1,lang+' '+width+' script once');
      assert.equal(result.routeCount,3,lang+' '+width+' 3 routes');
      assert.equal(result.beforeDnt,3,lang+' '+width+' 3 actual click events');
      assert.equal(result.captured.length,3,lang+' '+width+' DNT must suppress');
      assert.deepEqual(result.captured,[
        ['event','epson_model_route_select',{route_id:'model_support_checks',article_lang:lang}],
        ['event','epson_model_route_select',{route_id:'official_service_guidance',article_lang:lang}],
        ['event','epson_model_route_select',{route_id:'l3106_work_record',article_lang:lang}]
      ],lang+' '+width+' payload mismatch');
      assert.equal(result.lang,lang);
      assert.ok(result.overflow<=2,lang+' '+width+' horizontal overflow '+result.overflow);
      assert.deepEqual(errors,[],lang+' '+width+' JS errors');
      await context.close();
      console.log('PASS local-built Epson',lang,width,'3 private route clicks, DNT, no overflow or page errors');
    }
    const page=await browser.newPage();await page.goto(base+'/tags/',{waitUntil:'domcontentloaded'});
    assert.equal(await page.locator('script[src="/assets/js/epson-model-route-select.js"]').count(),0,
      'Unrelated original pages must not load Epson event source');
    await page.close();
  } finally {await browser.close();}
}
main().then(()=>{server.close();console.log('PASS 6/6 bilingual browser scenarios + unrelated route isolation');})
.catch(err=>{server.close();console.error(err.stack);process.exitCode=1;});
