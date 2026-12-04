---
title: "Running Several GitHub Pages Sites Solo: An Analytics Dilemma (Part 4 — Current State & Open Questions)"
description: "The merge happened too recently to claim it 'worked.' Closing the series with the current data snapshot and the questions I still don't have answers to."
date: 2026-09-18
modified: 2026-12-04
last_modified_at: 2026-12-04
tags: ["GA4", "Google Analytics", "Search Console", "Microsoft Clarity", "GitHub Pages", "SEO"]
permalink: /gh-pages-analytics-notes-4-open-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /gh-pages-analytics-notes-4-open-kr/
---

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 16px; border-radius: 4px; font-size: 0.95rem;">
  🌐 <strong>한국어 버전:</strong> Read the Korean version at <a href="/gh-pages-analytics-notes-4-open-kr/"><strong>애널리틱스 고민 노트 (한국어)</strong></a>.
</p>

<p style="background: rgba(120, 90, 0, 0.08); border-left: 4px solid #b8860b; padding: 10px 14px; margin-bottom: 24px; border-radius: 4px; font-size: 0.9rem;">
  📚 <strong>Series</strong> — <a href="/gh-pages-analytics-notes-1-problem-en/">Part 1: The Problem</a> · <a href="/gh-pages-analytics-notes-2-reasoning-en/">Part 2: Reasoning</a> · <a href="/gh-pages-analytics-notes-3-decision-en/">Part 3: The Decision</a> · Part 4 <strong>Current State &amp; Open Questions</strong> (this post) · <a href="/gh-pages-analytics-notes-5-followup-en/">Part 5: After a Naver #2 Placement and a Traffic Spike</a>
</p>

## To be clear upfront: this is not a validation

The merge is too recent, and there's no long enough before/after window or control group to compare against. So this post is not proof that "consolidating GA4 improved traffic or rankings." It's a snapshot of what's visible right now, plus a set of criteria I can use to check my own judgment later.

## The current snapshot

Splitting sessions by `hostName` in the merged GA4 property over the trailing 90 days looks roughly like this:

| Host | Sessions | Active users |
| :--- | :--- | :--- |
| saramjh.github.io | 672 | 651 |
| 127.0.0.1 (local testing) | 16 | 16 |
| localhost (local testing) | 1 | 1 |

These historical numbers show that the report separates production-host URLs from localhost rows. They do not classify the production-host sessions as human users; automation and short unengaged sessions remain possible. The snapshot alone also cannot measure the effect of the September property change.

### Original account check on 2026-11-20

The `blog` GA4 property has **one current web stream**, also named `blog` (measurement ID `G-4DYFKSNFBG`). Search Console lists the root HTTPS URL-prefix `https://saramjh.github.io/` as `siteOwner` and the Domain entry `sc-domain:saramjh.github.io` as `siteUnverifiedUser`. This resolves the present-day stream count and URL-prefix ownership question. It cannot reconstruct the September account state or confirm how individual tools send events and retain user identity across visits.

### December 4, 2026: two equal periods on one host

I queried the original `blog` GA4 property again, filtering for `hostName = saramjh.github.io`. The two non-overlapping periods are 14 days each in Asia/Seoul. They are not the same measurement as the [Google Search click report](/independent-tools-google-search-results-en/).

| GA4 metric | Nov 5–18 | Nov 19–Dec 2 |
| :--- | ---: | ---: |
| Sessions | 500 | 666 |
| Page views | 510 | 684 |
| Engaged sessions | 80 | 215 |

Sessions rose by **166 (33.2%)**, but the source mix changed unevenly. `naver / organic` increased from **17 to 121 sessions**, while `google / organic` fell from **44 to 24**. `bing / organic` went from 16 to 27. The mobile Naver source `m.search.naver.com / referral` went from 15 to 66, and **that referral traffic is not organic search**. In the later period, `(direct) / (none)` still accounts for **419 of 666 sessions (62.9%)**. The label does not identify the visitors or how each visit began.

These are **GA4 records for a shared hostname**, not a verified count of people reading this blog. Some independently built GitHub Pages tools use the same host, and automated traffic was not independently excluded. An engaged session does not prove comprehension or a successful repair. The Korean Epson guide path had 232 page-view events in the later period; its path-level session count cannot be added to the hostname total. These figures also cannot establish why a search ranking changed or whether anyone adopted a product.

The privacy-safe [aggregate JSON](/assets/data/dev-c143-ga4-hostname-20261204.json) lists the exact dates, metrics and source rows. Do not add it to the earlier 90-day snapshot above or to overlapping Search Console data.

## What I still don't know

- **Whether this actually affected SEO.** As noted in [Part 2](/gh-pages-analytics-notes-2-reasoning-en/), shared root-domain trust has never had a proven causal chain behind it. I'd need to watch Search Console's indexing and impression trends over months before I could say anything — and right now there's no basis to judge.
- **When to consolidate Clarity.** I deferred it because traffic is low right now, but I haven't set a concrete threshold for when to revisit that call.
- **How to manage more tools:** The current property has one web stream, not the roughly ten I had previously assumed. If I add more tools, I need to verify their actual tracking tags, event paths and reporting needs before deciding whether to create additional streams or properties. Traffic and data-threshold effects remain unmeasured.
- **Whether this problem is even specific to "solo developer, many small projects, one root domain."** A team running multiple products is a different situation, so I'd be cautious about generalizing this series' conclusions beyond that specific setup.

## For anyone in the same situation

If you're running several GitHub Pages project pages without custom domains, at minimum it's worth checking these three things on your own account:

1. Whether your custom-domain-free projects really do all sit under the same root domain (`https://<account>.github.io/<repo>/`)
2. Whether you're actually distinguishing "property" from "data stream" in GA4, or repeating my old habit of spinning up a new property every time
3. Whether the site-root **URL-prefix property** at `https://saramjh.github.io/` is verified. It covers same-host HTTPS project paths; a Domain property instead requires **DNS** control ([Google property coverage](https://support.google.com/webmasters/answer/34592?hl=en)).

This series doesn't hand you a definitive answer, but I think those three questions are worth checking for yourself regardless. If traffic grows or I learn something that changes the picture, I'll keep adding to this record.

← [Back to Part 1](/gh-pages-analytics-notes-1-problem-en/)

→ [Continue to Part 5: After a Naver #2 Placement and a Traffic Spike](/gh-pages-analytics-notes-5-followup-en/)
