---
title: "Testing overnight shifts and historical hourly rates in Sigub"
description: "A source-backed look at how Sigub tests shifts across midnight, rest policies, effective-date wage rates and previously saved pay records."
date: 2026-12-05
tags: ["Sigub", "Wage Calculator", "Software Testing", "Payroll", "Frontend Engineering"]
permalink: /sigub-payroll-boundaries-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /sigub-payroll-boundaries-ko/
image: /assets/images/portfolio/sigub-desktop.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "Sigub payroll tests: overnight shifts and rate history"
  description: "How Sigub's source tests cover midnight crossings, configured breaks, rate effective dates and stored historical pay."
---

> 한국어판: [시급이요: 자정을 넘는 근무와 과거 시급을 계산할 때 검사할 것](/sigub-payroll-boundaries-ko/)

A useful wage record should still make sense when someone opens it months later. The December 3, 2026 source changes to [Sigub](https://sigub.kr/), my hourly-pay and work-record app, cover shifts across midnight, configured breaks, dated hourly rates and saved pay amounts. The examples below come from [the project's published test cases](https://github.com/saramjh/szwagecalc/tree/b11ce3e588e77b41501269e05d09113bf724f729/src/utils). They are test fixtures, not actual workers' pay records.

<figure>
<img src="/assets/images/portfolio/sigub-desktop.jpg" alt="Earlier Sigub sign-in screen with pay calculation, work-record management, income insights and a Google sign-in button" width="1440" height="900" loading="lazy" style="width:100%;height:auto;">
<figcaption>An existing Sigub portfolio screenshot. The calculation examples below are taken from the December source tests, rather than this image.</figcaption>
</figure>

## A shift can cross midnight

Someone working from 23:00 to 02:00 has a three-hour shift. Simply subtracting two clock readings would give the wrong answer. Sigub's [`getShiftDurationMinutes` test](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/time.test.js) expects **180 minutes** for `23:00 → 02:00` and **780 minutes** for `20:00 → 09:00`.

The calculation also needs minute-level precision. In [`payroll.test.js`](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/payroll.test.js), one minute between 09:00 and 09:01 at a fixture rate of 10,320 won per hour produces **172 won** when breaks are disabled. The rate is a test input; it does not describe a reader's contract.

## Rest time comes from the recorded policy

Sigub's default-policy test assigns 30 minutes of rest to a four-hour shift and 60 minutes to an eight-hour shift. For a 13-hour interval from 20:00 to 09:00, the configured 60-minute break leaves 12 calculated working hours. The [break-time tests](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/breakTime.test.js) also distinguish paid and unpaid breaks, preserve custom schedules and handle an older saved default policy.

These calculations depend on the times and policies recorded in the app. The records alone cannot establish which breaks actually occurred or whether a particular legal allowance must be paid.

## Keep the rate that applied on the work date

The [rate-history tests](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/rateLookup.test.js) use this sample timeline:

| Work-record date | Hourly rate in the test |
| --- | ---: |
| 2026-06-30 | 10,320 won |
| 2026-07-01 | 11,000 won |

The earlier rate includes its last effective day; the new rate applies from the next day. A separate case checks that overlapping rate records do not silently select an arbitrary value.

A historical record also needs protection from unrelated edits. One [`payroll.test.js` case](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/payroll.test.js) keeps a saved amount of **12,345 won** when only the record's notes change. Recalculating that old shift using today's settings would alter the meaning of the original record.

## What was released

The examples come from the [December 3 payroll source change](https://github.com/saramjh/szwagecalc/commit/77acce7e15355301e6213b17bd38ebe9658a5a11) and related tests in the original Sigub repository. The corresponding [GitHub Pages deployment](https://github.com/saramjh/szwagecalc/actions/runs/47122773267) succeeded that day, and the public entry page at [sigub.kr](https://sigub.kr/) is reachable. These source-level cases check specific inputs; they do not independently verify anyone's actual wages or statutory entitlement.

The [Sigub project case study](/portfolio/sigub/) provides the wider product context. The [original Korean product introduction](/pay-calculator-for-part-time-job/) documents its earlier interface and workflow.
