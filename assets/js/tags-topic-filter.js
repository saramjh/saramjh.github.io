(() => {
  const panel = document.getElementById("tag-topic-filter");
  const input = document.getElementById("tag-topic-query");
  const status = document.getElementById("tag-topic-status");
  const articleDetails = document.getElementById("tag-topic-article-details");
  if (!panel || !input || !status) return;

  const links = [...document.querySelectorAll("#tag-topic-links .tag-item")];
  const all = links.find((link) => link.getAttribute("href") === "#");
  const topics = links.filter((link) => link !== all);
  const groups = [...document.querySelectorAll("#tag-topic-post-groups .tag-topic-group")];
  const showAllButton = document.getElementById("tag-topic-expand-links");
  const previewLimit = 24;
  let userSearched = false;
  let expandedLinks = false;
  if (!topics.length || topics.length !== groups.length) return;

  // Record only explicit navigation actions, using the site's existing GA4.
  // Never send the typed search text, tag name, fragment, URL or reader data.
  const recordAction = (eventName) => {
    if (typeof window === "undefined" || typeof window.gtag !== "function") return;
    if (window.doNotTrack === "1" ||
      (typeof navigator !== "undefined" &&
       (navigator.doNotTrack === "1" || navigator.msDoNotTrack === "1"))) return;
    window.gtag("event", eventName, { content_type: "blog_tag_navigation" });
  };

  // The archive and tag browser share the same language convention.
  // Keep server-rendered English controls for no-JS readers.
  const koreanUI = typeof navigator !== "undefined" &&
    /^ko(?:-|$)/i.test(navigator.language || "");
  if (koreanUI) {
    const label = document.getElementById("tag-topic-label");
    const summary = articleDetails && typeof articleDetails.querySelector === "function"
      ? articleDetails.querySelector("summary") : null;
    if (label) { label.textContent = "주제 검색"; label.lang = "ko"; }
    input.placeholder = "주제 이름 검색";
    input.lang = "ko";
    if (summary) { summary.textContent = "주제별 글 보기"; summary.lang = "ko"; }
    if (all) { all.textContent = "전체"; all.lang = "ko"; }
    status.lang = "ko";
    if (showAllButton) showAllButton.lang = "ko";
  }

  const normalize = (value) => String(value).normalize("NFKC").toLocaleLowerCase().trim();
  const names = topics.map((link) => normalize(link.textContent));

  // Keep this local filter in the current history entry, not the URL,
  // cookies, sessionStorage, or analytics. Respect unrelated page state.
  const stateKey = "__devTagTopicSearch";
  const maxQueryLength = 120;
  const historyObject = () => {
    try {
      const state = window.history.state;
      return state === null || (
        typeof state === "object" && !Array.isArray(state)
      ) ? state : undefined;
    } catch (_) {
      return undefined;
    }
  };
  const restoreQuery = () => {
    const state = historyObject();
    const query = state && state[stateKey] && state[stateKey].query;
    return typeof query === "string" &&
      query.length <= maxQueryLength &&
      !query.includes("\ufffd") ? query : "";
  };
  const rememberQuery = () => {
    const state = historyObject();
    if (state === undefined) return; // Never replace a peer's primitive state.
    const next = { ...(state || {}) };
    const query = input.value;
    if (typeof query === "string" && query.length > 0 &&
        query.length <= maxQueryLength && !query.includes("\ufffd")) {
      next[stateKey] = { query };
    } else if (state && Object.prototype.hasOwnProperty.call(state, stateKey)) {
      delete next[stateKey]; // Clearing the search also clears saved text.
    } else {
      return;
    }
    try {
      window.history.replaceState(next, ""); // Original URL and hash unchanged.
    } catch (_) {
      // Filtering must still work in restricted history environments.
    }
  };

  const update = () => {
    const query = normalize(input.value);
    // Preserve original search results, bookmarks and grouped article links.
    if (query && articleDetails) articleDetails.open = true;
    const preview = Boolean(showAllButton) && !query && !userSearched &&
      !expandedLinks && !window.location.hash && topics.length > previewLimit;
    let count = 0;
    topics.forEach((link, i) => {
      const matches = !query || names[i].includes(query);
      link.hidden = !matches || (preview && count >= previewLimit);
      groups[i].hidden = !matches;
      if (matches) count++;
    });
    if (all) all.hidden = Boolean(query);
    if (showAllButton) {
      showAllButton.hidden = !preview;
      if (preview) {
        showAllButton.textContent = koreanUI
          ? "전체 " + topics.length + "개 주제 보기"
          : "Show all " + topics.length + " topics";
      }
    }
    status.textContent = preview
      ? (koreanUI ? "전체 " + topics.length + "개 주제 중 " + previewLimit + "개 표시"
        : previewLimit + " of " + topics.length + " topics shown")
      : (koreanUI
        ? (query ? "전체 " + topics.length + "개 주제 중 " + count + "개 표시"
          : "주제 " + topics.length + "개")
        : (query ? count + " of " + topics.length + " topics" : topics.length + " topics"));
  };

  input.value = restoreQuery();
  userSearched = Boolean(input.value);
  let searchStarted = Boolean(normalize(input.value));
  input.addEventListener("input", () => {
    const isSearching = Boolean(normalize(input.value));
    if (isSearching && !searchStarted) recordAction("tag_topic_search_started");
    searchStarted = isSearching;
    userSearched = true;
    update();
    rememberQuery();
  });
  if (showAllButton) showAllButton.addEventListener("click", () => {
    if (!expandedLinks && !showAllButton.hidden) recordAction("tag_topic_expand");
    expandedLinks = true;
    update();
  });
  if (typeof window !== "undefined" && window.addEventListener) {
    // Chrome emits popstate with a null state BEFORE hashchange for a new
    // native #tag link. Distinguish that click from Back/Forward history.
    const topicLinks = document.getElementById("tag-topic-links");
    let followingTagClick = false;
    if (topicLinks) {
      topicLinks.addEventListener("click", (event) => {
        const target = event.target;
        const anchor = target && typeof target.closest === "function" ?
          target.closest("a.tag-item[href^='#']") : null;
        const nativeClick = Boolean(anchor && topicLinks.contains(anchor) &&
          !event.defaultPrevented && !event.ctrlKey && !event.metaKey &&
          !event.shiftKey && !event.altKey);
        // Open before the browser follows the original #topic anchor.
        if (nativeClick) recordAction("tag_topic_select");
        if (nativeClick && articleDetails) articleDetails.open = true;
        followingTagClick = nativeClick &&
          anchor.getAttribute("href") !== window.location.hash;
      });
    }
    window.addEventListener("popstate", () => {
      if (followingTagClick) {
        followingTagClick = false;
        rememberQuery(); // Attach query to the newly-created #tag entry.
      } else {
        input.value = restoreQuery(); // Existing Back/Forward state owns this entry.
        update();
      }
    });
    window.addEventListener("hashchange", () => {
      if (!followingTagClick) return;
      followingTagClick = false;
      rememberQuery(); // Fallback when a browser only fires hashchange.
    });
  }
  panel.hidden = false;
  update();
  // Keep the full server-rendered directory open for no-JS readers and
  // direct #topic bookmarks. Fold it only on a clean, unfiltered JS visit.
  if (articleDetails && !normalize(input.value) && !window.location.hash) {
    articleDetails.open = false;
  }
})();
