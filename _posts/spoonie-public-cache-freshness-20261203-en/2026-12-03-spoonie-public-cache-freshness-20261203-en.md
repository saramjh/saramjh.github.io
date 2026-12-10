---
title: "Cache Spoonie's public pages without caching private reader state"
description: "Spoonie public caching and edit freshness, with a December 11 source check of detail snapshot reuse and conditional Edge caching in PRs #63–64."
date: 2026-12-03
modified: 2026-12-11
last_modified_at: 2026-12-11
tags: ["Spoonie", "Next.js", "Performance", "Netlify"]
permalink: /spoonie-public-cache-freshness-20261203-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /spoonie-public-cache-freshness-20261203-ko/
image: /assets/img/dev/spoonie-cache-freshness-20261203/spoonie-public-cache-freshness-en.png
image_width: 1200
image_height: 630
published: true
seo:
  title: "Spoonie: cache public pages while keeping edits fresh"
  description: "Spoonie PRs #57–64 cover public HTML caching, detail-read reuse and conditional Edge verification. No verified Edge hit was observed for the tested topic."
---

> 한국어판: [Spoonie 공개 페이지는 재사용하고, 수정된 레시피는 갱신하기](/spoonie-public-cache-freshness-20261203-ko/)

Spoonie does not need to render the same public recipe or topic page from scratch for every visitor. But making a page cacheable brings a second responsibility: account-specific state must stay private, and a change from public to private must not leave an old copy available longer than necessary. **Five changes merged on December 3, 2026** addressed that boundary, from [PR #57](https://github.com/saramjh/spoonie/pull/57) through [PR #61](https://github.com/saramjh/spoonie/pull/61).

<figure>
  <img src="/assets/img/dev/spoonie-cache-freshness-20261203/spoonie-public-cache-freshness-en.png" alt="Source-based Spoonie architecture map: public topic and partner pages use reusable HTML; account entry uses a public shell with session state in the browser; author edits trigger cache invalidation with one bounded transient-error retry." width="1200" height="630" loading="lazy" style="display:block;width:100%;height:auto;">
  <figcaption>A diagram of the merged code paths, not a chart of measured Netlify function savings.</figcaption>
</figure>

## Where anonymous visits still needed server rendering

The December 3 baseline showed that public [topic pages](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D), [creator information](https://spoonie.kr/partners/creators), and brand information returned `private, no-store` responses even to anonymous visitors. Topic rendering depended on request search parameters; partner landing pages also performed server-side account checks.

[PR #57](https://github.com/saramjh/spoonie/pull/57) separated the first public topic data and metadata from query-specific interactions. Changing `?tab=post` or `?page=2` now uses the existing public data path in the browser instead of requiring another Next.js server-component navigation. The partner information pages serve public HTML while account-specific onboarding state stays behind the existing session-aware path. The public routes remain in place.

[PR #58](https://github.com/saramjh/spoonie/pull/58) addressed four more anonymous entry routes: `/login`, `/signup`, `/forgot-password`, and `/reset-password`. Each now has a static public entry shell. Existing client-side session handling still decides safe return destinations and signed-in redirects. Private account data is not put into the shared public markup.

## A longer cache interval was the wrong final answer

[PR #59](https://github.com/saramjh/spoonie/pull/59) initially raised the public Recipe and Topic incremental regeneration interval from 600 to 1,800 seconds. That could reduce how often an unchanged page is regenerated, but also made the freshness fallback longer if an edit did not invalidate the page correctly.

[PR #60](https://github.com/saramjh/spoonie/pull/60) restored **600 seconds** for both routes. I checked the current source: `src/app/recipes/[id]/page.tsx` and `src/app/topics/[tag]/page.tsx` both declare `revalidate = 600`. That is the retained implementation, not the intermediate 1,800-second experiment.

The same PR removed speculative hover/focus React Server Component prefetching from the shared `IntentLink`. This supersedes one part of my [November 19 navigation write-up](/spoonie-rsc-prefetch-20261119-en/): the hover-preload behaviour recorded there was accurate for PRs #48–49, but the current shared link uses `prefetch={false}`. Normal link navigation and keyboard access remain part of the regression checks.

## An author edit must still have a path to clear an old public page

Another optimisation in PR #60 skipped invalidation for private-only edits and deletes. It exposed a risk: if an earlier public-to-private update failed to clear a cached public page, a later private edit would no longer try again.

[PR #61](https://github.com/saramjh/spoonie/pull/61) restored that invalidation opportunity on author save/delete paths. The shared helper makes **one additional attempt** for a network failure, HTTP 429, or a 5xx response. It does not retry a 4xx authentication or validation rejection, and it reports a persistent failure without turning a successful database save into a false save error. This improves the recovery path; it is not a guarantee that every cached copy disappears immediately.

## What I verified

All five PRs are merged in the original Spoonie repository, with passing GitHub checks and Netlify Deploy Previews. PR #61 passed 471 Vitest tests and six additional unused-image safety checks. On December 3, read-only HTTP requests to public [topic](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D), [partner](https://spoonie.kr/partners/creators), and [login](https://spoonie.kr/login) routes returned HTTP 200 with public cache headers. Anonymous Chrome checks at 390px and 1440px loaded those pages without JavaScript errors or horizontal overflow.

**The change in billable Netlify Functions calls is not measured.** A response cache header does not establish the number of server executions. I also did not perform a signed-in production publish, edit, delete, or privacy change. The evidence covers the merged implementation, its tests, and the public read-only behaviour.

## Original changes and related reading

- [PR #57: public topic and partner cache boundaries](https://github.com/saramjh/spoonie/pull/57) · [merge commit](https://github.com/saramjh/spoonie/commit/ee22160d309a3f455c4b264c197f7e7f2dca6925)
- [PR #58: cacheable public auth-entry shells](https://github.com/saramjh/spoonie/pull/58) · [merge commit](https://github.com/saramjh/spoonie/commit/3f61077f64c7a16b67ebc54bc0ad4d89cfc4dd64)
- [PR #59: the ISR interval experiment](https://github.com/saramjh/spoonie/pull/59) · [merge commit](https://github.com/saramjh/spoonie/commit/ac19bec0da36dd56fb8bc80c415c3720a7fef582)
- [PR #60: restored interval and removed speculative prefetch](https://github.com/saramjh/spoonie/pull/60) · [merge commit](https://github.com/saramjh/spoonie/commit/4d8bc70f1928f4649563d9521e285ebb830a001a)
- [PR #61: retry transient invalidation failures](https://github.com/saramjh/spoonie/pull/61) · [merge commit](https://github.com/saramjh/spoonie/commit/296dd4e5a0850cb025e05144efa606322ac2fce8)
- [Spoonie project case study](/portfolio/spoonie/) · [The earlier navigation change](/spoonie-rsc-prefetch-20261119-en/) · [Readable recipe quantities](/spoonie-recipe-amount-readability-en/)


## December 4 follow-up: stop fetching the same public topic four times

Caching a public page does not by itself remove repeated database queries when the page is generated or refreshed. [Spoonie PR #62](https://github.com/saramjh/spoonie/pull/62), merged on December 4, addressed that remaining work. The topic page now **shares one anonymous public data snapshot** across its metadata, recipe and post totals, and initial item lists instead of asking for the same inventory separately.

The original PR's read-only data comparison recorded **four Supabase requests becoming one** for each of three topics: '집밥', '한식', and '1~2인분'. The comparison also checked that item IDs, ordering and author labels were preserved. Those are source-query counts for three test topics, **not** evidence of a 75% reduction in site-wide database load or hosting charges.

The same change retained invalidation of a deleted item's former topic tags, with tests for authorization boundaries and excessive fan-out. It also introduced a narrowly scoped Netlify Edge rule that returns 404 for particular public detail/topic URLs containing encoded backslashes before they reach the Next.js handler. Ordinary topic paths and query-string navigation remain outside that rule.

The [GitHub checks for PR #62](https://github.com/saramjh/spoonie/actions/runs/47272580973) and the [Netlify Deploy Preview](https://deploy-preview-62--spoonie-web.netlify.app/topics/%ED%95%9C%EC%8B%9D) were available. On December 4, read-only requests to the [live Korean-food topic](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D) and its Preview both returned HTTP 200. **I could not independently bind the live production deployment to PR #62's exact merge SHA or measure a change in billable Netlify Functions or Edge executions.** The verified outcome here is the merged source and its checks, the documented three-topic query comparison, and the publicly reachable pages.

- [PR #62: fewer public topic queries and malformed-route handling](https://github.com/saramjh/spoonie/pull/62) · [merge commit](https://github.com/saramjh/spoonie/commit/3bae8e357091921cddbb5e67be8f95419c3c5eff)


## December 11 follow-up: a shared detail read and the conditions for an Edge hit

[PR #63](https://github.com/saramjh/spoonie/pull/63), merged on December 5, shares an anonymous public item read between metadata and page rendering for Recipes and Recipeed posts. React's render-scoped `cache` avoids repeating that item request within one render. It does not extend ISR freshness or cache a signed-in reader's state. The original instrumented Next server recorded one item REST request per render. Including other requests, the recipe example made six, and the post example made seven with comments. These are local test counts, not production hosting measurements.

[PR #64](https://github.com/saramjh/spoonie/pull/64), merged the same day, adds conditional Netlify Edge reuse of canonical anonymous topic documents. Requests with cookies, authorisation, query parameters or RSC navigation bypass this route. Eligible snapshots contain at most 12 complete public items and 128 KiB of JSON. Before returning saved HTML, the Edge function compares its SHA-256 fingerprint with a fresh public snapshot. If that check fails, Next.js handles the request normally. The 12-hour internal Edge lifetime and existing 600-second ISR fallback are separate settings.

I checked the public responses on December 11. Two anonymous requests to the live [Korean-food topic](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D) returned HTTP 200. Neither included `x-spoonie-topic-cache: hit-verified`, the header for a validated hit. Two requests to the [original PR #64 Deploy Preview](https://deploy-preview-64--spoonie-web.netlify.app/topics/%ED%95%9C%EC%8B%9D) returned HTTP 200 with `x-spoonie-topic-probe: miss:marker`. No eligible snapshot marker appeared for that preview request. The response alone does not establish which condition prevented it.

**I did not observe a verified Edge cache hit for this topic.** Source merges and passing CI establish the implementation. They do not establish a production hit across topics, nor does this sample prove a general failure. Netlify Functions savings and Supabase egress changes were not measured. The [first-party source and read-only HTTP record](/assets/data/dev-spoonie-cache-pr63-pr64-native-readback-20261211.json) separates original code from observed responses.

- [PR #63 merge commit](https://github.com/saramjh/spoonie/commit/599c20b595a29c47c4fcb11dfa9366cf570392e6) · [original CI](https://github.com/saramjh/spoonie/actions/runs/47463699836)
- [PR #64 merge commit](https://github.com/saramjh/spoonie/commit/f9b775bc66426c427ed750ecae22a2c0c1ccb0d5) · [original CI](https://github.com/saramjh/spoonie/actions/runs/47485577249)
