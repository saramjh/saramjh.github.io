---
layout: project
portfolio_ui: true
last_modified_at: 2026-12-11
title: "FreshExpire (먹어도?) | Source-linked food lookup"
description: "A public Korean food-information lookup separating package dates, storage-condition references and official recall notices."
slug: freshexpire
order: 6
name: FreshExpire
subtitle: Food-date references with their original conditions
field: Food information / source provenance
summary: A public Korean food-information lookup separating package dates, storage-condition references and official recall notices.
archive_description_ko: "식품에 표시된 소비기한과 보관 조건별 참고자료, 공식 회수공고를 분리해 원출처와 함께 확인할 수 있는 한국어 식품 정보 서비스입니다."
archive_search_terms:
  - '먹어도'
  - '먹어도?'
  - '식품 소비기한'
  - '유통기한'
  - '식품 회수공고'
  - '식품 보관'
image: /assets/images/dev/freshexpire-evidence-flow-en.png
image_alt: Original FreshExpire information-flow diagram showing a product label, storage conditions and an official recall-notice check; not a user screenshot
site_url: https://freshexpire.com/ko/
writing_url: /freshexpire-source-first-food-lookup-en/
status: Publicly available
stack:
  - Next.js
  - Data provenance
  - Search and content routes
---

## The problem

An expiry-date search result is incomplete without the original product label and storage conditions. A general reference is not a new use-by date for a specific package. A recall notice is a separate question with its own product and batch identifiers.

## What I built

I built FreshExpire (먹어도?) as a Korean-language food lookup with individual food routes and a separate recall-notice search. The first-party [development record](/freshexpire-source-first-food-lookup-en/) documented 100 publicly linked food entries on December 10, 2026 and explains how the pages preserve source and storage-condition context.

The interface offers three different checks: inspect a food entry, read the conditions and scope of its references, and follow an official recall notice when relevant. The source-linked workflow is illustrated above; it is not a demonstration of a food-safety prediction model.

## Public evidence and limits

Visit the [food lookup](https://freshexpire.com/ko/), the [tofu example](https://freshexpire.com/ko/food/%EB%91%90%EB%B6%80/) or the [recall-notice search](https://freshexpire.com/ko/recalls/). The public homepage and recall search returned HTTP 200 on December 11, 2026. That confirms page access, not the safety of any individual food or the accuracy of its printed date.

The original technical explanation is available in [English](/freshexpire-source-first-food-lookup-en/) and [Korean](/freshexpire-source-first-food-lookup-ko/). Actual repeat use, search traffic and user outcomes have not been measured in this case note.
