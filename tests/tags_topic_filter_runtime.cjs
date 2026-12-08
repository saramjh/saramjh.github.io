'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const source = fs.readFileSync(
  path.join(__dirname, '../assets/js/tags-topic-filter.js'), 'utf8'
);
const template = fs.readFileSync(
  path.join(__dirname, '../tags.html'), 'utf8'
);
assert.match(template, /id="tag-topic-filter"/);
assert.match(template, /id="tag-topic-query"/);
assert.match(template, /id="tag-topic-status"/);
assert.match(template, /id="tag-topic-links"/);
assert.match(template, /id="tag-topic-expand-links"/);
assert.match(template, /id="tag-topic-post-groups"/);
assert.match(template, /class="tag-topic-group"/);
assert.match(template, /tags-topic-filter\.js/);
assert.match(template, /<h2 id=/, 'original tag deep links are retained');
assert.match(template, /site\.tags\[name\]/, 'original grouped article list remains');

function setup({state = null, rejectHistory = false, extraTopics = 0, hash = '',
  track = false, doNotTrack = '0', navigatorDnt = '0', navigatorMsDnt = '0'} = {}) {
  const panel = {hidden:true};
  const status = {textContent:''};
  const input = {
    value:'', callbacks:{},
    addEventListener(type, fn) {this.callbacks[type] = fn;}
  };
  function makeAnchor(name, href) {
    return {
      textContent:name, hidden:false,
      getAttribute(key) {assert.equal(key,'href');return href;}
    };
  }
  const anchors = [
    makeAnchor('all','#'),
    makeAnchor('KoreAves','#KoreAves'),
    makeAnchor('Spoonie','#Spoonie'),
    makeAnchor('한국어 학습','#한국어-학습'),
    makeAnchor('Data engineering','#Data-engineering')
  ];
  for(let i=0;i<extraTopics;i++) anchors.push(makeAnchor('Topic'+i,'#Topic'+i));
  const groups = anchors.slice(1).map(anchor => ({hidden:false, tagName:anchor.textContent}));
  const topicLinks={listeners:{},contains(x){return anchors.includes(x);},
    addEventListener(name,fn){this.listeners[name]=fn;}};
  const expandButton={hidden:true,textContent:'',callbacks:{},addEventListener(name,fn){this.callbacks[name]=fn;}};
  const doc = {
    getElementById(id) {
      return {'tag-topic-filter':panel, 'tag-topic-query':input, 'tag-topic-status':status,
              'tag-topic-links':topicLinks,'tag-topic-expand-links':expandButton}[id] || null;
    },
    querySelectorAll(selector) {
      if (selector === '#tag-topic-links .tag-item') return anchors;
      if (selector === '#tag-topic-post-groups .tag-topic-group') return groups;
      assert.fail('Unexpected selector: ' + selector);
    }
  };
  const history = {
    state,
    writes:0,
    replaceState(next, title, ...args) {
      assert.equal(title, '');
      assert.equal(args.length,0,'URL fragments and query parameters are not changed');
      if(rejectHistory) throw Error('History not writable');
      this.state=next;
      this.writes++;
    }
  };
  const events={};
  const recorded=[];
  const window = {history,location:{hash},doNotTrack,addEventListener(name,fn){events[name]=fn;}};
  if (track) window.gtag = (...args) => recorded.push(args);
  const navigator={language:'en-US',doNotTrack:navigatorDnt,msDoNotTrack:navigatorMsDnt};
  vm.runInNewContext(source,{document:doc,window,navigator,Array,String}, {timeout:1000});
  const type = value => {
    input.value = value;
    input.callbacks.input();
  };
  const visible = () => anchors.filter(x=>!x.hidden).map(x=>x.textContent);
  const visibleGroups = () => groups.filter(x=>!x.hidden).map(x=>x.tagName);
  return {panel,input,status,anchors,groups,type,visible,visibleGroups,events,history,window,topicLinks,expandButton,recorded,navigator,
          reload:()=>setup({state:history.state})};
}

