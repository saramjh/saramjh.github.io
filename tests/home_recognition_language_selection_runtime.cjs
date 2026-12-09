'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const source=fs.readFileSync(path.resolve(__dirname,'../assets/js/home-recognition-selection.js'),'utf8');
function setup({dnt='0',ga=true,route='/',invalidLink=false,invalidArchiveLink=false}={}){
  const calls=[];
  const elements=[
    {locale:'en',href:'/portfolio/recognition/'},
    {locale:'ko',href:'/portfolio/recognition/ko/'},
    {locale:'ko',href:'/portfolio/recognition/invalid/'},
    {locale:'fr',href:'/portfolio/recognition/fr/'}
  ].map(attrs=>({
    attrs,handlers:{},
    getAttribute(name){
      return name==='data-recognition-locale'?this.attrs.locale:name==='href'?this.attrs.href:null;
    },
    addEventListener(name,callback){this.handlers[name]=callback;}
  }));
  const switchHref=route==='/ko/'?'/': '/ko/';
  const switchHreflang=route==='/ko/'?'en-US':'ko';
  const localeSwitch={
    handlers:{},
    attrs:{href:invalidLink?'/invalid/':switchHref,hreflang:switchHreflang},
    getAttribute(name){return this.attrs[name]??null;},
    addEventListener(name,callback){this.handlers[name]=callback;}
  };
  const archiveSearchLink={
    handlers:{},
    attrs:{href:invalidArchiveLink?'/not-the-archive/':(route==='/ko/'?'/ko/archive/':'/archive/')},
    getAttribute(name){return this.attrs[name]??null;},
    addEventListener(name,callback){this.handlers[name]=callback;}
  };
  const document={
    querySelectorAll(selector){
      assert.equal(selector,'.project-showcase-proof-link[data-recognition-locale]');
      return elements;
    },
    querySelector(selector){
      if(selector==='.home-archive-search a')return archiveSearchLink;
      assert.equal(selector,'.home-language-switch a');
      return localeSwitch;
    }
  };
  const window={
    location:{pathname:route},
    doNotTrack:'0',
    gtag:ga?(...args)=>calls.push(args):undefined
  };
  vm.runInNewContext(source,{window,document,navigator:{doNotTrack:dnt,msDoNotTrack:'0'},Array,Object},{timeout:1000});
  return {elements,calls,window,localeSwitch,archiveSearchLink};
}
{
  const s=setup();
  assert.equal(s.elements.filter(x=>x.handlers.click).length,2,'only exact owner archive links instrumented');
  assert.equal(s.calls.length,0,'loading the homepage cannot emit a click event');
  s.elements[0].handlers.click();
  s.elements[1].handlers.click();
  assert.deepEqual(JSON.parse(JSON.stringify(s.calls)),[['event','select_content',{content_type:'homepage_recognition_archive',item_id:'en'}],['event','select_content',{content_type:'homepage_recognition_archive',item_id:'ko'}]]);
  s.localeSwitch.handlers.click();
  assert.deepEqual(JSON.parse(JSON.stringify(s.calls[2])),['event','select_content',{content_type:'homepage_language_switch_en_to_ko',item_id:'en_to_ko'}]);
  assert.equal(typeof s.archiveSearchLink.handlers.click,'function');
  s.archiveSearchLink.handlers.click();
  assert.deepEqual(JSON.parse(JSON.stringify(s.calls[3])),['event','home_archive_search_select']);
}
{
  const s=setup({route:'/ko/'});
  assert.equal(s.calls.length,0,'Korean page initial load cannot emit selection');
  s.localeSwitch.handlers.click();
  assert.deepEqual(JSON.parse(JSON.stringify(s.calls)),[['event','select_content',{content_type:'homepage_language_switch_ko_to_en',item_id:'ko_to_en'}]]);
  s.archiveSearchLink.handlers.click();
  assert.deepEqual(JSON.parse(JSON.stringify(s.calls[1])),['event','home_archive_search_select']);
}
{
  const s=setup({dnt:'1'});
  s.elements[0].handlers.click();s.elements[1].handlers.click();
  s.localeSwitch.handlers.click();
  s.archiveSearchLink.handlers.click();
  assert.deepEqual(s.calls,[],'DNT must suppress archive and locale events');
}
{
  const s=setup({ga:false});
  s.elements[0].handlers.click();s.elements[1].handlers.click();
  s.localeSwitch.handlers.click();
  s.archiveSearchLink.handlers.click();
  assert.deepEqual(s.calls,[],'no GA4 must not cause tracking or failure');
}
{
  const s=setup();
  s.window.doNotTrack='1';
  s.elements[0].handlers.click();
  s.localeSwitch.handlers.click();
  s.archiveSearchLink.handlers.click();
  assert.deepEqual(s.calls,[],'browser window DNT guard');
}
{
  const s=setup({route:'/article-that-is-not-a-homepage/'});
  assert.equal(s.localeSwitch.handlers.click,undefined,'no locale tracking outside the exact two original home routes');
  assert.equal(s.archiveSearchLink.handlers.click,undefined,'no archive-search tracking outside original home routes');
}
{
  const s=setup({route:'/ko/',invalidLink:true});
  assert.equal(s.localeSwitch.handlers.click,undefined,'forged destination cannot be tracked');
}
{
  const s=setup({invalidArchiveLink:true});
  assert.equal(s.archiveSearchLink.handlers.click,undefined,'mismatched archive destination is never instrumented');
}
console.log('PASS exact first-party archives and two home-language switches, plus anonymous home archive-search selection: precise route, DNT, missing GA4 and no navigation interception');
