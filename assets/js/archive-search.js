/* One source-bound index with separate project, article and external-record groups.
 * Project cases and external records are never limited by article pagination. */
(function () {
  'use strict';
  const MAX_ARTICLES = 10;
  // The same first-party project is named in both scripts. Keep this narrow:
  // unrelated Korean words must still match only their original index text.
  const BRAND_ALIASES = Object.freeze({
    // One owner-used Korean spelling for the same KoreAves project.
    '\uCF54\uB9AC\uC544\uBCA0\uC2A4': ['koreaves'],
    'koreaves': ['\uCF54\uB9AC\uC544\uBCA0\uC2A4'],
    '\uC2A4\uD478\uB2C8': ['spoonie'],
    'spoonie': ['\uC2A4\uD478\uB2C8'],
    // Original project is Sigub; its first-party article title uses 시급이요.
    'sigub': ['\uC2DC\uAE09\uC774\uC694'],
    '\uC2DC\uAE09\uC774\uC694': ['sigub']
  });
  const input = document.getElementById('search-input');
  const status = document.getElementById('search-result-status');
  const evidenceSection = document.getElementById('search-evidence-section');
  const projectSection = document.getElementById('search-project-section');
  const articleSection = document.getElementById('search-article-section');
  const evidenceList = document.getElementById('evidence-search-results');
  const projectList = document.getElementById('project-search-results');
  const articleList = document.getElementById('search-results');
  const moreArticles = document.getElementById('search-more-articles');
  const archiveBrowse = document.getElementById('archive-browse-section');
  if (!input || !status || !evidenceSection || !articleSection ||
      !evidenceList || !articleList || !moreArticles || !archiveBrowse) return;

  // Both archive routes use one original index. The page's selected language
  // takes precedence over the browser language, which remains a fallback for
  // embedded/legacy test contexts without an explicit document locale.
  // No storage, query-string locale or redirect is needed.
  const explicitPageLanguage = document.documentElement &&
    typeof document.documentElement.lang === 'string'
      ? document.documentElement.lang : '';
  const koreanUI = explicitPageLanguage
    ? /^ko(?:-|$)/i.test(explicitPageLanguage)
    : typeof navigator !== 'undefined' &&
      /^ko(?:-|$)/i.test(navigator.language || '');
  if (koreanUI) {
    input.placeholder = '프로젝트, 글, 외부 기록 검색';
    input.setAttribute('aria-label', input.placeholder);
    input.setAttribute('lang', 'ko');
    status.setAttribute('lang', 'ko');
    moreArticles.setAttribute('lang', 'ko');
    const evidenceHeading = document.getElementById('search-evidence-heading');
    const projectHeading = document.getElementById('search-project-heading');
    const articleHeading = document.getElementById('search-article-heading');
    if (evidenceHeading) {
      evidenceHeading.textContent = '확인된 외부 기록';
      evidenceHeading.setAttribute('lang', 'ko');
    }
    if (projectHeading) {
      projectHeading.textContent = '프로젝트';
      projectHeading.setAttribute('lang', 'ko');
    }
    if (articleHeading) {
      articleHeading.textContent = '글';
      articleHeading.setAttribute('lang', 'ko');
    }
  }

  const EVIDENCE_PREFIX = '/portfolio/recognition/#evidence-';
  let records = null;
  let failed = false;
  let visibleArticles = MAX_ARTICLES;
  // Keep this tab's search in its current history entry, not a URL, storage,
  // or analytics event. Back/Forward and reload restore it without a new visit.
  const SEARCH_ENTRY_KEY = '__devArchiveSearch';
  function currentHistory() {
    return typeof window === 'object' && window.history ? window.history : null;
  }
  function restoreEntrySearch() {
    const history = currentHistory();
    const state = history && history.state;
    const saved = state && typeof state === 'object' && !Array.isArray(state) &&
      state[SEARCH_ENTRY_KEY];
    if (!saved || typeof saved.query !== 'string' || saved.query.length > 2048 ||
        typeof saved.visibleArticles !== 'number' ||
        !Number.isInteger(saved.visibleArticles) ||
        saved.visibleArticles < MAX_ARTICLES || saved.visibleArticles > 10000 ||
        saved.visibleArticles % MAX_ARTICLES !== 0) return false;
    input.value = saved.query;
    visibleArticles = saved.visibleArticles;
    return true;
  }
  function rememberEntrySearch() {
    const history = currentHistory();
    if (!history || typeof history.replaceState !== 'function' ||
        input.value.length > 2048) return;
    const previous = history.state;
    // Do not overwrite an unrelated primitive or array state.
    if (previous !== null && (typeof previous !== 'object' ||
        Array.isArray(previous))) return;
    try {
      history.replaceState(Object.assign({}, previous || {}, {
        [SEARCH_ENTRY_KEY]: {
          query: input.value,
          visibleArticles: Math.min(10000, visibleArticles)
        }
      }), '');
    } catch (_) {
      // Search remains functional even if history state is unavailable.
    }
  }
  restoreEntrySearch();
  function readable(value) {
    return String(value == null ? '' : value);
  }

  function validLocalUrl(value) {
    return typeof value === 'string' && value.startsWith('/') &&
      !value.startsWith('//') && !value.includes('\\') &&
      !/[\u0000-\u001f\u007f]/.test(value);
  }

  function originalArticleDay(item) {
    if (isEvidence(item) || typeof item.date !== 'string') return null;
    // The Jekyll index stores post.date with a time and zone. Its first
    // calendar day is the authored publication date, not a browser-local day.
    const match = /^(\d{4}-\d{2}-\d{2})(?:$|[T\s])/.exec(item.date);
    if (!match) return null;
    const day = match[1];
    const parsed = Date.parse(day + 'T00:00:00Z');
    return Number.isFinite(parsed) && new Date(parsed).toISOString().slice(0, 10) === day
      ? day : null;
  }

  function renderList(list, items, koreanEvidenceQuery) {
    const fragment = document.createDocumentFragment();
    items.forEach(function (item) {
      const li = document.createElement('li');
      const link = document.createElement('a');
      // Keep the original source-ledger evidence route exact.
      const originalEvidenceInKorean = koreanEvidenceQuery && isEvidence(item) &&
        typeof item.descriptionKo === 'string' && item.descriptionKo.trim().length > 0;
      // Korean project notes do not redirect or alter the evidence route.
      const originalProjectInKorean = koreanEvidenceQuery && isProject(item) &&
        typeof item.descriptionKo === 'string' && item.descriptionKo.trim().length > 0;
      const localizedDescription = originalEvidenceInKorean || originalProjectInKorean;
      link.href = originalEvidenceInKorean
        ? item.url.replace(EVIDENCE_PREFIX, '/portfolio/recognition/ko/#evidence-')
        : item.url;
      link.textContent = readable(item.title);
      if (item.lang === 'ko' || item.lang === 'en') link.lang = item.lang;
      const description = readable(localizedDescription
        ? item.descriptionKo : item.description).trim();
      link.title = description;
      li.appendChild(link);
      if (description) {
        // Keep the original title and link; localize only the source-owned note.
        const detail = document.createElement('p');
        detail.className = 'archive-result-description';
        detail.textContent = description;
        if (originalEvidenceInKorean) detail.lang = 'ko';
        else if (originalProjectInKorean) detail.lang = 'ko';
        else if (item.lang === 'ko' || item.lang === 'en') detail.lang = item.lang;
        li.appendChild(detail);
      }
      const articleDay = originalArticleDay(item);
      if (articleDay) {
        const published = document.createElement('time');
        published.className = 'archive-result-date';
        published.dateTime = articleDay;
        published.textContent = articleDay;
        li.appendChild(published);
      }
      fragment.appendChild(li);
    });
    list.replaceChildren(fragment);
  }

  function isEvidence(item) {
    return item.url.startsWith(EVIDENCE_PREFIX);
  }

  function isProject(item) {
    return item.kind === 'project' && /^\/portfolio\/[a-z0-9-]+\/$/.test(item.url);
  }

  // Short Latin terms frequently denote technologies (RAG, API, AI). Keep
  // prefix typing, but never match their letters inside an unrelated word.
  // Longer terms and Hangul retain the existing substring search behavior.
  function matchesTerm(text, term) {
    if (!/^[a-z][a-z0-9+#.]{1,2}$/.test(term)) return text.includes(term);
    let index = text.indexOf(term);
    // Complete technical acronyms should not match unrelated Latin words:
    // AI != Air/Aim and API != Apiculture. Keep Korean suffixes (AI코딩,
    // API로) and shorter prefix typing such as "ap" -> "api" intact.
    const completeAcronym = term === 'ai' || term === 'api';
    while (index !== -1) {
      // The two-code-unit slice also preserves a preceding astral letter.
      const startsAtWord = !/[\p{L}\p{N}]$/u.test(text.slice(Math.max(0, index - 2), index));
      const hasLatinContinuation = /[a-z0-9]/.test(text.slice(index + term.length, index + term.length + 1));
      if (startsAtWord && (!completeAcronym || !hasLatinContinuation)) return true;
      index = text.indexOf(term, index + 1);
    }
    return false;
  }

  function questionSubject(query) {
    // Only remove a complete question frame; keep the subject's AND terms.
    const englishDefinition = /^what\s+is\s+(.+?)\s*[?!]*$/i.exec(query);
    const englishUse = /^how\s+does\s+(.+?)\s+work\s*[?!]*$/i.exec(query);
    const koreanDefinition = /^(.+?)(?:은|는|이|가)\s+(?:뭐야|뭔가요|뭐예요|무엇인가요)\s*[?!]*$/.exec(query);
    const subject = (englishDefinition || englishUse || koreanDefinition)?.[1]?.trim();
    return subject && /[\p{L}\p{N}]/u.test(subject) ? subject : query;
  }

  function render() {
    // The Korean project name is a transliteration of the same existing brand.
    // Substitute only the complete name, leaving all other AND terms intact.
    // Preserve punctuation within terms (C++, filenames). Ignore only
    // wrapping punctuation from copied titles and natural questions.
    const normalizedQuery = questionSubject(input.value.trim()).normalize('NFKC').toLocaleLowerCase()
      .replace(/(^|\s)[!?.,;:"'“”‘’()\[\]{}]+/g, '$1')
      .replace(/[!?.,;:"'“”‘’()\[\]{}]+(?=\s|$)/g, '')
      .replace(/(^|\s)스페이스\s*아틀라스(?=\s|$)/g, '$1space atlas')
      .replace(/(^|\s)spaceatlas(?=\s|$)/g, '$1space atlas');
    const words = normalizedQuery.split(/\s+/).filter(Boolean);
    // The dated archive is the no-query/no-JS fallback. Keep it visible if
    // the search index fails, but do not mix it with filtered results.
    archiveBrowse.hidden = words.length > 0 && !failed;
    evidenceSection.hidden = true;
    if (projectSection) projectSection.hidden = true;
    articleSection.hidden = true;
    moreArticles.hidden = true;
    if (words.length === 0) {
      status.textContent = '';
      evidenceList.replaceChildren();
      if (projectList) projectList.replaceChildren();
      articleList.replaceChildren();
      return;
    }
    if (failed) {
      status.textContent = koreanUI
        ? '검색을 사용할 수 없습니다. 아래 날짜별 글 목록을 확인해 주세요.'
        : 'Search is currently unavailable. Browse the dated articles below.';
      return;
    }
    if (!records) {
      status.textContent = koreanUI
        ? '검색 결과를 불러오는 중…' : 'Loading search results…';
      return;
    }
    const matched = records.filter(function (item) {
      return words.every(function (word) {
        return matchesTerm(item.searchText, word) ||
          (BRAND_ALIASES[word] || []).some(function (alias) {
            return matchesTerm(item.searchText, alias);
          });
      });
    });
    const evidenceMatches = matched.filter(isEvidence);
    const projectMatches = matched.filter(isProject);
    const articleMatches = matched.filter(function (item) {
      return !isEvidence(item) && !isProject(item);
    });
    // English proper nouns are common Korean-browser searches. Prefer the
    // existing Korean evidence note and archive when the UI itself is Korean.
    // A Hangul query also opts into Korean source context on an English UI.
    renderList(evidenceList, evidenceMatches, koreanUI || /[가-힣]/.test(input.value));
    if (projectList) renderList(projectList, projectMatches, koreanUI || /[가-힣]/.test(input.value));
    const shownArticles = Math.min(articleMatches.length, visibleArticles);
    renderList(articleList, articleMatches.slice(0, shownArticles));
    moreArticles.hidden = shownArticles === articleMatches.length;
    moreArticles.textContent = koreanUI
      ? '글 ' + Math.min(MAX_ARTICLES, articleMatches.length - shownArticles) + '개 더 보기'
      : 'Show ' + Math.min(MAX_ARTICLES, articleMatches.length - shownArticles) + ' more articles';
    evidenceSection.hidden = evidenceMatches.length === 0;
    if (projectSection) projectSection.hidden = projectMatches.length === 0;
    articleSection.hidden = articleMatches.length === 0;
    if (matched.length === 0) {
      status.textContent = koreanUI
        ? '일치하는 프로젝트, 글 또는 외부 기록이 없습니다.'
        : 'No matching projects, articles or verified external records.';
      return;
    }
    const projectCount = projectMatches.length
      ? (koreanUI ? '프로젝트: ' + projectMatches.length + '건. '
        : 'Projects: ' + projectMatches.length + '. ')
      : '';
    status.textContent = koreanUI
      ? '확인된 외부 기록: ' + evidenceMatches.length +
        '건. ' + projectCount + '글: 전체 ' + articleMatches.length +
        '건 중 ' + shownArticles + '건 표시.'
      : 'Verified external records: ' + evidenceMatches.length +
        '. ' + projectCount + 'Articles: ' + shownArticles +
        ' of ' + articleMatches.length + '.';
  }

  input.addEventListener('input', function () {
    visibleArticles = MAX_ARTICLES;
    rememberEntrySearch();
    render();
  });
  moreArticles.addEventListener('click', function () {
    const firstNewArticleIndex = articleList.children.length;
    visibleArticles += MAX_ARTICLES;
    rememberEntrySearch();
    render();
    // The button can disappear on the last batch. Leave focus on a new link.
    const nextLink = articleList.children[firstNewArticleIndex]?.firstElementChild;
    if (nextLink && typeof nextLink.focus === 'function') nextLink.focus();
  });
  // Measure only a reader's normal click on an existing source-owned
  // project case. Both filtered results and the new static browse fallback
  // share the same anonymous event and opt-out checks.
  function trackOriginalProjectSelection(event, sourceList) {
    if (event.defaultPrevented || event.ctrlKey || event.metaKey ||
        event.shiftKey || event.altKey ||
        (typeof event.button === 'number' && event.button !== 0)) return;
    const target = event.target;
    const link = target && typeof target.closest === 'function'
      ? target.closest('a[href]') : null;
    if (!link || typeof sourceList.contains !== 'function' ||
        !sourceList.contains(link) ||
        !/^\/portfolio\/[a-z0-9-]+\/$/.test(link.getAttribute('href') || '')) return;
    if (typeof window === 'undefined' || typeof window.gtag !== 'function') return;
    if (window.doNotTrack === '1' ||
        (typeof navigator !== 'undefined' &&
         (navigator.doNotTrack === '1' || navigator.msDoNotTrack === '1'))) return;
    // Never send the query, project name, destination or visitor data.
    window.gtag('event', 'archive_project_select', {
      content_type: 'blog_archive_project_navigation'
    });
  }
  if (projectList) projectList.addEventListener('click', function (event) {
    trackOriginalProjectSelection(event, projectList);
  });
  const staticProjects = document.getElementById('archive-static-projects');
  if (staticProjects) staticProjects.addEventListener('click', function (event) {
    trackOriginalProjectSelection(event, staticProjects);
  });
  // Measure article selection from either original archive path: filtered
  // results or the dated no-search listing. Only original dated article rows
  // count in the browse section; never count project or external-record links.
  function trackOriginalArticleSelection(event, sourceList, datedBrowse) {
    if (event.defaultPrevented || event.ctrlKey || event.metaKey ||
        event.shiftKey || event.altKey ||
        (typeof event.button === 'number' && event.button !== 0)) return;
    const target = event.target;
    const link = target && typeof target.closest === 'function'
      ? target.closest('a[href]') : null;
    if (!link || typeof sourceList.contains !== 'function' ||
        !sourceList.contains(link) ||
        !/^\/[a-z0-9-]+\/$/i.test(link.getAttribute('href') || '')) return;
    if (datedBrowse) {
      if (archiveBrowse.hidden || typeof link.closest !== 'function') return;
      const article = link.closest('article.post-item');
      if (!article || typeof article.querySelector !== 'function' ||
          !article.querySelector('time.post-item-date')) return;
    }
    if (typeof window === 'undefined' || typeof window.gtag !== 'function') return;
    if (window.doNotTrack === '1' ||
        (typeof navigator !== 'undefined' &&
         (navigator.doNotTrack === '1' || navigator.msDoNotTrack === '1'))) return;
    // Both paths send the same constant. Do not send the query or URL.
    window.gtag('event', 'archive_article_select', {
      content_type: 'blog_archive_article_navigation'
    });
  }
  articleList.addEventListener('click', function (event) {
    trackOriginalArticleSelection(event, articleList, false);
  });
  archiveBrowse.addEventListener('click', function (event) {
    trackOriginalArticleSelection(event, archiveBrowse, true);
  });
  if (typeof window === 'object' && window &&
      typeof window.addEventListener === 'function') {
    window.addEventListener('popstate', function () {
      if (!restoreEntrySearch()) {
        input.value = '';
        visibleArticles = MAX_ARTICLES;
      }
      render();
    });
  }
  // Hide the unfiltered archive immediately for a restored search entry.
  render();
  fetch('/assets/search.json', { credentials: 'same-origin' })
    .then(function (response) {
      if (!response.ok) throw new Error('Search index unavailable');
      return response.json();
    })
    .then(function (items) {
      if (!Array.isArray(items)) throw new Error('Search index is not an array');
      records = items.filter(function (item) {
        return item && typeof item === 'object' && validLocalUrl(item.url);
      }).map(function (item) {
        // Optional source-approved article lookup terms extend discoverability
        // without altering reader-visible tags or implying model support.
        item.searchText = [item.title, item.description, item.tags,
          item.searchTerms, item.descriptionKo, item.kindKo]
          .map(readable).join(' ').normalize('NFKC').toLocaleLowerCase();
        return item;
      });
      render();
    })
    .catch(function () {
      failed = true;
      render();
    });
}());