const ui=setup();
assert.equal(ui.panel.hidden,false,'enhancement only appears with JS ready');
assert.equal(ui.status.textContent,'4 topics');
assert.deepEqual(ui.visible(),['all','KoreAves','Spoonie','한국어 학습','Data engineering']);
ui.type('KOREAVES');
assert.deepEqual(ui.visible(),['KoreAves']);
assert.equal(ui.status.textContent,'1 of 4 topics');
assert.deepEqual(ui.visibleGroups(), ['KoreAves']);
ui.type('한 국 어');
assert.deepEqual(ui.visible(),[]);
ui.type('한국어');
assert.deepEqual(ui.visible(),['한국어 학습']);
ui.type('  DAta   ');
assert.deepEqual(ui.visible(),['Data engineering']);
ui.type('___no_existing_topic___');
assert.deepEqual(ui.visible(),[]);
assert.deepEqual(ui.visibleGroups(),[], 'No-match query must hide every grouped article section');
assert.equal(ui.status.textContent,'0 of 4 topics');
ui.type('');
assert.deepEqual(ui.visible(),['all','KoreAves','Spoonie','한국어 학습','Data engineering']);
assert.equal(ui.status.textContent,'4 topics');
assert.equal(ui.visibleGroups().length,4,'Clearing the query restores all groups');
console.log('PASS topic filter progressive disclosure, source anchors, case/KO match, zero result, clear restore');

// Original user intent survives a real document reload in the same history entry.
const preserved=setup({state:{unrelated:{owner:'keep'},previousDate:'2026-11-19'}});
preserved.type('koreaves');
assert.equal(preserved.history.writes,1);
assert.equal(preserved.history.state.unrelated.owner,'keep');
assert.equal(preserved.history.state.__devTagTopicSearch.query,'koreaves');
const restored=preserved.reload();
assert.equal(restored.input.value,'koreaves');
assert.deepEqual(restored.visible(),['KoreAves']);
assert.equal(restored.status.textContent,'1 of 4 topics');
assert.equal(restored.history.writes,0,'render must not write history');
restored.type('한국어');
assert.deepEqual(restored.reload().visible(),['한국어 학습']);
restored.type('');
assert.equal(Object.hasOwn(restored.history.state,'__devTagTopicSearch'),false);
assert.equal(restored.history.state.unrelated.owner,'keep');
assert.equal(restored.reload().input.value,'');
// A different script's primitive state and a restricted history environment remain untouched.
const primitive=setup({state:'peer-string'});
primitive.type('KoreAves');
assert.deepEqual(primitive.visible(),['KoreAves']);
assert.equal(primitive.history.state,'peer-string');
assert.equal(primitive.history.writes,0);
const denied=setup({state:{peer:1},rejectHistory:true});
denied.type('Spoonie');
assert.deepEqual(denied.visible(),['Spoonie']);
assert.equal(denied.history.writes,0);
// Invalid/oversize values cannot silently restore a false, corrupted prior query.
const oldOversized=setup({state:{__devTagTopicSearch:{query:'z'.repeat(121)}}});
assert.equal(oldOversized.input.value,'');
const oldMalformed=setup({state:{__devTagTopicSearch:{query:200}}});
assert.equal(oldMalformed.input.value,'');
const longValue=setup({state:{peer:'preserve'}});
longValue.type('koreaves'.repeat(16));
assert.equal(longValue.history.state.peer,'preserve');
assert.equal(longValue.history.state.__devTagTopicSearch,undefined);
console.log('PASS topic finder reload state, scoped history, clear/unknown/error fallback and URL privacy');

// Native fragment navigation creates a distinct history entry. Save search
// state there without changing the URL; Back restores the prior entry.
const fragment=setup({state:{unrelated:2}});
fragment.type('koreaves');
const priorState=fragment.history.state;
fragment.topicLinks.listeners.click({
 target:{closest:()=>fragment.anchors[1]},
 ctrlKey:false,metaKey:false,shiftKey:false,altKey:false,defaultPrevented:false
});
fragment.window.location.hash='#KoreAves';
fragment.history.state=null;
fragment.events.popstate();
fragment.events.hashchange();
assert.equal(fragment.history.state.__devTagTopicSearch.query,'koreaves');
fragment.type('Spoonie');
const newState=fragment.history.state;
fragment.history.state=priorState;
fragment.events.popstate();
fragment.events.hashchange();
assert.equal(fragment.input.value,'koreaves');
assert.deepEqual(fragment.visible(),['KoreAves']);
fragment.history.state=newState;
fragment.events.popstate();
fragment.events.hashchange();
assert.equal(fragment.input.value,'Spoonie');
assert.deepEqual(fragment.visible(),['Spoonie']);
console.log('PASS native hash navigation and Back/Forward restore each history entry');

