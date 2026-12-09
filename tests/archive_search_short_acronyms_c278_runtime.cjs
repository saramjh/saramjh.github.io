'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const script = fs.readFileSync(path.join(root, 'assets/js/archive-search.js'), 'utf8');
function element(type) {
  return {
    type, value: '', hidden: false, textContent: '', children: [], listeners: {},
    appendChild(node) { this.children.push(...(node.type === 'fragment' ? node.children : [node])); },
    replaceChildren(...nodes) { this.children = nodes.flatMap(node => node.type === 'fragment' ? node.children : [node]); },
    addEventListener(type, callback) { this.listeners[type] = callback; },
    setAttribute() {}
  };
}
const ids = [
  'search-input', 'search-result-status', 'search-evidence-section',
  'search-project-section', 'search-article-section', 'evidence-search-results',
  'project-search-results', 'search-results', 'search-more-articles',
  'archive-browse-section', 'archive-static-projects'
];
const nodes = Object.fromEntries(ids.map(id => [id, element(id)]));
const document = {
  getElementById: id => nodes[id] || null,
  createElement: element,
  createDocumentFragment: () => element('fragment')
};
const index = [
  {title: 'MacBook External Monitor Flickering Fix', tags: 'MacBook Air External Monitor', url: '/macbook-external-monitor-flickering-solution/'},
  {title: 'Aiming at better battery life', tags: 'aim', url: '/aim-battery/'},
  {title: 'AI coding guide', tags: 'AI coding', url: '/ai-guide/'},
  {title: 'AI코딩 활용', tags: 'AI코딩', url: '/ai-korean/'},
  {title: 'AI와 협업', tags: 'AI와', url: '/ai-and-korean/'},
  {title: 'API reference', tags: 'API connector', url: '/api-reference/'},
  {title: 'API로 작업', tags: 'API로', url: '/api-korean/'},
  {title: 'API-powered client', tags: 'API-powered', url: '/api-client/'},
  {title: 'Apiculture for beginners', tags: 'apiculture', url: '/bee-guide/'}
];
vm.runInNewContext(script, {
  document,
  navigator: {language:'en-US'},
  fetch:async() => ({ok:true,json:async()=>index})
}, {timeout:1000});
const titles = () => nodes['search-results'].children.map(x => x.children[0].textContent);
const query = (text) => {
  nodes['search-input'].value = text;
  nodes['search-input'].listeners.input();
  return titles();
};
(async()=>{
  await new Promise(resolve => setImmediate(resolve));
  const ai = query('AI');
  assert(ai.includes('AI coding guide'));
  assert(ai.includes('AI코딩 활용'));
  assert(ai.includes('AI와 협업'));
  assert(!ai.includes('MacBook External Monitor Flickering Fix'), 'AI should not match Air');
  assert(!ai.includes('Aiming at better battery life'), 'AI should not match Aim');
  const api = query('API');
  assert(api.includes('API reference'));
  assert(api.includes('API로 작업'));
  assert(api.includes('API-powered client'));
  assert(!api.includes('Apiculture for beginners'), 'API should not match Apiculture');
  const ap = query('ap');
  assert(ap.includes('API reference'), 'partial typing ap should retain API lookup');
  assert(ap.includes('Apiculture for beginners'), 'non-acronym short prefix still behaves as before');
  assert.equal(nodes['archive-browse-section'].hidden, true);
  assert.equal(nodes['project-search-results'].children.length, 0);
  assert.equal(nodes['evidence-search-results'].children.length, 0);
  query('');
  assert.equal(nodes['archive-browse-section'].hidden, false);
  console.log('PASS C278 original archive AI/API Latin boundary, Korean compounding, prefix typing and fallback');
})().catch(e => {console.error(e);process.exitCode = 1;});
