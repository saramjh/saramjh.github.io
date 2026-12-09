'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync('assets/js/epson-model-route-select.js', 'utf8');
function fixture(lang,path) {
  const events=[];
  const modelByLang={ko:'#l3100l3156에서-리셋하려는-경우',en:'#if-your-printer-is-an-l3100-or-l3156'};
  const hashes=[modelByLang[lang]||modelByLang.en,'#epson-l3106-korea-service','#epson-l3106-historical-work','#unrelated'];
  const links=hashes.map(href=>({
    href,handler:null,
    getAttribute(k) {return k==='href'?this.href:null;},
    addEventListener(type,fn) {assert.equal(type,'click');this.handler=fn;},
    click() {let prevented=false;this.handler?.({preventDefault(){prevented=true;}});assert.equal(prevented,false);}
  }));
  const document={documentElement:{lang},querySelectorAll(s){assert.equal(s,'main nav.epson-reader-routes a[href^="#"]');return links;}};
  const navigator={doNotTrack:'0',msDoNotTrack:'0'};
  const window={location:{pathname:path},doNotTrack:'0',gtag(...args){events.push(args);}};
  vm.runInNewContext(source,{document,navigator,window},{timeout:1000});
  return {links,events,window,navigator};
}
for(const [lang,path] of [['ko','/epson-waste-ink-pad-reset-without-key/'],['en','/en-epson-waste-ink-pad-reset-without-key/']]) {
  const f=fixture(lang,path);
  assert.equal(f.events.length,0,'No synthetic impression');
  f.links.forEach(x=>x.click());
  assert.deepEqual(JSON.parse(JSON.stringify(f.events)),[
    ['event','epson_model_route_select',{route_id:'model_support_checks',article_lang:lang}],
    ['event','epson_model_route_select',{route_id:'official_service_guidance',article_lang:lang}],
    ['event','epson_model_route_select',{route_id:'l3106_work_record',article_lang:lang}]
  ]);
  assert.equal(f.links[3].handler,null,'Unknown fragment must not be tracked');
  for(const [, ,payload] of f.events) assert.equal(Object.keys(payload).sort().join(','),'article_lang,route_id');
  for(const [obj,key] of [[f.window,'doNotTrack'],[f.navigator,'doNotTrack'],[f.navigator,'msDoNotTrack']]) {
    obj[key]='1';f.links[0].click();assert.equal(f.events.length,3,'DNT must suppress');obj[key]='0';
  }
  f.window.gtag=undefined;f.links[0].click();assert.equal(f.events.length,3,'Absent GA must suppress');
  assert.equal(fixture(lang,'/different-page/').links.filter(x=>x.handler).length,0,'Must be exact route');
}
assert.equal(fixture('fr','/epson-waste-ink-pad-reset-without-key/').links.filter(x=>x.handler).length,0,'Must be original article locale');
console.log('PASS Epson model navigation: KO/EN, event-only, three fixed categories, DNT, absent GA, exact path and locale, no navigation intercept');
