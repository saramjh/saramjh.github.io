---
layout: project
portfolio_ui: true
last_modified_at: 2026-12-11
title: "Spoonie | Project case study"
description: "A cooking-oriented web product exploring useful recipe discovery, personal recipe records, and community participation."
slug: spoonie
order: 4
name: Spoonie
subtitle: A social cooking and recipe project
field: Consumer product / content design
summary: A cooking-oriented web product exploring useful recipe discovery, personal recipe records, and community participation.
archive_description_ko: "레시피를 찾고 인분을 조절하며, 직접 만든 요리 기록을 참고한 원본 레시피와 연결하도록 설계한 요리 서비스입니다."
archive_search_terms:
  - '레시피 검색'
  - '요리 기록'
  - '인분 조절'
  - '레시피드'
  - '집밥 레시피'
image: /assets/images/portfolio/spoonie-desktop.jpg
image_alt: Screenshot of the Spoonie cooking and recipes homepage
site_url: https://spoonie.kr/
writing_url: /spoonie-bookmark-privacy-boundary-en/
status: Product in development
stack:
  - Next.js 16
  - React 19
  - TypeScript
  - Supabase
  - Vitest
---
## The problem

A community is difficult to build before users can consistently find something worth returning for. For a cooking product, useful recipes must precede some social features.

## What I am exploring

Spoonie combines recipe discovery, recipe books, and community-oriented cooking records. Recent product decisions have focused on recipe usefulness and responsible curation rather than growth claims.

## Recent product work

