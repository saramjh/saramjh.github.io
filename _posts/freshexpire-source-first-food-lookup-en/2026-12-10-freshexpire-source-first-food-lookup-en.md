---
title: "FreshExpire: building a source-linked food-date lookup"
description: "A working Korean food lookup with 100 food pages and a recall-notice finder. How I designed its source, label and storage-condition workflow."
date: 2026-12-10
modified: 2026-12-10
last_modified_at: 2026-12-10
tags: ["FreshExpire", "Food Information", "Next.js", "Data Provenance", "Developer Portfolio"]
archive_search_terms:
  - "expiry date"
  - "food expiration"
  - "storage conditions"

permalink: /freshexpire-source-first-food-lookup-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /freshexpire-source-first-food-lookup-ko/
image: /assets/images/dev/freshexpire-evidence-flow-en.png
image_width: 1200
image_height: 630
published: true
seo:
  title: "FreshExpire: a source-first Korean food-date lookup I built"
  description: "How FreshExpire organises food labels, storage conditions and official recall notices across 100 public Korean food pages."
---

> 한국어판: [먹어도? 개발 기록 — 표시기한과 보관 조건을 분리한 식품 사전](/freshexpire-source-first-food-lookup-ko/)

**I built [먹어도? (FreshExpire)](https://freshexpire.com/ko/), a Korean-language food information service that is publicly accessible in a browser.** On 10 December 2026, the live homepage linked to 100 food entries and a separate food-recall notice search. A visitor can look up a food such as tofu, examine the conditions behind a storage reference, and check official recall notices without using an expiry-date guessing tool.

A search for a food's date can turn up a number of days without the conditions behind it. For someone holding a package, its opening state, storage temperature and exact product matter. I wanted those details beside the reference.

## How a reader checks a specific product

<figure>
  <img src="/assets/images/dev/freshexpire-evidence-flow-en.png" alt="Original FreshExpire information-flow diagram: read the exact product label first, check the applicable storage conditions and linked evidence, then compare a possible recall with the official notice." width="1200" height="630" loading="lazy" decoding="async" style="width:100%;height:auto;">
  <figcaption>My original diagram of the information flow. It is not a food-safety decision engine or a screenshot of user activity.</figcaption>
</figure>

The [live tofu entry](https://freshexpire.com/ko/food/%EB%91%90%EB%B6%80/) is a concrete example. It distinguishes the printed consumption date from reference information for a particular storage condition. It also shows the scope and source of a reference, rather than turning an experiment or a general storage note into a new deadline for an individual package.

A third task belongs on a different screen. The [recall-notice finder](https://freshexpire.com/ko/recalls/) lets a visitor search by a product name, business name or barcode, then compare the package with the original notice. A product name or matching barcode alone may not settle whether a particular batch is affected. Manufacturer, labelled dates and other notice conditions matter.

The interface keeps the printed date, storage references and recall notices distinct because each has a different source and scope.

## What I implemented

I structured the Korean food catalogue as individual Next.js routes. The original project generates routes from its food records, sets a canonical URL for each food, and renders the article content and relevant links in the page HTML. The current public homepage exposes 100 entries through search and the food index.

On a detail page, the interface groups the direct answer, applicable conditions and the supporting evidence. A reference retains its source and scope; an unavailable value is more useful to leave unfilled than to replace with a plausible-sounding number. The recall search is separate from the food dictionary but reachable from it.

I built the data model and page routes together. Each reference needs its source and applicable conditions, while the interface must leave unverified values empty rather than inventing a date. The [service's editorial and source policy](https://freshexpire.com/ko/about/) explains how it prioritises Korean official references and labels overseas household guidance separately.

## The public pages

The public site itself is the main evidence. [Open the food dictionary](https://freshexpire.com/ko/), [inspect the tofu page](https://freshexpire.com/ko/food/%EB%91%90%EB%B6%80/), and [try the recall-notice search](https://freshexpire.com/ko/recalls/). I checked these live pages on 10 December 2026.

FreshExpire cannot decide whether a specific item is safe to eat. The printed consumption date, the actual storage history and the original recall notice take priority; the absence of an obvious spoilage sign is not proof of safety. Search visibility and repeat usage also need their own measured evidence.

For another food-related product with a different data model, see my [Spoonie Recipe-to-Recipeed development note](/spoonie-social-cooking-early-users/) or the [developer portfolio](/portfolio/).
