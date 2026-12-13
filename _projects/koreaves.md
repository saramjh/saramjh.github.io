---
layout: project
portfolio_ui: true
last_modified_at: 2026-12-03
title: "KoreAves | Project case study"
description: "An independent source-linked reference connecting taxon identities, regional occurrence evidence, and media provenance without equating records with populations."
slug: koreaves
order: 1
name: KoreAves
subtitle: Evidence atlas for South Korean birds
field: Biodiversity / data provenance
summary: An independent source-linked reference connecting taxon identities, regional occurrence evidence, and media provenance without equating records with populations.
archive_description_ko: "한국 조류의 분류와 지역별 공개 관찰 기록을 원출처에 연결해 살펴보는 참고 사이트입니다. 지도 표시는 개체 수 추정이 아닙니다."
archive_search_terms:
  - '한국 조류'
  - '한국의 새'
  - '조류 지도'
  - '조류 기록'
  - '탐조'
image: /assets/images/portfolio/koreaves-desktop.jpg
image_alt: Screenshot of the KoreAves bird evidence atlas
site_url: https://koreaves.com/
writing_url: /koreaves-oneearth-author-achievement-en/
status: Publicly available
stack:
  - JavaScript
  - HTML / CSS
  - GIS visualisation
  - Data normalisation
  - GBIF occurrence data
---
## The problem

A bird name, an occurrence record, a regional map, and a publishable photograph are four different kinds of evidence. Combining them without preserving their boundaries creates misleading interpretations.

## What I built

KoreAves connects bird profiles, regional evidence views, source documentation, and permission-aware media. Its interface explicitly distinguishes **documented occurrence evidence** from population estimates or biological range polygons.

## Engineering decisions

- Maintain the distinction between 597 species and 20 subspecies in the 617-taxon reference.
- Keep source provenance accessible rather than burying it in a single methodology page.
- Treat image reuse rights and taxon identity as separate checks.
- Explain source and sampling limitations directly beside maps.

## Recent production work

On November 16, 2026, I fixed a CSS rule that kept non-matching region cards visible after a search and adjusted the catalogue's mobile spacing. The production release changed 19 HTML pages and a content-hashed stylesheet; the other 3,874 files in the previous 3,894-file deployment manifest retained their hashes. Live browser checks covered 32 cases across five viewport widths and all 17 regional detail pages. Read the [Korean case study](/koreaves-region-search-mobile-hotfix-ko/) or the [English case study](/koreaves-region-search-mobile-hotfix-en/).

The November 26 release added English display labels for all 617 checklist taxa. Twelve subspecies use a composite of the parent species name and subspecies epithet. The [English case study](/koreaves-english-display-labels-en/) and [Korean edition](/koreaves-english-display-labels-ko/) explain how the display layer preserves taxonomic rank and source context.

On November 28, I checked all 17 regional catalogue pages. The 5,464 region-taxon entries matched the regional counts, with a taxon identity, source note, media-credit slot and distinct detail link for each entry. See the [regional counts and audit method in English](/koreaves-regional-catalogue-enumeration-en/) or [Korean](/koreaves-regional-catalogue-enumeration-ko/).

On November 29, KoreAves published 6,120 source-qualified knowledge fields in 612 public taxon profiles. The field categories distinguish reported measurements, source-native limits and comparative estimates, while 50 fields for five taxonomic concepts remain withheld for review. I explain the data definitions using an example in [English](/koreaves-trait-evidence-types-en/) and [Korean](/koreaves-trait-evidence-types-ko/).

The November 29 [female illustration and Guide update](https://koreaves.com/updates/female-anatomy-and-guide/) documents a different part of the species reference: 606 female illustrations refined using bounded non-generative image processing, ten earlier images retained and Eurasian Oystercatcher sharing one male/female depiction. Its [illustration methodology](https://koreaves.com/methodology/#method-illustrations) separates edge and colour quality checks from biological accuracy. I checked three live species pages and the Guide in mobile Chrome, without treating that sample as a full audit of 606 images. See the [English engineering case](/koreaves-female-anatomy-guide-20261203-en/) and [Korean article](/koreaves-female-anatomy-guide-20261203-ko/).

The November 26 release note describes search suggestions that update during Korean text composition and retain the selected taxon as results change. The [English explanation](/koreaves-korean-search-identity-en/) and [Korean edition](/koreaves-korean-search-identity-ko/) discuss the design without claiming independent verification of browser and input-method compatibility.

## Published explanations beyond the project

On November 23, 2026, the [British Ornithologists’ Union (BOU) published *When Records Become Maps* under my byline](https://bou.org.uk/blog-oh-when-records-become-maps/). The article links to KoreAves, its methodology and source records, and explains why a recorded occurrence should not be read as a population estimate. Read the [English case note](/koreaves-bou-when-records-become-maps-en/) or the [Korean edition](/koreaves-bou-when-records-become-maps-ko/). This is an author-credited BOU blog contribution, not peer-reviewed research, a formal partnership, or evidence of measured adoption.

[One Earth currently hosts my KoreAves article, dated December 1, 2026](https://www.oneearth.org/mapping-south-koreas-birdlife-one-observation-at-a-time/). The earlier portfolio entry used October 28; the current publisher page does not establish the first-publication date. The piece describes the evidence-linked bird atlas for readers encountering the project outside its own site. In [English](/koreaves-oneearth-author-achievement-en/) and [Korean](/koreaves-oneearth-author-achievement-ko/), I explain how its taxonomy, source records and regional views fit together.

On November 6, [Unsustainable Magazine published my essay about the limits of bird observation maps](https://www.unsustainablemagazine.com/why-a-bird-map-is-not-a-bird-count/). It builds on the same mapping decisions: a recorded observation cannot on its own establish a region's bird population. The [English article note](/koreaves-unsustainable-bird-map-en/) and [Korean edition](/koreaves-unsustainable-bird-map-ko/) link the editorial credit to the source-backed GIS implementation.

Two earlier [10,000 Birds contributions](/koreaves-published-contributions-en/) covered photo permissions and a sourced profile of Suncheon Bay. The original [photo essay](https://www.10000birds.com/the-bird-photo-i-could-use-was-not-the-bird-photo-i-wanted.htm) and [Suncheon Bay article](https://www.10000birds.com/suncheon-bay-wetland-south-korea-profile-for-birders.htm) carry author credits. These publications document writing and technical explanation for outside audiences; readership and conservation outcomes have not been measured. The [Korean notes](/koreaves-published-contributions-ko/) collect both contributions.

On November 29, 2026, [Ecolyst published a KoreAves Q&A](https://ecolyst.org/koreaves) about the evidence trail behind regional bird maps. The [English note](/koreaves-ecolyst-public-qa-en/) and [Korean edition](/koreaves-ecolyst-public-qa-ko/) offer a short exercise using the atlas. This is a public project profile, with no demonstrated classroom adoption.

## Where to explore

Read the [methodology](https://koreaves.com/methodology/) and [dataset notes](https://koreaves.com/dataset/), or try the [regional explorer](https://koreaves.com/gis/).
