---
title: "What an English display label means in a 617-taxon bird checklist"
description: "How English display labels differ from checklist identities across 617 taxa, with December 2026 updates to 19 labels, two spellings and four photos."
date: 2026-11-28
modified: 2026-12-10
last_modified_at: 2026-12-10
tags: ["KoreAves", "bird taxonomy", "English display labels", "South Korean birds", "data provenance"]
permalink: /koreaves-english-display-labels-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /koreaves-english-display-labels-ko/
published: true
seo:
  title: "English display labels for 617 KoreAves taxa"
  description: "English display labels for 617 KoreAves taxa, plus December V344–V345 updates to 19 names, two spellings and four photographs with source identities preserved."
---

> 한국어판: [KoreAves의 617개 분류군에 영문 표시명을 제공하며](/koreaves-english-display-labels-ko/)

An English value beside every taxon can look like a list of separate common names. The taxonomic rank and the role of each label still matter. A taxon has an identity and a rank; a display label is the text readers see when they browse or search for it.

In the November 26, 2026 release, I added English display labels for all 617 taxa in KoreAves' adopted Korean checklist. This completes the English display layer while keeping canonical taxon identities and occurrence records unchanged.

## The checklist still contains 617 taxa

KoreAves follows the National Institute of Biological Resources' 2025 National List of Species of Korea, version 1.0:

- 597 bird species
- 20 bird subspecies
- 617 taxa in total

The 20 subspecies are counted separately from the 597 species. Keeping the rank visible matters when a reader compares names or follows a reference to its source.

## What changed in the November 26 release

The [release note](https://koreaves.com/updates/english-display-names/) records several parts of the work:

- 44 previously missing names were linked through reviewed same-rank reference connections.
- Four historical names and eight sourced subspecies names or labels were added.
- Twelve subspecies labels combine the parent species' English name with the subspecies epithet. The release describes these as display labels, not independent common names.

The update also changed photo presentation, full-row search selection, and tooltip behavior for mouse and touch input.

The release states that canonical taxon identities and occurrence records remain unchanged.

## A display label is not always a separate common name

The distinction is clearest for the twelve composite subspecies labels. Each combines the English name of the parent species with the subspecies epithet. The composite label gives the interface a readable string for the subspecies record. The release presents it as a display label, not as a separate common name.

Treating every displayed string as an independently accepted common name would say more than the data supports. The display field helps readers find the taxon. Its rank and source context remain part of the interpretation.

For example, [Great Egret (*Ardea alba*)](https://koreaves.com/species/ardea-alba/) has the English label `Great Egret` and is recorded as a species. The related subspecies [*Ardea alba alba*](https://koreaves.com/species/ardea-alba-alba/) is displayed as `Great Egret (alba)`. The parenthesized `alba` follows the composite-label convention; the label alone does not establish a separately standardized subspecies common name. I checked both public profiles and their corresponding ranks and labels in the dataset on November 30.

## What the public manifest confirms

The manifest checked for the November 26 release was version `evidence-v1-3cf525699943`. All 617 taxon records had a non-empty `identity.english_name` field. On November 30, I checked the [current public manifest](https://koreaves.com/data/koreaves-evidence-release.json), then at version `evidence-v1-009cc43f69a4`. It still contained 597 species and 20 subspecies, each with an English display value.

That is a field-coverage check. It confirms that the display value is present across the adopted checklist. It does not prove that every label is used by every national authority or birding community, and it is not an independent linguistic review of all 617 names.

The checklist remains anchored to the 2025 v1.0 reference. The November update leaves the adopted taxa and occurrence records unchanged. The [dataset page](https://koreaves.com/dataset/) and [methodology](https://koreaves.com/methodology/) describe the evidence sources and their separate roles.

## 9 December follow-up: updated names, stable source identities

Since this article was written, KoreAves has published its [V344 identity review](https://koreaves.com/updates/reviewed-korean-bird-identities/). The 9 December 2026 release reports **19 revised English display labels** and **two corrections to scientific-name spellings shown on screen**. The examples named in the release include Eastern Cattle Egret, Siberian Stonechat, Siberian Pipit, Blue-billed White Tern and Little Heron. These are examples, not a list of all 19 changes.

A change to a display label does not automatically change the taxon's underlying identity. The release says that the **original 617 checklist identities and historical record IDs remain traceable**. Four representative photographs were also replaced with separately verified regional-taxon images, retaining their photographer, original source and licence credits. A new photo does not retrospectively reidentify a historical observation.

The following [V345 release safeguard update](https://koreaves.com/updates/source-verified-species-release/) explains how the project aims to keep those corrections intact during later deployments. Public names, scientific display labels and source IDs now come from the maintained species-page generator. Before release, the pipeline checks that **all 617 taxon pages** have their required photo viewer, anatomy, ecology and taxonomy sections. A release is blocked if reviewed labels, source attribution, image licences or approved visual components no longer match their source.

For a reader, the practical rule is to treat the **current English label as a way to find a taxon**, while following the **checklist identity and original records** to understand the evidence. This section reports what the public release notes document; it is not an independent review of every accepted English name or a reidentification of the historical data.

## Try the labels in context

The [species and subspecies browser](https://koreaves.com/species/browse/) lets readers search by Korean name, English display label or scientific name. The [Azure-winged Magpie profile](https://koreaves.com/species/cyanopica-cyanus/) shows its English label alongside its scientific and Korean names. Regional evidence appears separately from the name fields.

For the wider project and its source-linked regional records, see [KoreAves: Explore South Korean Bird Records with Sources and Regional Evidence](/koreaves-bird-evidence-atlas-en/). The earlier [BOU article on records and maps](/koreaves-bou-when-records-become-maps-en/) explains why a regional evidence map must not be read as a biological range map.

The release gives English readers a label for every taxon in the adopted checklist. Read each label alongside its taxonomic rank and source context. If you find a mismatch, use the [KoreAves corrections and contribution route](https://koreaves.com/contact/) and include the taxon and supporting source.