On December 6, 2026, [Spoonie PR #65](https://github.com/saramjh/spoonie/pull/65) fixed a separate home-feed history-return problem. A recent same-viewer browser Back action can keep previously loaded cards and the original visible card offset. In one read-only mobile Chrome check on December 11, 30 cards remained, the original card offset differed by 0px and there were no additional optimised feed-page requests. This is one browser observation, not a retention metric. The [English case study](/spoonie-home-feed-return-20261211-en/) and [Korean walkthrough](/spoonie-home-feed-return-20261211-ko/) explain the source and verification. Search URL state remains a separate feature.

On November 16, 2026, I fixed Spoonie's search-state restoration and Home Screen update checks. Search queries and selected tabs now persist in the URL when a reader opens a recipe and returns with Back. Results show the loaded count as soon as the first page arrives, then use N+ while more pages remain. Installed Home Screen apps check for service-worker updates after registration, when the browser comes online, on `pageshow` and when the app returns to the foreground; checks are limited to once per minute. Read the [Korean case study](/spoonie-pwa-search-state-recovery-ko/) or the [English case study](/spoonie-pwa-search-state-recovery-en/) for the implementation and browser tests. The regressions passed in remote Chromium; no physical iPhone verification or usage-impact measurement was recorded.

The [English November navigation record](/spoonie-rsc-prefetch-20261119-en/) and [Korean record](/spoonie-rsc-prefetch-20261119-ko/) document PRs #48–50. In that November version, [PR #48](https://github.com/saramjh/spoonie/pull/48) used hover or keyboard-focus recipe prefetch, [PR #49](https://github.com/saramjh/spoonie/pull/49) stopped prefetch during touch scrolling, and [PR #50](https://github.com/saramjh/spoonie/pull/50) retired two legacy Netlify schedules. The December [PR #60](https://github.com/saramjh/spoonie/pull/60) later removed speculative hover/focus prefetch from the shared `IntentLink`. The older post now carries this dated correction.

On December 3, 2026, five further merged changes ([PRs #57–61](https://github.com/saramjh/spoonie/pull/61)) separated cacheable public Topic, partner and account-entry HTML from private state, then strengthened cache invalidation after author changes. PR #59's 1,800-second fallback was reverted to 600 seconds by PR #60, and PR #61 restored a bounded retry path for transient invalidation failures. The [English cache and freshness case](/spoonie-public-cache-freshness-20261203-en/) and [Korean walkthrough](/spoonie-public-cache-freshness-20261203-ko/) cover this distinct implementation, original source and anonymous live page checks. Actual Netlify Functions savings and authenticated production edit outcomes remain unverified.

## Making serving adjustments readable

On December 2, 2026, [PRs #54–56](https://github.com/saramjh/spoonie/pull/56) improved the way Spoonie shows scaled ingredient amounts: compact kitchen fractions, explicit approximations when rounding, and `아주 조금` for amounts too small to express meaningfully. I checked the public recipe adjustment preview at 390px and 1440px in Chrome. The calculation and stored ingredient values were not changed by these display-only fixes. The measured effect on actual cooking or repeat use is unknown. Read the [English case study](/spoonie-recipe-amount-readability-en/) or [Korean walkthrough](/spoonie-recipe-amount-readability-ko/).

## An outside directory listing

On October 25, 2026, [Web Apps Directory catalogued Spoonie](https://webapps.directory/directory/spooniespoonie). The entry links to the live Korean-language service and describes recipe search, serving adjustments and cooking records. I built those features around the Recipe and Recipeed workflow so a visitor can find a dish and keep a record of cooking it. Referral traffic and repeat use from the directory have not been measured.

The development case and original source are available in [English](/spoonie-webapps-directory-en/) and [Korean](/spoonie-webapps-directory-ko/).

## Engineering and editorial decisions

- Keep source credit for curated recipes visible.
- Produce original explanatory text rather than copying creators' directions.
- Reuse imagery only with appropriate permissions.
- Separate product hypotheses from validated user behaviour.

## Keeping private recipes out of other accounts

A recipe can become private while another viewer still has a cached copy of its public details. In [PR #38](https://github.com/saramjh/spoonie/pull/38), I updated those caches when visibility changes. The author's private recipe book keeps the post while public and other-viewer caches drop it. Save responses that arrive after an account switch stay tied to the account that started the request.

The earlier [PR #37](https://github.com/saramjh/spoonie/pull/37) separated viewer-specific likes and bookmarks. The cache changes in PR #38 cover a different point in the flow: privacy changes and delayed account responses. Both fixes are merged, and the production recipe route was checked against PR #38's deployed browser assets. Authenticated cross-account use in production and audience retention have not been measured.

Read the implementation note in [English](/spoonie-privacy-cache-transition-en/) or [Korean](/spoonie-privacy-cache-transition-ko/). The [viewer-cache follow-up](/spoonie-viewer-cache-isolation-en/) has the earlier source and tests.

## Keeping raw bookmark relationships private

[PR #39](https://github.com/saramjh/spoonie/pull/39) adds a database-level boundary for bookmark records. It removes the broad `All users can view bookmarks` SELECT policy and revokes SELECT from PostgreSQL's `anon` role. The authenticated `Users can manage their bookmarks` policy remains owner-scoped, with `user_id = auth.uid()` in both `USING` and `WITH CHECK`.

On November 15, 2026, the production migration ledger contained version `20261113054444`. RLS was enabled, `anon` had no SELECT privilege, authenticated CRUD privileges remained, and a read-only anonymous REST HEAD request returned HTTP 401. The public `/recipes` route returned HTTP 200. A production two-account session-switching test remains unrun.

Read the [English implementation note](/spoonie-bookmark-privacy-boundary-en/) or [Korean implementation note](/spoonie-bookmark-privacy-boundary-ko/).

## Finding recipes beyond the first page

The earlier search returned up to twenty combined Recipe and Recipeed matches. In [PR #31](https://github.com/saramjh/spoonie/pull/31), I changed the two result types to request separate pages from the server. Each shows up to twenty items at a time and offers a way to request more when additional matches exist. The ordering preserves different authors’ recipes even when they share a title. The reference picker now uses a separate ten-item paged search.

The [public search page](https://spoonie.kr/search) serves the updated controls. This verifies the shipped interface, not a measured change in recipe discovery or reader retention. See the implementation notes in [English](/spoonie-search-discovery-en/) or [Korean](/spoonie-search-discovery-ko/).

## A public recipe with a real poll

I added a structured poll to a published Spoonie Recipe. The [public example](https://spoonie.kr/recipes/6eaa37a1-6c0f-4841-aadd-7a2d980fbdbf) returns the question, available choices and recorded totals as server-rendered data. [PR #19](https://github.com/saramjh/spoonie/pull/19) documents the initial curator Recipe implementation and its access controls.

I then extended the same data model and poll interface to optional member-authored Recipe and Recipeed posts in [PR #20](https://github.com/saramjh/spoonie/pull/20). The original repository documents **Next.js 16, React 19, TypeScript, Supabase and Vitest**. This is a verifiable implementation record; an authenticated member's complete production create-and-vote journey has not been independently tested here.

Read the developer's notes in [English](/spoonie-live-polls-en/) or [Korean](/spoonie-live-polls-ko/), with original code links and a diagram of the aggregate-only public response.

The earlier [author-header case study](/spoonie-author-header-consistency-en/) ([Korean](/spoonie-author-header-consistency-ko/)) covers a separate Recipe and Recipeed detail-page change.
