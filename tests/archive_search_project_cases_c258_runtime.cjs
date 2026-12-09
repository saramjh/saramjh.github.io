'use strict';
// Reader-facing source-bound project discovery, separate from articles and recognition.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const ROOT = path.resolve(__dirname, '..');
const JS = fs.readFileSync(path.join(ROOT, 'assets/js/archive-search.js'), 'utf8');
const ARCHIVE = fs.readFileSync(path.join(ROOT, 'archive.html'), 'utf8');
const SEARCH_TEMPLATE = fs.readFileSync(path.join(ROOT, 'assets/search.json'), 'utf8');
const PROJECT_SLUGS = ['ai-agent-systems', 'koreaves', 'sigub', 'space-atlas', 'spoonie'];
const PROJECTS = PROJECT_SLUGS.map(slug => {
  const source = fs.readFileSync(path.join(ROOT, '_projects', slug + '.md'), 'utf8');
  const value = key => {
    const m = source.match(new RegExp('^' + key + ': ?(.+)$', 'm'));
    assert.ok(m, slug + ' missing first-party ' + key);
    return m[1].replace(/^"|"$/g, '');
  };
  assert.match(source, /^portfolio_ui: true$/m);
  return {
    kind: 'project',
    title: value('name'),
    description: value('summary'),
    tags: [value('slug'), value('subtitle'), value('field')].join(' '),
    url: '/portfolio/' + slug + '/'
  };
});
assert.equal(new Set(PROJECTS.map(p => p.url)).size, 5);
assert.match(SEARCH_TEMPLATE, /site\.projects \| sort: 'order'/);
assert.match(SEARCH_TEMPLATE, /project\.portfolio_ui and project\.name and project\.summary/);
assert.match(SEARCH_TEMPLATE, /project\.url \| relative_url \| jsonify/);
assert.match(ARCHIVE, /id="search-project-section" aria-labelledby="search-project-heading" hidden/);
assert.match(ARCHIVE, /id="project-search-results"/);
assert.match(ARCHIVE, /Search projects, articles and verified external records/);
function el(type) {
  return {
    type, hidden: true, textContent: '', value: '', title: '', href: '',
    children: [], attrs: {}, listeners: {},
    setAttribute(key,value) {this.attrs[key] = String(value);},
    addEventListener(key,fn) {this.listeners[key] = fn;},
    appendChild(child) {this.children.push(...(child.type === 'fragment' ? child.children : [child]));},
    replaceChildren(...children) {
      this.children = children.flatMap(child => child.type === 'fragment' ? child.children : [child]);
    }
  };
}
const IDs = [
  'search-input', 'search-result-status',
  'search-evidence-section', 'search-project-section', 'search-article-section',
  'evidence-search-results', 'project-search-results', 'search-results',
  'search-more-articles', 'archive-browse-section',
  'search-project-heading', 'search-evidence-heading', 'search-article-heading'
];
function run(lang, fixtures) {
  const nodes = Object.fromEntries(IDs.map(id => [id,el(id)]));
  nodes['archive-browse-section'].hidden = false;
  const document = {
    getElementById: id => nodes[id] || null, createElement:el,
    createDocumentFragment:() => el('fragment')
  };
  const navigator = {language:lang};
  const fetch = async url => {
    assert.equal(url, '/assets/search.json');
    return {ok: true, json:async()=>fixtures};
  };
  vm.runInNewContext(JS, {document,navigator,fetch}, {timeout:1000});
  return {
    nodes,
    search(query) {
      const input=nodes['search-input'];
      input.value=query;
      input.listeners.input();
      const urls=id=>nodes[id].children.map(x=>x.children[0].href);
      return {
        projects:urls('project-search-results'),
        articles:urls('search-results'),
        external:urls('evidence-search-results'),
        status:nodes['search-result-status'].textContent,
        visible:!nodes['search-project-section'].hidden,
        browseVisible:!nodes['archive-browse-section'].hidden
      };
    }
  };
}
const fixtures = [
  ...PROJECTS,
  {title:'Sigub payroll notes',description:'pay estimates',tags:'Sigub',
   url:'/sigub-payroll-boundaries-ko/'},
  {title:'Source evidence about Sigub',description:'External record',tags:'Sigub',
   url:'/portfolio/recognition/#evidence-sigub-test'}
];
(async()=>{
  for(const locale of ['en-US','ko-KR']) {
    const {nodes,search}=run(locale,fixtures);
    await new Promise(resolve=>setImmediate(resolve));
    const result=search('시급이요');
    assert.deepEqual(result.projects,['/portfolio/sigub/'],locale);
    assert.deepEqual(result.articles,['/sigub-payroll-boundaries-ko/'],locale);
    assert.deepEqual(result.external,['/portfolio/recognition/#evidence-sigub-test'],locale);
    assert.equal(result.visible,true);
    assert.equal(result.browseVisible,false);
    assert.match(result.status,locale==='en-US'?/Projects: 1\./:/프로젝트: 1건\./);
    assert.equal(nodes['search-project-heading'].textContent,
      locale==='en-US'?'':'프로젝트');
    for (const [query,slug] of [
      ['Sigub','sigub'],['스푸니','spoonie'],['Spoonie','spoonie'],
      ['Space Atlas','space-atlas'],['KoreAves','koreaves'],
      ['AI Agent Systems','ai-agent-systems']]) {
      assert.deepEqual(search(query).projects,['/portfolio/'+slug+'/'],query+':'+locale);
    }
    assert.deepEqual(search('not-a-real-original-project').projects,[]);
    assert.equal(nodes['search-project-section'].hidden,true);
    const cleared=search('');
    assert.deepEqual(cleared.projects,[]);
    assert.equal(cleared.browseVisible,true);
    assert.equal(nodes['search-project-section'].hidden,true);
  }
  if (process.argv[2]) {
    const built = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
    const rows=built.filter(x=>x.kind==='project');
    assert.equal(rows.length,5,'build must expose the five original project cases');
    for(const source of PROJECTS) {
      const actual=rows.find(r=>r.url===source.url);
      assert.ok(actual,'missing built case '+source.url);
      for(const k of ['title','description','tags'])
        assert.equal(actual[k],source[k],'built metadata drift '+source.url+':'+k);
      assert.equal(Object.prototype.hasOwnProperty.call(actual,'date'),false,
        'project case must not impersonate a dated article');
    }
  }
  console.log('PASS C258: first-party 5 project cases, 2 locales, aliases, isolation, empty/restored search, Jekyll index');
})().catch(err=>{console.error(err);process.exitCode=1;});
