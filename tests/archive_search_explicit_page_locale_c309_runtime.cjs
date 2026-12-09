'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const src=fs.readFileSync(path.join(__dirname,'../assets/js/archive-search.js'),'utf8');
function node(){
 return {value:'',textContent:'',hidden:false,attributes:{},children:[],listeners:{},
  setAttribute(key,val){this.attributes[key]=val;},
  addEventListener(key,fn){this.listeners[key]=fn;},
  replaceChildren(){this.children=[];}};
}
function setup(pageLanguage,browserLanguage){
 const ids=['search-input','search-result-status','search-evidence-section',
 'search-article-section','evidence-search-results','search-results',
 'search-more-articles','archive-browse-section','search-evidence-heading',
 'search-article-heading','search-project-heading','search-project-section',
 'project-search-results'];
 const elements=Object.fromEntries(ids.map(x=>[x,node()]));
 const document={
  documentElement:{lang:pageLanguage},
  getElementById(id){return elements[id]||null;},
  createElement(){return node();},
  createDocumentFragment(){return node();}
 };
 const fetch=async()=>({ok:true,json:async()=>[]});
 vm.runInNewContext(src,{document,navigator:{language:browserLanguage},fetch},{timeout:1000});
 return elements;
}
{
 const ko=setup('ko','en-US');
 assert.equal(ko['search-input'].placeholder,'프로젝트, 글, 외부 기록 검색');
 assert.equal(ko['search-input'].attributes.lang,'ko');
 assert.equal(ko['search-evidence-heading'].textContent,'확인된 외부 기록');
}
{
 const en=setup('en','ko-KR');
 assert.equal(en['search-input'].placeholder,undefined);
 assert.equal(en['search-input'].attributes.lang,undefined);
 assert.equal(en['search-evidence-heading'].textContent,'');
}
{
 const legacy=setup('', 'ko-KR');
 assert.equal(legacy['search-input'].placeholder,'프로젝트, 글, 외부 기록 검색');
}
console.log('PASS exact first-party archive language overrides browser, preserves legacy fallback');
