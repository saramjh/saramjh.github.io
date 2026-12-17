---
layout: project
portfolio_ui: true
last_modified_at: 2026-12-11
title: "Sigub | Shift records and hourly-pay checks"
description: "A free work log for recording shifts across multiple jobs, estimating pay and comparing work records with payslips."
slug: sigub
order: 5
name: Sigub
subtitle: Shift records and hourly wage calculations
field: Work records and pay utilities
summary: A free work log for recording shifts across multiple jobs, estimating pay and comparing work records with payslips.
archive_description_ko: "여러 직업의 근무시간과 시급 이력을 기록하고, 급여 계산 결과를 명세서와 비교하도록 돕는 무료 근무 기록 서비스입니다."
archive_search_terms:
  - '시급이요'
  - '근무 기록'
  - '시급 계산'
  - '급여 계산'
  - '아르바이트'
image: /assets/images/portfolio/sigub-desktop.jpg
portfolio_image: /assets/images/portfolio/sigub-live-desktop.jpg
image_alt: Screenshot of the Sigub homepage with its interactive shift-record demonstration and wage calculator
site_url: https://sigub.kr/
writing_url: /sigub-six-pay-tools-v024-en/
status: Publicly available
stack: []
---
## The problem

Checking a payslip is difficult without a record of the hours and hourly rate that applied to each shift. Keeping those records becomes more important when someone works more than one job or their pay rate changes.

## What I built

I built Sigub to record clock-in and clock-out times across multiple jobs and estimate pay from those records. The public home page offers a seven-step demonstration with sample work entries, Google sign-in, and a separate hourly wage calculator. The public landing page also introduces payslip deductions and basic employment rights.

## Choosing a pay estimate

Sigub has separate public calculators for [night pay](https://sigub.kr/night-pay/), [overtime pay](https://sigub.kr/overtime-pay/) and [holiday pay](https://sigub.kr/holiday-pay/). For deductions, the [take-home pay](https://sigub.kr/net-pay/), [withholding](https://sigub.kr/withholding-tax/) and [social insurance](https://sigub.kr/social-insurance/) pages ask different questions.

The [10 December 2026 v0.2.4 source update](https://github.com/saramjh/szwagecalc/commit/cc35703a6e1e7855574160393f224427d5a62507) added those six pages and changed job-history queries so an archived job can still be selected when editing an older work record. My [English walkthrough](/sigub-six-pay-tools-v024-en/) and [Korean explanation](/sigub-six-pay-tools-v024-ko/) describe each calculator and its data limits. The public calculator preview uses a separate demo ledger; it does not save a payment to a signed-in user's records.

## Checking older work records

The [December 3 source tests](https://github.com/saramjh/szwagecalc/commit/77acce7e15355301e6213b17bd38ebe9658a5a11) cover shifts crossing midnight, configured rest periods, hourly rates with effective dates, and keeping an older saved pay amount when only notes change. These tests check specific calculation cases. They do not verify a worker's actual payslip.

The calculations and their limits are documented in the existing [English engineering note](/sigub-payroll-boundaries-en/) and [Korean explanation](/sigub-payroll-boundaries-ko/). You can explore the public demonstration at [sigub.kr](https://sigub.kr/) before signing in.
