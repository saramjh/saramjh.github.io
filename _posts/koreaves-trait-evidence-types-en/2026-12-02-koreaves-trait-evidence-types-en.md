---
title: "What counts as a bird measurement in KoreAves?"
description: "KoreAves now publishes 6,120 source-qualified knowledge fields across 612 bird taxon profiles. How I keep a reported measurement separate from a bound, estimate or historical note."
date: 2026-12-02
tags: ["KoreAves", "Bird Data", "Data Provenance", "Species Reference", "Scientific Data"]
permalink: /koreaves-trait-evidence-types-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /koreaves-trait-evidence-types-ko/
image: /assets/images/portfolio/koreaves-desktop.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "KoreAves bird traits: measurements, bounds and estimates"
  description: "A 29 November 2026 KoreAves release publishes 6,120 knowledge fields across 612 taxa. See why source types and measurement definitions must stay visible."
---

> 한국어판: [KoreAves의 6,120개 조류 정보 필드에서 측정값을 구분한 이유](/koreaves-trait-evidence-types-ko/)

**KoreAves now displays 6,120 source-qualified knowledge fields across 612 public bird taxon profiles.** I built the species-reference pipeline so a reported measurement, a literature summary and an estimate do not become interchangeable numbers. The [29 November 2026 release note](https://koreaves.com/updates/avian-trait-coverage/) and [public dataset summary](https://koreaves.com/dataset/) document the scope of this release.

The distinction matters in a very ordinary situation: a reader finds a bill-length value and wants to compare it with another bird. That comparison can fail before any arithmetic begins if the two sources measured different parts of the bill or one figure only describes a historical specimen.

## A small measurement with a large qualification

KoreAves documents a historical **12.5 mm bill measurement for *Cyanoptila cumatilis***. The report concerns a single type specimen and does not specify the measurement endpoints. I therefore cannot present it as a standardized culmen length or treat it as a general measurement for every bird of that taxon. The [methodology](https://koreaves.com/methodology/) keeps that source-native definition visible.

The same discipline applies beyond bill length. A range needs its endpoints; a one-sided limit remains a bound. A comparative estimate needs an estimate label, while an unavailable or not-applicable field cannot quietly turn into zero.

## What the 6,120 fields contain

The published field count combines several kinds of evidence. Each field is counted once in its displayed evidence category.

| Evidence category | Public fields |
|:--|--:|
| Dataset values and categories | 5,323 |
| Study reports and observations | 250 |
| Literature summaries and reports | 351 |
| Bounds and source-native values | 74 |
| Comparative estimates | 39 |
| Parent references and historical review | 76 |
| Not applicable | 7 |
| **Total** | **6,120** |

I kept this classification separate from occurrence records. A species may have a published measurement without a qualifying regional observation, and a regional record does not establish its body mass or breeding traits. The [KoreAves evidence methodology](https://koreaves.com/methodology/) describes those two paths and how values, units and taxonomic identities are reconciled.

## What is public, and what is held

The local master contains **6,170 fields for 617 checklist concepts**, referencing **308 distinct source URLs**. Five concepts remain under taxonomic review, so **50 fields are withheld** from the public projection. The 308 URLs are source references, not a count of independent research studies. The separate trait dataset is private pending a redistribution review; this article uses only public summary figures and explanatory text.

The useful result is a reference that lets readers ask a better question than “What is the number?”: **what was actually observed or reported, under which definition, and for which taxon?** This publication is a data-coverage milestone, not evidence that every field is a direct measurement or that readers have adopted the feature.

For a practical check, open the [public field breakdown](https://koreaves.com/dataset/), then compare the [species-knowledge methodology](https://koreaves.com/methodology/) with a [species reference](https://koreaves.com/). Related development work: [making the regional catalogue auditable](/koreaves-regional-catalogue-enumeration-en/) and [preserving checklist display-name scope](/koreaves-english-display-labels-en/).
