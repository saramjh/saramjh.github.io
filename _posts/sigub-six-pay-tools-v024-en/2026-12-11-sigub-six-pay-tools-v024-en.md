---
title: "Six pay calculators in Sigub v0.2.4—and what happens to old job records"
description: "A source-verified look at six live Sigub payroll calculators, the demo-only handoff and the fix that keeps archived jobs available when editing historical work records."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /sigub-six-pay-tools-v024-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /sigub-six-pay-tools-v024-ko/
tags: ["Sigub", "Payroll Calculator", "Work Records", "Frontend Engineering", "Historical Data"]
archive_search_terms:
  - "night shift pay"
  - "overtime pay"
  - "holiday pay"
  - "take-home pay"
  - "withholding tax"
  - "social insurance"
  - "archived shifts"
image: /assets/images/portfolio/sigub-desktop.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "Six Sigub pay calculators and archived job records | v0.2.4"
  description: "What the six live pay calculators estimate, how the preview ledger works, and why archived jobs stay available for editing old shifts."
---

> 한국어판: [시급이요 급여 계산기 6종과 종료 직업 기록](/sigub-six-pay-tools-v024-ko/)

Estimating a night-shift allowance and estimating take-home pay are different tasks. The [Sigub hourly-pay app](https://sigub.kr/) added **six public calculators** in its [10 December 2026 v0.2.4 source update](https://github.com/saramjh/szwagecalc/commit/cc35703a6e1e7855574160393f224427d5a62507). It also changed job-history queries so an archived job can remain available when someone needs to edit an older shift.

**Start with an existing basic calculator if that is what you need:** [Hourly pay](https://sigub.kr/hourly-pay/?utm_source=saramjh_blog&utm_medium=referral&utm_campaign=sigub_c455_task_links&utm_content=hourly) uses your rate, shift times and unpaid break. [Worked hours](https://sigub.kr/work-time/?utm_source=saramjh_blog&utm_medium=referral&utm_campaign=sigub_c455_task_links&utm_content=worktime) checks the time alone; [weekly paid holiday](https://sigub.kr/weekly-holiday-pay/?utm_source=saramjh_blog&utm_medium=referral&utm_campaign=sigub_c455_task_links&utm_content=weeklyholiday) estimates that allowance from the entered conditions. These three earlier public tools are separate from the six additional v0.2.4 calculators below. The results are estimates, not verified payment records.

I checked the public calculator URLs, the original [release notes](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/docs/releases/v0.2.4.md) and the deployment record. The useful distinction is what each calculator can estimate—and what still needs to be checked against a contract or actual payment records.

<figure>
  <img src="/assets/images/portfolio/sigub-desktop.jpg" width="1440" height="900" loading="lazy" alt="An earlier first-party Sigub portfolio screenshot, not a capture of the six new v0.2.4 calculators." style="display:block;width:100%;height:auto;">
  <figcaption>An existing first-party Sigub interface image. It is not a current screenshot of the six calculator pages. The links below open their published versions.</figcaption>
</figure>

## Pick the calculator for the question

| What you need to estimate | Live calculator | Information to check first |
| --- | --- | --- |
| Night-work allowances | [Night pay](https://sigub.kr/night-pay/) | Worked hours, hourly rate and applicable conditions |
| Pay for hours beyond a schedule | [Overtime pay](https://sigub.kr/overtime-pay/) | Earlier hours today and this week, plus conditions |
| Holiday work | [Holiday pay](https://sigub.kr/holiday-pay/) | Holiday hours and applicable conditions |
| Income after deductions | [Take-home pay](https://sigub.kr/net-pay/) | Income category, taxable pay and deductions |
| Withholding on a particular payment | [3.3% withholding](https://sigub.kr/withholding-tax/) | Income category and taxable amount for that payment |
| Estimated insurance deductions | [Social insurance](https://sigub.kr/social-insurance/) | Which schemes apply and their calculation bases |

All six public pages returned **HTTP 200** on 11 December. Each page contained a dedicated calculator mount point. That confirms the published pages exist; it does not establish that an individual's take-home pay or statutory entitlement is correct.

In particular, a 3.3% withholding estimate should not automatically be applied to every part-time employee. The correct calculation depends on the income category and actual payment arrangement.

## Does the result go into a real payroll record?

**No. The new calculator preview and the user's production work records are separate.** The 'Check in the preview ledger' action on a public calculator opens an isolated [demo ledger](https://sigub.kr/demo/). The [original handoff code](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/design/seo/advanced-tools-client.js) puts the draft in browser session storage before navigating to that demo. It is not a new saved payment on a signed-in user's account.

The [v0.2.4 release notes](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/docs/releases/v0.2.4.md) explicitly keep automatic premium storage, recurring payments, payment receipts and estimated payslip storage within **fixture-data previews**. Existing production records continue to use the earlier data format. The update did not migrate all existing work records into an unverified payroll schema.

## An archived job still matters when correcting a shift

Removing a finished job from the list of options for new shifts is reasonable. But an older shift still needs to know which job it belonged to when it is edited.

The [10 December job-history regression test](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/src/features/account/accountJobHistory.test.js) marks a fictitious job, `job-shop`, as archived. The normal active list excludes it. The record editor can still retrieve it when updating an existing shift linked to that job. The test also checks that querying an unrelated owner's jobs returns an empty list. Those are test fixtures, not private payroll data from real users.

My previous [Sigub payroll-boundary article](/sigub-payroll-boundaries-en/) covered overnight work, rest rules and historical hourly rates. This update concerns **public estimation tools and continued access to archived job records**.

## What has been verified

The original [GitHub Pages deployment](https://github.com/saramjh/szwagecalc/actions/runs/48510995312) succeeded for source commit `cc35703a6e1e`. On 11 December, I read back all six public calculator pages and verified their HTML calculator roots. The latest separate GitHub Release entry was v0.2.3 when checked, so 'v0.2.4' here identifies the **source and deployment version**, not an additional tagged GitHub Release.

The project's release notes report 535 Jest tests, 173 public URLs and browser/viewport checks. These are recorded project checks; I did not rerun those browser scenarios for this article. Individual payroll accuracy, legal eligibility, real-device coverage and adoption have not been independently measured. The [source and public-response JSON](/assets/data/dev-sigub-v024-six-tools-original-20261211.json) records the exact commit, URLs and SHA-256 readbacks. The [Sigub project case study](/portfolio/sigub/) provides broader context about the app.
