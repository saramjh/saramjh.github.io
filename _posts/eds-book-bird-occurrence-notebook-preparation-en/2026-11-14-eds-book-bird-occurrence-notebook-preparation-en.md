---
title: "EDS Book: A Bird-Map Notebook Idea Reached Preparation"
date: 2026-11-14
modified: 2026-12-11
last_modified_at: 2026-12-11
tags: ["EDS Book", "environmental data science", "biodiversity", "GBIF", "reproducible notebooks", "Python", "data provenance"]
permalink: /eds-book-bird-occurrence-notebook-preparation-en/
related_urls:
  - /koreaves-bird-evidence-atlas-en/
  - /koreaves-unsustainable-bird-map-en/
  - /koreaves-external-resources-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /eds-book-bird-occurrence-notebook-preparation-ko/
description: "EDS Book bird-map draft: a fixed GBIF download DOI now grounds 3,207 2024 teaching records. The old 100-row pilot, data limits and outstanding Binder review remain distinct."
excerpt: "The editor asked to see a working version of a bird-observation map lesson. Here is the notebook I built, what the test records show, and why it is not yet ready for editorial review."
seo:
  title: "EDS Book Bird-Map Notebook: From Idea to Working Draft"
  description: "December update: fixed GBIF occurrence DOI for a 3,207-record EDS preparation draft, distinct from the old 100-row pilot. Taxonomy and Binder limits remain."
  keywords:
    - EDS Book notebook idea
    - bird occurrence map
    - biodiversity observation data
    - GBIF data provenance
    - presence-only records
    - spatial aggregation
    - reproducible Python notebook
    - Binder notebook
image: /assets/img/ogp.png
image_width: 717
image_height: 341
---

# A bird-map notebook idea reached EDS Book's preparation stage

**An EDS Book editor confirmed that my proposed lesson fits the publication's subject area and asked to see a working draft when ready.** I tested an earlier offline version on Binder. As of December 10, 2026, the current author preparation branch uses an existing, fixed GBIF occurrence-download DOI for a different teaching cohort. It remains a draft: current-head Binder execution and EDS Book editorial review have not been confirmed.

<p style="border-left: 3px solid #5e9dde; padding: 10px 14px; margin: 14px 0 24px;">
  <strong>한국어:</strong> <a href="/eds-book-bird-occurrence-notebook-preparation-ko/">EDS Book에서 조류 관측 지도 교육 노트북을 준비한 과정</a>
</p>

The interesting part of the project is the data question. When a map contains bird sightings in one area and none in another, it is tempting to treat the empty region as a place where that species is absent. Opportunistic occurrence records cannot support that conclusion on their own. The missing observations could reflect observer access, timing, reporting practices, or data coverage.

I wanted students to see that distinction themselves instead of memorizing a warning about data quality.

## The external editorial milestone

