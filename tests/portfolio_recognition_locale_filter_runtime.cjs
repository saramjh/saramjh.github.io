'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.join(__dirname,'..');
const src=fs.readFileSync(path.join(root,'assets/js/portfolio.js'),'utf8');
const htmlEN=fs.readFileSync(path.join(root,'portfolio/recognition/index.html'),'utf8');
const htmlKO=fs.readFileSync(path.join(root,'portfolio/recognition/ko/index.html'),'utf8');
for(const source of [htmlEN,htmlKO]){
  assert.match(source,/id="folio-recognition-locale-switch"/,
    'the original human-visible locale anchor must be addressable');
}
function setup(ko,hash){
  const events={};
  const mkButton=(name,value)=>{
    const attrs={};
    const b={dataset:{[name]:value},listeners:{},classList:{toggle(){}},
      setAttribute(n,v){attrs[n]=v;},addEventListener(n,fn){this.listeners[n]=fn;}};
    return b;
  };
  const categories=['all','publication','coverage','citation','listing','dataset_record','collaboration'].map(x=>mkButton('filter',x));
  const projects=['all','koreaves','space-atlas','spoonie','scratch-lottery'].map(x=>mkButton('projectFilter',x));
  const originalHref=ko?'/portfolio/recognition/':'/portfolio/recognition/ko/';
  const lang={attributes:{href:originalHref},getAttribute(n){return this.attributes[n];},
    setAttribute(n,v){this.attributes[n]=v;}};
  const entries=[{id:'evidence-greenus-koreaves-community-tool',dataset:{evidenceType:'publication',evidenceProject:'koreaves'},hidden:false},
    {id:'evidence-ncase-space-atlas-programs',dataset:{evidenceType:'listing',evidenceProject:'spoonie'},hidden:false}];
  const count={textContent:'',getAttribute(n){return n==='data-recognition-lang'&&ko?'ko':null;}};
  const empty={hidden:true};
  const doc={querySelectorAll(s){
    if(s==='.folio-filter')return categories;
    if(s==='.folio-project-filter')return projects;
    if(s==='#folio-records .folio-evidence-item')return entries;
    if(['.folio-contact-cta[href^="mailto:"]','.folio-project-page .folio-project-header .folio-primary-cta[href]',
      '.folio-evidence-item','.folio-project-page .folio-project-article a[href], .folio-project-page .folio-project-header .folio-text-cta[href]',
      '.folio-writing-card[data-case-id]'].includes(s))return [];
    throw Error('unexpected selector '+s);
  },getElementById(id){return {'folio-filter-count':count,'folio-filter-empty':empty,
    'folio-recognition-locale-switch':lang}[id]||null;}};
  const location={hash};const hist={pushState(_state,_title,h){location.hash=h;}};
  const win={location,history:hist,addEventListener(n,fn){events[n]=fn;}};
  vm.runInNewContext(src,{document:doc,window:win,navigator:{doNotTrack:'1'},Array},{timeout:1000});
  const click=(btn)=>btn.listeners.click();
  return {location,events,originalHref,lang,categories,projects,click};
}
for(const ko of [false,true]){
  const a=setup(ko,'#project-koreaves--publication');
  assert.equal(a.lang.getAttribute('href'),a.originalHref+'#project-koreaves--publication',
    'original locale switch must preserve chosen source/category');
  a.click(a.categories.find(b=>b.dataset.filter==='listing'));
  assert.equal(a.lang.getAttribute('href'),a.originalHref+'#project-koreaves--listing');
  a.click(a.projects.find(b=>b.dataset.projectFilter==='spoonie'));
  assert.equal(a.lang.getAttribute('href'),a.originalHref+'#project-spoonie--listing');
  a.location.hash='#citation';a.events.popstate();
  assert.equal(a.lang.getAttribute('href'),a.originalHref+'#citation','Back/Forward restore updates locale link');
  a.location.hash='#not-a-real-filter';a.events.hashchange();
  assert.equal(a.lang.getAttribute('href'),a.originalHref,'unknown hash cannot be propagated');
  const fresh=setup(ko,'');
  assert.equal(fresh.lang.getAttribute('href'),fresh.originalHref,'unfiltered no-JS locale route unchanged');
  fresh.click(fresh.projects.find(b=>b.dataset.projectFilter==='space-atlas'));
  assert.equal(fresh.lang.getAttribute('href'),fresh.originalHref+'#project-space-atlas');

  // A direct link to a verified source record must retain that exact record
  // when visitors switch between the independently published KO/EN archives.
  const exact=setup(ko,'#evidence-greenus-koreaves-community-tool');
  assert.equal(exact.lang.getAttribute('href'),exact.originalHref+'#evidence-greenus-koreaves-community-tool',
    'a direct record link must not drop context on locale switch');
  exact.location.hash='#evidence-ncase-space-atlas-programs';
  exact.events.hashchange();
  assert.equal(exact.lang.getAttribute('href'),exact.originalHref+'#evidence-ncase-space-atlas-programs',
    'hashchange to another known record must update locale link');
  exact.location.hash='#evidence-forged-unlisted-record';
  exact.events.hashchange();
  assert.equal(exact.lang.getAttribute('href'),exact.originalHref,
    'unknown record hashes must never be propagated across locale pages');
}
console.log('PASS both recognition languages preserve original category/project through locale links, history and unknown hash');
