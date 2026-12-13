---
title: "RichChecker: measuring finished analyses after search discovery"
date: 2026-12-02
modified: 2026-12-13
last_modified_at: 2026-12-13
permalink: /richchecker-organic-completion-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /richchecker-organic-completion-ko/
tags: ["RichChecker", "Google Analytics", "Product Measurement", "Browser Engineering"]
description: "RichChecker GA4 measurements: 12 finished analyses in late November, 8 in early December, and 27 more recorded on December 5-9, 2026."
image: /rich-face-test/rich-face-test-preview.png
image_width: 472
image_height: 900
seo:
  title: "RichChecker: 27 more completed analysis events, Dec 5-9"
  description: "RichChecker GA4 recorded 27 more result completions on Dec 5-9, 21 classified as Organic Search. Original report windows remain separate."
---

# RichChecker: did the app get beyond the opening screen?

한국어: [RichChecker 검색 유입 후 분석 완료 기록](/richchecker-organic-completion-ko/)

From **November 25–29, 2026**, [RichChecker KR](https://saramjh.github.io/richChecker/) recorded **12 `analysis_complete` events** in its first-party Google Analytics 4 property. GA4 reported **7 active users on that event** and assigned those events to the **Organic Search** channel.

I had previously measured Google Search clicks to the app. Here, I checked whether its own browser code recorded completed face-comparison results.

## What the original app recorded

I queried the `richTester` GA4 property by event name, using the exact page path `/richChecker/` and hostname `saramjh.github.io` for the five-day period.

| Event | Event count | GA4 active users on the event |
| :--- | ---: | ---: |
| `app_entry` | 19 | 10 |
| `photo_picker_opened` | 18 | 9 |
| `upload_started` | 16 | 8 |
| `analysis_started` | 16 | 8 |
| `analysis_complete` | **12** | **7** |
| `analysis_error` | 4 | 2 |

In the GA4 channel breakdown, app entries, uploads, analysis starts, completions and errors were all assigned to **Organic Search**. The numbers are event counts, not six successive groups of distinct people. An active-user value cannot be summed across the rows.

The [first-party JavaScript](https://github.com/saramjh/richChecker/blob/0dbd6b1406028da51ca062356385fad9e2db61c3/js/script.js#L935-L964) fires `analysis_started` when processing begins. [`analysis_complete` fires after the result UI is rendered](https://github.com/saramjh/richChecker/blob/0dbd6b1406028da51ca062356385fad9e2db61c3/js/script.js#L1084-L1101). The code also prevents logging both completion and error for the same active attempt. This gives me a more specific signal than a page view.

## What the search clicks tell me separately

The same dates in my original **Google Search Console** URL-prefix property show **10 clicks and 25 impressions** for the app URL. Search Console reports clicks from Google Search. GA4 Organic Search can include other search engines, and one browser session may generate several events. I cannot match the ten clicks to twelve completion events.

Nor is **12 ÷ 16** a verified completion rate. Event logging and repeated attempts do not establish a single deduplicated cohort.

The [earlier 37-day report](/independent-tools-google-search-results-en/) documented search visibility for several tools. This observation adds a result-stage measurement for one application.

## Developer contribution and limits

I built RichChecker as a browser-based comparison of six facial proportions against a 47-person Korean reference sample. The [existing product guide](/rich-face-test-en/) explains the comparison and photo-format recovery. It is for entertainment; the result does not predict wealth or personality.

For this period I can report **12 recorded result-completion events**, and explain exactly where they arise in the code. The original GA4 property is private, and I cannot rule out developer testing or automated traffic; **7 GA4 active users are not seven independently verified humans**. Repeat use, satisfaction and paid adoption were not measured.

I published the [aggregate counts and report scope as JSON](/assets/data/dev-richchecker-organic-completion-20261125-29.json), with no visitor identifiers or uploaded photos. The [original instrumented code](https://github.com/saramjh/richChecker/blob/0dbd6b1406028da51ca062356385fad9e2db61c3/js/script.js) is publicly readable.

## December 5 follow-up: results after the first measurement window

The original five-day report ended on November 29. I checked the same `richTester` GA4 property for **November 30–December 3, 2026**, filtering `analysis_complete` to `saramjh.github.io` and `/richChecker/`. It recorded **8 more completion events** and **5 GA4 active users on that event**. GA4 attributed **7 events to Organic Search** and **1 to Direct**.

The events were recorded on November 30 (1), December 1 (5), and December 3 (2). This four-day window does not overlap the 12 events above, so the two windows contain **20 completion events in total**. That is an event count, not 20 distinct people or independently verified successful user sessions. The GA4 active-user counts for the two windows must not be added; a person could appear in both. Search-channel attribution cannot be matched one-to-one to Google Search Console clicks, and I have not separated developer tests or automated traffic from human use.

The [new aggregate JSON](/assets/data/dev-richchecker-analysis-completion-20261130-1203.json) records the exact date range, property, hostname, page path and channel breakdown without visitor identifiers or uploaded photos.

## December 10 follow-up: 27 more recorded completions

I checked **December 5–9, 2026** in the same original `richTester` GA4 property, using the hostname `saramjh.github.io` and page path `/richChecker/` to exclude other apps on the shared host.

GA4 recorded **28 `analysis_started` events**, **27 `analysis_complete` events**, and **1 `analysis_error` event**. For the completion event, GA4 reported **15 `totalUsers`**. Its channel breakdown assigned **21 completion events to Organic Search**, 4 to Direct, 1 to Referral, and 1 to Unassigned.

| Date (Korea time) | Started | Completed | Errors |
| :--- | ---: | ---: | ---: |
| December 5 | 5 | 5 | 0 |
| December 6 | 9 | 8 | 1 |
| December 7 | 4 | 4 | 0 |
| December 8 | 2 | 2 | 0 |
| December 9 | 8 | 8 | 0 |
| **Total** | **28** | **27** | **1** |

The earlier windows recorded **12 completions on November 25–29** and **8 on November 30–December 3**. The new five-day window does not overlap either. There was no event row returned for December 4 in this query; that is not proof that nothing happened that day.

The app sends `analysis_complete` after rendering its result screen. The 27 recorded events therefore show that the instrumented result-generation path was reached. They do not identify 27 different people. GA4's `totalUsers` is a measurement, not independent verification of 15 humans, and its Organic Search classification cannot be matched to Google Search Console clicks. Repeated attempts, developer tests, and automated traffic have not been separated, so **27 ÷ 28 is not a validated user completion rate**.

The [aggregate December 5–9 event data](/assets/data/dev-richchecker-analysis-completion-20261205-09.json) includes the source scope and daily counts. It contains no uploaded photos or visitor identifiers.

## December 13 follow-up: eight more completion events on December 10–12

I checked the same `richTester` GA4 property for the next reporting window. On **December 10–12, 2026**, the `/richChecker/` page on `saramjh.github.io` recorded **8 `analysis_started` events and 8 `analysis_complete` events**. These dates do not overlap the December 5–9 figures above.

| Date (Korea time) | Started | Completed |
| :--- | ---: | ---: |
| December 10 | 3 | 3 |
| December 11 | 2 | 2 |
| December 12 | 3 | 3 |
| **Total** | **8** | **8** |

GA4 classified four completion events as **Organic Search** and four as **Unassigned**. The report returned no `analysis_error` rows. That does not establish that no errors occurred or that the completion rate was 100%. Eight events are not eight distinct people, and I have not separated repeat attempts, developer tests or automated traffic.

The [December 10–12 aggregate data](/assets/data/dev-richchecker-analysis-completion-20261210-12.json) records the query scope and daily counts without visitor identifiers or uploaded photos.