// C241: a clean, unfiltered visit should not force mobile readers to scan hundreds
// of topic chips before they can reach the article directory.
const large = setup({extraTopics:30});
assert.equal(large.groups.length,34);
assert.equal(large.visible().length,25,'all chip + 24 visible tags on clean entry');
assert.equal(large.expandButton.hidden,false,'explicit reveal action is available');
assert.equal(large.status.textContent,'24 of 34 topics shown');
large.expandButton.callbacks.click();
assert.equal(large.visible().length,35,'show all returns original full nav');
assert.equal(large.expandButton.hidden,true);
large.type('Topic2');
assert.equal(large.visibleGroups().length,11,'query still sees all matching groups');
large.type('');
assert.equal(large.visible().length,35,'cleared user query restores all topics');
const deepLinked=setup({extraTopics:30,hash:'#Topic29'});
assert.equal(deepLinked.visible().length,35,'deep links keep all navigation chips');
assert.equal(deepLinked.expandButton.hidden,true);
console.log('PASS C241 clean first-screen disclosure, full reveal, search, clear and deep links');


// C243: GA4 action events must have no raw query, tag label, URL or user identifier.
const eventsFixture = setup({track:true,extraTopics:30});
const action = (eventName) => ['event', eventName, {content_type:'blog_tag_navigation'}];
const recordings = () => JSON.parse(JSON.stringify(eventsFixture.recorded));
assert.deepEqual(recordings(), [], 'initial page view and render are not new action events');
eventsFixture.type('K');
eventsFixture.type('KO');
eventsFixture.type('KoreAves');
assert.deepEqual(recordings(), [action('tag_topic_search_started')], 'type counts only one search start');
eventsFixture.type('');
eventsFixture.type('Spoonie');
assert.deepEqual(recordings(), [
  action('tag_topic_search_started'),
  action('tag_topic_search_started')
], 'a genuinely new search can count again, without its text');
eventsFixture.topicLinks.listeners.click({
 target:{closest:()=>eventsFixture.anchors[1]},
 ctrlKey:false,metaKey:false,shiftKey:false,altKey:false,defaultPrevented:false
});
assert.deepEqual(recordings()[2], action('tag_topic_select'), 'native chip selection counted once');
eventsFixture.topicLinks.listeners.click({
 target:{closest:()=>eventsFixture.anchors[2]},
 ctrlKey:true,metaKey:false,shiftKey:false,altKey:false,defaultPrevented:false
});
assert.equal(recordings().length,3,'modified link click must not be counted as native selection');
const expandMeasured=setup({track:true,extraTopics:30});
expandMeasured.expandButton.callbacks.click();
assert.deepEqual(JSON.parse(JSON.stringify(expandMeasured.recorded)),
  [action('tag_topic_expand')], 'explicit full reveal measured once');
assert.equal(expandMeasured.expandButton.hidden,true);
const restoredTracked = setup({track:true,state:{__devTagTopicSearch:{query:'KoreAves'}}});
assert.deepEqual(restoredTracked.recorded, [], 'restored history is not an actual new search');
for (const opt of [
  {doNotTrack:'1'}, {navigatorDnt:'1'}, {navigatorMsDnt:'1'}, {track:false}
]) {
  const v = setup({track:true,extraTopics:30,...opt});
  v.type('KoreAves');
  v.topicLinks.listeners.click({
    target:{closest:()=>v.anchors[1]},
    ctrlKey:false,metaKey:false,shiftKey:false,altKey:false,defaultPrevented:false
  });
  v.expandButton.callbacks.click();
  assert.equal(v.recorded.length,0,'DNT or absent GA4 must suppress ALL three action types');
}
for (const item of recordings().concat(expandMeasured.recorded)) {
  assert.deepEqual(Object.keys(item[2]),['content_type']);
  assert.equal(item[2].content_type,'blog_tag_navigation');
}
console.log('PASS C243 three real topic actions, raw-query privacy, DNT and no GA4 fallback');