I posted the [notebook idea in EDS Book's public discussion](https://github.com/eds-book/notebooks-ideas/issues/14). The editor questioned geographic scope, the choice of visualization tools, what grid resolution means, and how the proposed reflection exercise would work.

After that discussion, the editor said the idea was within EDS Book's scope and directed me to its Preparation process. In a later follow-up, the editor asked me to notify the thread when a first working version is ready for an Editor-in-Chief feasibility check.

That is an actual exchange with an external editor. It is not a peer-review acceptance, a published EDS Book chapter, or evidence that students have used the notebook. EDS Book's [author guidelines](https://edsbook.org/guidelines-authors#preparation) place reproducibility and an editor check before the review and publication stages.

## What I implemented

The [public preparation repository](https://github.com/saramjh/bird-records-not-absence-notebook) and its [author-owned draft PR #1](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1) contain an original Python lesson using the EDS Book template. It separates the precision of individual observations from the grid size chosen by an analyst.

The pilot lets a reader examine the same screened records at two aggregation scales. For illustration, I used 10 km and 50 km grid cells in an appropriate projected coordinate system. A blank cell in either grid means only that no *qualifying record* was plotted there under the selected filtering rules.


## December 10 update: the current draft uses a fixed GBIF download

The [current author-owned preparation branch](https://github.com/saramjh/bird-records-not-absence-notebook/tree/9f05edeb2c2e841bbfe57edcccaa8a286b481864) uses an aggregate from a **previously issued, fixed GBIF occurrence download**. The [GBIF download record](https://api.gbif.org/v1/occurrence/download/0015299-260903145123482) identifies DOI [10.15468/dl.u7tcq5](https://doi.org/10.15468/dl.u7tcq5) and **3,359 original records** from a National Science Museum of Korea source dataset ([10.15468/ya2fjz](https://doi.org/10.15468/ya2fjz)). I did not request or create a new download for this update.

| Current DOI-backed input | Author-side verified aggregate |
|---|---:|
| Records in the original downloaded archive | 3,359 |
| Selected 2024 human observations | 3,207 |
| Interpreted as class *Aves* by GBIF | 3,199 |
| Rows without a resolved interpreted class, name or rank | 8 |
| Rows with unreported coordinate uncertainty | 3,207 |
| Occupied 10 km / 50 km grid cells | 206 / 49 |

The [public derived JSON](https://github.com/saramjh/bird-records-not-absence-notebook/blob/9f05edeb2c2e841bbfe57edcccaa8a286b481864/research/doi_nsmk_2024/verified_unknown_precision_grid_candidate.json) records these results without distributing the raw archive, observer details or fine coordinates. **Unknown location uncertainty is not zero uncertainty.** Eight records have unresolved GBIF taxonomy interpretation, so the cohort is **not verified as a bird-only dataset**. Neither grid establishes true position accuracy, abundance or absence.

The current root notebook's four code cells passed author-side **local** execution on Python 3.13 and a separately verified Python 3.11 runtime with a matching SVG checksum. The latest branch has **not** been verified on Binder or accepted by EDS Book. GBIF metadata lists an original ZIP retention time of March 13, 2027; that is a scheduled provider date, **not** a guarantee that the ZIP stays available. Reprocessing from the original requires a separately preserved, rights-checked archive.

### Earlier first-page pilot (October 2026)

The table and figure below belong to the **earlier mutable first-page pilot**: 100 GBIF human-observation records from a 2024 query, not a random sample. They are **not** the new 3,207-record DOI-backed cohort.

| Original author-side check | Observed in that limited page |
|---|---:|
| Records inspected | 100 |
| Passed an illustrative reported-coordinate-uncertainty threshold of 1,000 m or less | 50 |
| Missing that uncertainty field | 39 |
| Exceeded that threshold | 11 |
| Occupied cells after screening at 10 km | 12 |
| Occupied cells after screening at 50 km | 8 |

These are **test-input and plotting results**, not a census, estimated abundance, geographic range, or year-on-year change. The 1,000 m threshold was chosen to teach a screening decision; it is not presented as a universal scientific standard. The record set was not designed to represent the country's bird population.

<figure>
  <picture>
    <source media="(max-width: 560px)" type="image/svg+xml" srcset="/assets/images/dev/eds-notebook-grid-20261115/grid-comparison-en-mobile.svg">
    <img src="/assets/images/dev/eds-notebook-grid-20261115/grid-comparison-en.svg" alt="The same 50 screened GBIF records on a 10 km grid (12 occupied cells) and 50 km grid (eight). Empty cells do not show species absence." width="1152" height="680" loading="lazy" decoding="async" style="display:block;max-width:100%;height:auto;">
  </picture>
  <figcaption>Two grid scales for the same records, not a map of survey coverage or species range. <a href="https://github.com/saramjh/bird-records-not-absence-notebook/blob/6c411e0b7159897b164621143bb863537a606994/data/first-page-grids-20261026.json">Original aggregate and search conditions</a>.</figcaption>
</figure>

The visible change from 12 occupied cells to eight comes from choosing different aggregation units for the *same* screened records. No new observations were added. That is the precise lesson the exercise can demonstrate.

### Working notebook versus reproducible scientific input

My [draft PR's author-side test record](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1) reports that the default offline path executed all four notebook code cells on Binder at a specified commit. I inspected the rendered figure and corrected overlapping and low-contrast map labels. The draft also documents separate historical offline tests. Those are implementation checks performed by the author, not editorial or independent scientific review.

### Catching broken rows before drawing the map

While working toward a citable dataset, I also checked how the parser handled malformed files. [Preparation PR #2](https://github.com/saramjh/bird-records-not-absence-notebook/pull/2) makes the prospective GBIF DwC-A archive audit reject duplicate TSV column names and rows with missing or extra fields. Python's `csv.DictReader` can otherwise overwrite duplicate keys or fill unmatched fields with `None`, leaving damaged records in a calculation.

Three synthetic cases reproduced the problems. After the fix, the author's complete **81-test offline suite passed**. This improves the archive checks without changing the lesson's current teaching data.

This was the unresolved DOI dependency for the **earlier October pilot**. The current canonical preparation notebook now uses the separate fixed download described above. Before EDS Book review, the remaining work is source taxonomy interpretation, original archive preservation, current-head Binder execution and a real publisher build. The [GBIF citation guidance](https://www.gbif.org/citation-guidelines) distinguishes a dataset DOI from an occurrence-download DOI; one does not replace the other.

## A worksheet that does not need a grading system

I adapted the editor's suggestion into a short Markdown exercise inside the notebook. Students can write down three things:

| Prompt | Example answer |
|---|---|
| Supported claim | Qualifying observation records appear in these plotted cells for the specified data selection. |
| Evidence | Record provenance, dates, filtering decisions, coordinate uncertainty and grid definition. |
| Unsupported claim | A species must be absent from every blank cell; the map does not show sampling coverage. |

The question can be answered from the notebook output without introducing an unsupported automated scoring feature. If someone wants to test biological absence, they would first need a study design that records sampling effort and detection limits.

## What this shows about the development work

The useful contribution here is an instructional software workflow that keeps the meaning of the source data attached to the visualization. It combines source-aware filtering, spatial computation, execution testing and an explanation of the boundaries of the result.

I developed [KoreAves, a regional bird-evidence atlas](/koreaves-bird-evidence-atlas-en/), and that experience motivated the example. KoreAves is not the raw data provider for this notebook, and a reference atlas is not a substitute for primary occurrence records.

The fixed-DOI teaching aggregate is now part of the author-side draft, while the first-page pilot remains historical. The next steps are to resolve the eight uncertain taxonomy rows, preserve a rights-checked original for complete reprocessing, and verify the **current root notebook** on Binder and with the publisher build. Local execution alone is not an EDS Book editorial outcome.

**Primary evidence:** [EDS Book idea and editor discussion](https://github.com/eds-book/notebooks-ideas/issues/14) · [Author-owned preparation PR](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1) · [EDS Book guide](https://edsbook.org/guidelines-authors) · [GBIF data citation guidance](https://www.gbif.org/citation-guidelines).

*Original account checked November 15, 2026; updated source status checked December 11, 2026. This is an author-side draft, not an accepted EDS Book publication or classroom adoption result.*
