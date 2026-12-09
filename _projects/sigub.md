---
layout: project
portfolio_ui: true
last_modified_at: 2026-12-09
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
image_alt: Earlier Sigub sign-in screen with pay calculations and work-record management
site_url: https://sigub.kr/
status: Publicly available
stack: []
---
## The problem

Checking a payslip is difficult without a record of the hours and hourly rate that applied to each shift. Keeping those records becomes more important when someone works more than one job or their pay rate changes.

## What I built

I built Sigub to record clock-in and clock-out times across multiple jobs and estimate pay from those records. The public home page offers a seven-step demonstration with sample work entries, Google sign-in, and a separate hourly wage calculator. The public landing page also introduces payslip deductions and basic employment rights.

## Checking older work records

The [December 3 source tests](https://github.com/saramjh/szwagecalc/commit/77acce7e15355301e6213b17bd38ebe9658a5a11) cover shifts crossing midnight, configured rest periods, hourly rates with effective dates, and keeping an older saved pay amount when only notes change. These tests check specific calculation cases. They do not verify a worker's actual payslip.

The calculations and their limits are documented in the existing [English engineering note](/sigub-payroll-boundaries-en/) and [Korean explanation](/sigub-payroll-boundaries-ko/). You can explore the public demonstration at [sigub.kr](https://sigub.kr/) before signing in.
