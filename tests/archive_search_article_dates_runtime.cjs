'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'assets/js/archive-search.js'), 'utf8');
const indexSource = fs.readFileSync(path.join(root, 'assets/search.json'), 'utf8');
const styles = fs.readFileSync(path.join(root, '_sass/klise/_layout.scss'), 'utf8');
assert.match(indexSource, /"date"\s*:\s*"{{ post\.date }}"/, 'original source already provides authored dates');
function element(type) {
  return {type, value: '', hidden: true, textContent: '', children: [], listeners: {},
    appendChild(item) { this.children.push(...(item.type === 'fragment' ? item.children : [item])); },
    replaceChildren(...items) {
      this.children = items.flatMap(item => item.type === 'fragment' ? item.children : [item]);
    },
    addEventListener(kind, callback) { this.listeners[kind] = callback; },
    setAttribute(name, value) { this[name] = value; }
  };
}
const ids = ['search-input', 'search-result-status', 'search-evidence-section',
  'search-article-section', 'evidence-search-results', 'search-results',
  'search-more-articles', 'archive-browse-section'];
const rows = [
  {url: '/pay-calculator-for-part-time-job/', title: '시급이요', lang: 'ko',
    date: '2025-07-08 00:00:00 +0900', description: 'Original developer guide', tags: 'sigub'},
  {url: '/sigub-payroll-boundaries-ko/', title: '시급이요 경계', lang: 'ko',
    date: '2026-12-05 00:00:00 +0900', description: 'New tests', tags: 'sigub'},
  {url: '/sigub-payroll-boundaries-en/', title: 'Sigub boundaries', lang: 'en',
    date: '2026-12-05 00:00:00 +0900', description: 'New English tests', tags: 'sigub'},
  {url: '/no-date/', title: 'Missing date', lang: 'ko',
    description: 'No authored date', tags: 'sigub'},
  {url: '/invalid-date/', title: 'Malformed date', lang: 'ko',
    date: '2026-02-31 00:00:00 +0900', description: 'Invalid date', tags: 'sigub'},
  {url: '/portfolio/recognition/#evidence-ncase', title: 'Source record',
    date: '2026-12-05', description: 'A separate verification event', tags: 'sigub'}
];
async function check(language) {
  const els = Object.fromEntries(ids.map(id => [id, element(id)]));
  const document = {getElementById: id => els[id] || null,
    createElement: element, createDocumentFragment: () => element('fragment')};
  vm.runInNewContext(source, {document, navigator: {language},
    fetch: async () => ({ok: true, json: async () => rows})}, {timeout: 1000});
  await new Promise(resolve => setImmediate(resolve));
  const search = els['search-input'];search.value = 'sigub';search.listeners.input();
  const results = els['search-results'].children;
  assert.equal(results.length, 5, 'no article dropped or re-ordered');
  const links = results.map(li => li.children[0].href);
  assert.deepEqual(links, rows.slice(0, 5).map(item => item.url));
  for (let i = 0; i < 3; i++) {
    const entry = results[i];
    assert.equal(entry.children[0].textContent, rows[i].title, 'original link remains first');
    assert.equal(entry.children[1].textContent, rows[i].description, 'original summary stays intact');
    const dates = entry.children.filter(child => child.type === 'time');
    assert.equal(dates.length, 1, 'one visible semantic date for a dated article');
    const expected = rows[i].date.slice(0, 10);
    assert.equal(dates[0].textContent, expected);
    assert.equal(dates[0].dateTime, expected);
    assert.equal(dates[0].className, 'archive-result-date');
  }
  for (const index of [3,4]) {
    assert.equal(results[index].children.some(child => child.type === 'time'), false,
      'missing or impossible article dates are omitted');
  }
  const evidence = els['evidence-search-results'].children;
  assert.equal(evidence.length, 1);
  assert.equal(evidence[0].children[0].href, rows[5].url);
  assert.equal(evidence[0].children.some(child => child.type === 'time'), false,
    'recognition events are not given invented article publication dates');
  assert.match(els['search-result-status'].textContent,
    language === 'ko-KR' ? /전체 5건 중 5건/ : /Articles: 5 of 5/);
}
(async () => {
  await check('ko-KR');
  await check('en-US');
  assert.match(styles, /\.archive-result-date\s*\{/);
  console.log('PASS search article dates are semantic, source-bound, original links intact, 2 languages, no fabricated evidence dates');
})().catch(error => {console.error(error);process.exitCode = 1;});
