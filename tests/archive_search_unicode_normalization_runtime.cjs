'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.resolve(__dirname, '../assets/js/archive-search.js'), 'utf8');

function element(type) {
  return {type, hidden: true, value: '', textContent: '', title: '', href: '',
    children: [], listeners: {},
    appendChild(node) { this.children.push(...(node.type === 'fragment' ? node.children : [node])); },
    replaceChildren(...nodes) { this.children = nodes.flatMap(n => n.type === 'fragment' ? n.children : [n]); },
    addEventListener(name, fn) { this.listeners[name] = fn; }
  };
}
const ids = ['search-input', 'search-result-status', 'search-evidence-section',
  'search-article-section', 'evidence-search-results', 'search-results',
  'search-more-articles', 'archive-browse-section'];
const nodes = Object.fromEntries(ids.map(id => [id, element(id)]));
const document = {
  getElementById: id => nodes[id], createElement: element,
  createDocumentFragment: () => element('fragment')
};
const originalRows = [
  {title: 'Spoonie recipe guide', description: 'Recipes', tags: 'Spoonie', url: '/spoonie-recipe/'},
  {title: '스푸니 요리 기록', description: '한글 원문', tags: '요리', url: '/spoonie-korean/'},
  {title: 'Ｆｕｌｌｗｉｄｔｈ field guide', description: 'Source typography', tags: 'testing', url: '/unicode-width/'},
  {title: 'KoreAves taxonomy', description: 'Birds', tags: 'KoreAves', url: '/koreaves/'},
  {title: 'Browser Storage', description: 'State persistence', tags: 'Web', url: '/storage/'},
  {title: 'Regression coverage', description: 'Testing', tags: 'QA', url: '/coverage/'},
  {title: 'RAG retrieval notes', description: 'Original example', tags: 'RAG', url: '/rag/'},
  {title: 'AI coding notes', description: 'Developer guide', tags: 'AI', url: '/ai/'},
  {title: 'Email handling', description: 'Inbox management', tags: 'Mail', url: '/email/'},
  {title: 'Spoonie directory', description: 'Directory listing', tags: 'Spoonie',
    url: '/portfolio/recognition/#evidence-spoonie'}
];
vm.runInNewContext(source, {document,
  fetch: async () => ({ok: true, json: async () => originalRows})}, {timeout: 1000});
function links(id) { return nodes[id].children.map(n => n.children[0].href); }
function search(text) {
  nodes['search-input'].value = text;
  nodes['search-input'].listeners.input();
  return {articles: links('search-results'), evidence: links('evidence-search-results')};
}
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  const normal = search('Spoonie');
  assert.deepEqual(normal.articles, ['/spoonie-recipe/', '/spoonie-korean/']);
  assert.deepEqual(normal.evidence, ['/portfolio/recognition/#evidence-spoonie']);
  // Visually identical Unicode width and Hangul composition must share results.
  assert.deepEqual(search('Ｓｐｏｏｎｉｅ'), normal, 'fullwidth Latin query');
  assert.deepEqual(search('스푸니'.normalize('NFD')), normal, 'decomposed Hangul query');
  assert.deepEqual(search('Ｓｐｏｏｎｉｅ recipe').articles, ['/spoonie-recipe/'],
    'AND semantics preserved after normalization');
  assert.deepEqual(search('fullwidth').articles, ['/unicode-width/'],
    'index text must normalize as well as the query');
  assert.deepEqual(search('KoreAves').articles, ['/koreaves/'],
    'unrelated original project search remains isolated');
  assert.deepEqual(search('RAG').articles, ['/rag/'],
    'Acronym RAG must not match mid-word storage or coverage');
  assert.deepEqual(search('rag').articles, ['/rag/'],
    'Lowercase acronym has the same boundary semantics');
  assert.deepEqual(search('AI').articles, ['/ai/'],
    'Short token AI must not match the middle of email');
  assert.deepEqual(search('SPO').articles, ['/spoonie-recipe/'],
    'Short Latin prefix typing still finds original Spoonie articles');
  assert.equal(nodes['search-input'].value, 'SPO', 'visible field untouched');
  console.log('PASS Unicode NFKC search: fullwidth Latin, Hangul NFD, source normalization, AND and evidence isolation');
})().catch(error => { console.error(error); process.exitCode = 1; });
