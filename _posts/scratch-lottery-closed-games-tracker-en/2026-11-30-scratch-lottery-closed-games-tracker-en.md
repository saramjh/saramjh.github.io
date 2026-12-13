---
title: "When a lottery game closes, its prize-claim history should not disappear"
description: "Two Texas Lottery games left the current-sales list and broke my three-game tracker. How I restored exact state validation, archived claims, and public updates."
date: 2026-11-30
modified: 2026-12-13
last_modified_at: 2026-12-13
tags: ["ScratchLottery", "Data integrity", "Web reliability", "Texas Lottery", "GitHub Actions"]
permalink: /scratch-lottery-closed-games-tracker-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /scratch-lottery-closed-games-tracker-ko/
published: true
image: /scratch-lottery-closed-games-tracker-en/tracker-20261130-og.png
image_width: 1200
image_height: 630
seo:
  title: "Why closed lottery games broke a tracker—and how I repaired it"
  description: "Two games left an official sales registry and stopped an automated refresh. ScratchLottery now distinguishes closed games while preserving their claim histories."
---

> 한국어: [판매가 끝난 복권 게임의 기록을 지키는 방법](/scratch-lottery-closed-games-tracker-ko/)

**I repaired the [ScratchLottery official prize tracker](https://saramjh.github.io/scratchLottery/#prizeTracker) after two of its three monitored Texas games left the lottery operator's current-sales list.** The change was [merged on November 30, 2026](https://github.com/saramjh/scratchLottery/pull/1), deployed through the original GitHub Pages workflow and verified on the public site. It kept the historical claim records rather than removing games that had stopped being sold.

The problem was not with the probability simulator. A game can stop selling tickets while prizes from previously sold tickets can still be claimed. Sales availability and historical claim records are different kinds of data.

![Original ScratchLottery prize-tracker screen showing a current Texas game, two closed games and the official snapshot date.](/scratch-lottery-closed-games-tracker-en/tracker-20261130-og.png)

*Source-backed local rendering of the original release code, not evidence of an individual visitor session.*

## A missing current-game row stopped every refresh

The updater originally required every monitored game to appear in the [Texas Lottery current scratch-off list](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/all.html). On November 18, two games had left that list. The job raised **“Game 2751: current-games entry not found”** and stopped before all three games could be refreshed.

The [original November 29 GitHub Actions log](https://github.com/saramjh/scratchLottery/actions/runs/46272444133) confirms that exception. The daily job **failed 12 consecutive times, November 18–29**. That also left the remaining active game without a new snapshot.

The operator's [closed-games register](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/expired.html) showed what had changed.

| Game | Official sales status checked November 30 | Last day to redeem |
| --- | --- | --- |
| Houston Texans, #2755 | Listed as current | Not stated by the current-games list |
| Azulejos, #2751 | Closed November 18, 2026 | May 17, 2027 |
| 50X The Cash, #2712 | Closed November 18, 2026 | May 17, 2027 |

The [Azulejos official detail page](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/details.html_252698620.html) still provided prize-claim totals dated November 28. Dropping that game because sales ended would have removed valid history.

## The repair separates state from historical validity

I updated the source checker to locate each exact game number in the current registry or, if absent, in the closed-games registry. A closed entry must match the expected game name, a valid closure date, and a later redemption deadline. Missing, duplicated or contradictory entries still fail instead of being silently classified.

Once status is resolved, the updater reads the original per-game prize-claim page. A source date older than the latest saved date is rejected. The interface now identifies current and closed games, and shows the official closing and redemption dates next to closed games with a source link.

All **45 previously recorded snapshots per game** were compared with the original repository history and preserved. The November 28 snapshot was appended to each game, bringing every history to **46 snapshots**. November 28 is the official source-data date; November 30 is the software release date.

## Verification and a remaining limit

The fix added eight Python regression tests for registry classification, invalid entries, dates and history retention. The existing site, mathematics, architecture and navigation checks passed. The public layout was checked in a headless browser at **320, 390, 768 and 1440px**, with no JavaScript errors or horizontal overflow. Running the updater against the same input a second time made no further file changes.

[PR #1](https://github.com/saramjh/scratchLottery/pull/1) passed the original GitHub CI. The [main-branch Pages run](https://github.com/saramjh/scratchLottery/actions/runs/46351842898) built and deployed successfully. Independent public readbacks of the homepage, JSON data and sitemap returned HTTP 200, with one current game and two closed games.

**Follow-up verified December 1, 2026:** The original [November 30 scheduled run](https://github.com/saramjh/scratchLottery/actions/runs/46438721548) and [December 1 scheduled run](https://github.com/saramjh/scratchLottery/actions/runs/46667717725) both completed successfully, including the refresh and deploy jobs. The [public tracker data](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json) now has **48 snapshots per game** and an official source-data date of **November 30**. This confirms the first two scheduled updates after the fix; it does not establish the outcome of future runs.

**Status checked December 3, 2026:** The [December 2 scheduled refresh](https://github.com/saramjh/scratchLottery/actions/runs/46903357027) generated updated files and passed validation, but GitHub rejected the final push to `main` with `fatal error in commit_refs_rules`. The deploy job did not run. At this check, the [public JSON](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json) still contained **48 snapshots per game**, with **November 30** as its latest official data date. The visible repository rules did not establish why the push was rejected. Check the source date shown in the tracker before using its claim totals.

**Follow-up checked December 4, 2026:** The [December 3 scheduled run](https://github.com/saramjh/scratchLottery/actions/runs/47127317318) completed the refresh, validation, commit and Pages deployment. The [public JSON](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json) now contains **49 snapshots for each of the three games**, with **December 2, 2026** as the latest official `sourceDate`. The file’s `updatedAt` is **December 3, 2026, at 14:30 UTC**. This confirms a subsequent successful publication after the December 2 failure. The cause of that earlier push rejection remains unknown.

**Follow-up checked December 13, 2026:** I verified the original GitHub Actions runs from [December 4](https://github.com/saramjh/scratchLottery/actions/runs/47353506843) through [December 12](https://github.com/saramjh/scratchLottery/actions/runs/48985224944). Both `refresh` and `deploy` succeeded in **nine consecutive daily runs**. The [public JSON](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json) now preserves **58 snapshots for each of three games**. Its latest official `sourceDate` is **December 11**, and `updatedAt` is **December 12, 14:24 UTC**. The published JSON matches the original GitHub `main` file. I still cannot establish the underlying cause of the earlier rejected push. These receipts verify nine updates and deployments, not a user count or the outcome of future runs.

## Why this matters beyond a lottery tracker

An item leaving an *active* catalogue is not proof that its historical record is invalid. Products are discontinued, documents expire, and observations move into archives. A reliable collector needs to distinguish **whether an item is currently available**, **whether its older records remain valid**, and **whether the source is still updating those records**.

[ScratchLottery](https://saramjh.github.io/scratchLottery/) is a free browser simulation, not a ticket seller. The tracker describes published claims, not the chance of winning on a physical ticket still available to buy. The related [simulator case study](/scratch-lottery-simulation/) and [interactive probability lesson](https://saramjh.github.io/scratchLottery/math/) explain the difference.

Primary sources: [original source fix](https://github.com/saramjh/scratchLottery/pull/1) · [Texas current games](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/all.html) · [Texas closed games](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/expired.html) · [live tracker](https://saramjh.github.io/scratchLottery/#prizeTracker).
