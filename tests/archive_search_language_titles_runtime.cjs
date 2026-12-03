'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.resolve(__dirname, '../assets/js/archive-search.js'), 'utf8');
function node(type) {
  return {type, hidden:true,value:'',textContent:'',href:'',title:'',children:[],listeners:{},
    appendChild(c){this.children.push(...(c.type==='fragment'?c.children:[c]));},
    replaceChildren(...cs){this.children=cs.flatMap(c=>c.type==='fragment'?c.children:[c]);},
    addEventListener(name,callback){this.listeners[name]=callback;}};
}
const ids=['search-input','search-result-status','search-evidence-section','search-article-section',
  'evidence-search-results','search-results','search-more-articles','archive-browse-section'];
const elements=Object.fromEntries(ids.map(id=>[id,node(id)]));
const document={getElementById:id=>elements[id],createElement:node,createDocumentFragment:()=>node('fragment')};
const rows=[
  {title:'새로운 관찰 방법',description:'KoreAves notes',tags:'birds',url:'/koreaves-note-ko/',lang:'ko'},
  {title:'New observation method',description:'KoreAves notes',tags:'birds',url:'/koreaves-note-en/',lang:'en'},
  {title:'External source record',description:'KoreAves notes',tags:'birds',url:'/portfolio/recognition/#evidence-a'}
];
vm.runInNewContext(source,{document,fetch:async()=>({ok:true,json:async()=>rows})},{timeout:1000});
(async()=>{
  await new Promise(resolve=>setImmediate(resolve));
  elements['search-input'].value='KoreAves';elements['search-input'].listeners.input();
  const articles=elements['search-results'].children.map(x=>x.children[0]);
  const evidence=elements['evidence-search-results'].children.map(x=>x.children[0]);
  assert.deepEqual(articles.map(x=>x.href),['/koreaves-note-ko/','/koreaves-note-en/']);
  assert.deepEqual(articles.map(x=>x.lang),['ko','en']);
  assert.equal(evidence.length,1);
  assert.equal(evidence[0].lang,undefined,'third-party evidence must not inherit a guessed language');
  assert.match(elements['search-result-status'].textContent,/Verified external records: 1. Articles: 2 of 2./);
  console.log('PASS bilingual dynamic titles preserve order, hrefs and evidence isolation');
})().catch(error=>{console.error(error);process.exitCode=1});
