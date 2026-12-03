'use strict';
// Isolated DOM contract for the existing first-party archive search.
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const source=fs.readFileSync(path.resolve(__dirname,'../assets/js/archive-search.js'),'utf8');
function element(type){
 return {type,hidden:true,value:'',textContent:'',href:'',title:'',children:[],listeners:{},
  appendChild(n){this.children.push(...(n.type==='fragment'?n.children:[n]));},
  replaceChildren(...nodes){this.children=nodes.flatMap(n=>n.type==='fragment'?n.children:[n]);},
  addEventListener(kind,callback){this.listeners[kind]=callback;}};
}
const nodes=Object.fromEntries(['search-input','search-result-status','search-evidence-section',
 'search-article-section','evidence-search-results','search-results','search-more-articles',
 'archive-browse-section'].map(id=>[id,element(id)]));
const document={getElementById:id=>nodes[id],createElement:element,createDocumentFragment:()=>element('fragment')};
const data=[
 {title:'Spoonie recipe author guide',description:'Original platform note',tags:'Spoonie',url:'/spoonie-author/'},
 {title:'Spoonie community polls',description:'Cook votes',tags:'Spoonie polls',url:'/spoonie-polls/'},
 {title:'\uC2A4\uD478\uB2C8 \uD050\uB808\uC774\uD130',description:'\uC6D0\uBCF8 \uC8FC\uC81C',tags:'\uD55C\uAD6D\uC5B4',url:'/spoonie-curator/'},
 {title:'KoreAves birds',description:'Bird taxonomy',tags:'KoreAves',url:'/koreaves/'},
 {title:'Spoonie external listing',description:'Platform listing',tags:'Spoonie',url:'/portfolio/recognition/#evidence-spoonie'}
];
vm.runInNewContext(source,{document,fetch:async()=>({ok:true,json:async()=>data})},{timeout:1000});
function links(id){return nodes[id].children.map(n=>n.children[0].href);}
(async()=>{
 await new Promise(resolve=>setImmediate(resolve));
 const input=nodes['search-input'];
 input.value='\uC2A4\uD478\uB2C8';input.listeners.input();
 assert.deepEqual(links('search-results'),['/spoonie-author/','/spoonie-polls/','/spoonie-curator/'],
  'Hangul Spoonie query matches English and Korean brand content');
 assert.deepEqual(links('evidence-search-results'),['/portfolio/recognition/#evidence-spoonie'],
  'original external evidence stays in its separate group');
 input.value='spoonie';input.listeners.input();
 assert.deepEqual(links('search-results'),['/spoonie-author/','/spoonie-polls/','/spoonie-curator/'],
  'English brand query includes Korean-only content');
 input.value='\uC2A4\uD478\uB2C8 author';input.listeners.input();
 assert.deepEqual(links('search-results'),['/spoonie-author/'], 'other terms still narrow results');
 input.value='\uC2A4\uD478\uB2CB';input.listeners.input();
 assert.deepEqual(links('search-results'),[], 'similar but non-alias word must not match');
 console.log('PASS Spoonie bidirectional brand alias, AND search, evidence isolation');
})().catch(e=>{console.error(e);process.exitCode=1;});
