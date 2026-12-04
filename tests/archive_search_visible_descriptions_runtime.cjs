'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const source = fs.readFileSync(path.join(__dirname, '../assets/js/archive-search.js'), 'utf8');
const css = fs.readFileSync(path.join(__dirname, '../_sass/klise/_layout.scss'), 'utf8');
function element(type) {
  return {type, hidden: true, value: '', textContent: '', title: '', lang: '',
    children: [], listeners: {},
    appendChild(child) { this.children.push(...(child.type === 'fragment' ? child.children : [child])); },
    replaceChildren(...children) {
      this.children = children.flatMap(child => child.type === 'fragment' ? child.children : [child]);
    },
    addEventListener(kind, callback) { this.listeners[kind] = callback; }
  };
}
const ids = ['search-input', 'search-result-status', 'search-evidence-section',
  'search-article-section', 'evidence-search-results', 'search-results',
  'search-more-articles', 'archive-browse-section'];
const elements = Object.fromEntries(ids.map(id => [id, element(id)]));
const document = {getElementById: id => elements[id], createElement: element,
  createDocumentFragment: () => element('fragment')};
const items = [
  {url: '/guide-ko/', title: 'AI 리뷰', lang: 'ko', description: '한국어 안내 <img src=x onerror=alert(1)> & 내용', tags: 'Impeccable'},
  {url: '/guide-en/', title: 'Review', lang: 'en', description: 'Original English detail', tags: 'Impeccable'},
  {url: '/portfolio/recognition/#evidence-source', title: 'External record', description: 'Verified source detail', tags: 'Impeccable'},
  {url: '/empty-summary/', title: 'Empty', description: '   ', tags: 'Impeccable'}
];
vm.runInNewContext(source, {document, fetch: async () => ({ok: true, json: async () => items})}, {timeout: 1000});
(async () => {
  await new Promise(resolve => setImmediate(resolve));
  const field = elements['search-input'];field.value = 'Impeccable';field.listeners.input();
  const articles = elements['search-results'].children;
  const evidence = elements['evidence-search-results'].children;
  assert.equal(articles.length, 3);
  assert.equal(evidence.length, 1);
  for (let i = 0; i < 2; i++) {
    const [link, summary] = articles[i].children;
    assert.equal(summary.type, 'p');
    assert.equal(summary.className, 'archive-result-description');
    assert.equal(summary.textContent, items[i].description);
    assert.equal(link.textContent, items[i].title, 'title remains clickable/accessible link text');
    assert.equal(link.title, items[i].description);
    assert.equal(link.lang, items[i].lang);
    assert.equal(summary.lang, items[i].lang);
  }
  assert.equal(articles[0].children[1].children.length, 0, 'source markup never parsed into DOM');
  assert.equal(articles[2].children.length, 1, 'missing description omits empty paragraph');
  assert.equal(evidence[0].children[1].textContent, items[2].description);
  assert.equal(evidence[0].children[1].lang, '', 'evidence locale must not be guessed');
  assert.match(css, /\.archive-result-description\s*\{/);
  assert.match(css, /-webkit-line-clamp:\s*2/);
  assert.match(css, /overflow-wrap:\s*anywhere/);
  console.log('PASS source text visible for bilingual articles and evidence, optional empty, safe plain text and bounded design');
})().catch(err => { console.error(err); process.exitCode = 1; });
