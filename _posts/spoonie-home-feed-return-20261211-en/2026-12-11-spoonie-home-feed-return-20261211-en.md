---
title: "How Spoonie keeps your place after opening a recipe"
description: "Spoonie PR #65 restores a reader's position in a long home feed after a recipe visit. A live mobile Chrome check kept 30 loaded cards and made no extra feed-page requests on Back."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /spoonie-home-feed-return-20261211-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /spoonie-home-feed-return-20261211-ko/
tags: ["Spoonie", "Recipes", "Feed navigation", "History state", "React", "SWR"]
image: /assets/images/dev/spoonie-home-feed-return-20261211/spoonie-home-feed-return-en.png
image_width: 1200
image_height: 630
published: true
related_urls:
  - /spoonie-pwa-search-state-recovery-en/
  - /spoonie-public-cache-freshness-20261203-en/
seo:
  title: "Spoonie: returning to the same card in a long home feed"
  description: "Spoonie PR #65 preserves the visible card and loaded feed pages when returning from a recipe. A read-only mobile Chrome check kept 30 cards with no extra feed requests."
---

> 한국어판: [Spoonie 레시피를 보고 홈 피드의 같은 자리로 돌아오기](/spoonie-home-feed-return-20261211-ko/)

A recipe may be several pages down Spoonie's home feed. After opening it, the browser's Back button should return to the card you were reading. [Spoonie PR #65](https://github.com/saramjh/spoonie/pull/65), merged on 6 December 2026, restored that journey by keeping the loaded feed pages and remembering the visible card.

I checked the public [Spoonie home feed](https://spoonie.kr/) in anonymous mobile Chrome on 11 December. The test loaded 30 cards, opened a recipe at a scroll depth of 9,115px, then returned with Back. The card was 83px from the top before and after the visit. All 30 cards remained loaded, with **zero additional `optimized_feed_view` page requests on return**. This is the result of one browser run, not a measurement across Spoonie users.

<figure>
  <img src="/assets/images/dev/spoonie-home-feed-return-20261211/spoonie-home-feed-return-en.png" alt="A conceptual three-step Spoonie home-feed flow: browse several loaded cards, open a recipe, then return to the same card. One anonymous mobile Chrome run kept 30 cards, changed the offset by zero pixels, and made no additional feed-page requests." width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;">
  <figcaption>A diagram drawn from the original code path. It is not a screenshot of a member's feed or recipe.</figcaption>
</figure>

## Try the return journey

Open [Spoonie](https://spoonie.kr/) and scroll through several pages of recipes in the home feed. Open one of the recipes in the middle, read it, and press the browser's Back button. The same card should still be near its previous position. Selecting the Home navigation link explicitly is different: it starts the home feed at the top.

This is separate from my [November search-state fix](/spoonie-pwa-search-state-recovery-en/). Search keeps the query and chosen result tab in the URL. The home feed needs to remember where the reader was among already loaded cards.

## How the browser finds the same card

Previously, the home route revalidated feed caches after a `popstate` return. That could cause an unnecessary request while the reader was navigating back into a long list. The [merged PR #65 implementation](https://github.com/saramjh/spoonie/commit/7c7e7e7bfc8bb770322dd80081b7bead62b0194a) adds three steps.

1. Just before opening a detail route, `saveHomeReturn` writes an opaque token into the current `history.state` entry. It keeps Next.js's existing history data and stores the visible item ID, its viewport offset, scroll position and viewer identity in memory.
2. After Back, `beginHomeReturn` checks the same history entry and viewer. For a recent return within five minutes, `useSWRInfinite` can reuse the pages already in its viewer-scoped cache instead of requesting them again.
3. `SeamlessItemList` waits for the saved card to appear, then restores its viewport offset. Its attempt is bounded to about 1.2 seconds. User scrolling, typing or pointing interrupts the adjustment so it does not fight the reader.

The saved position belongs to the current browsing session and history entry. It is not a promise that a refreshed page or a different account will keep the same card. An explicit Home navigation still scrolls to the top.

## What the source and public site showed

[PR #65](https://github.com/saramjh/spoonie/pull/65) was merged on 6 December, and its [GitHub Actions navigation browser job](https://github.com/saramjh/spoonie/actions/runs/47601364909) succeeded. The original browser test covers both native browser Back and Spoonie's detail-page back button. It checks previously loaded pages and extra feed requests after the return.

The public homepage returned HTTP 200. Its deployed JavaScript contains the `spoonieHomeReturn` token and `data-home-feed-item` card markers, consistent with the merged implementation. The independent anonymous mobile Chrome run reproduced the expected outcome. Those observations do not establish a byte-for-byte link between the deployed assets and the exact Git merge SHA.

I did not run a signed-in two-account test in production or measure repeat visits, restoration rates across devices, or hosting costs. The [source references and read-only browser record](/assets/data/dev-spoonie-home-feed-return-20261211.json) contain the verified code paths, public asset hashes and test numbers.

My earlier [public caching article](/spoonie-public-cache-freshness-20261203-en/) describes how Spoonie avoids repeated server rendering. This change deals with navigation inside an already loaded home feed. Other work is linked from the [Spoonie project case](/portfolio/spoonie/).
