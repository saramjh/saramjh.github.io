---
title: "KoreAves explains evidence-first bird maps in an Ecolyst Q&A"
description: "Ecolyst published a KoreAves Q&A on November 29, 2026, about building a source-linked South Korean bird atlas. Here is a practical way to check what a regional bird map does and does not show."
date: 2026-12-02
tags: ["KoreAves", "Ecolyst", "Bird Records", "Biodiversity Informatics", "GIS", "Data Literacy"]
permalink: /koreaves-ecolyst-public-qa-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /koreaves-ecolyst-public-qa-ko/
image: /assets/images/portfolio/koreaves-gis.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "KoreAves in an Ecolyst Q&A: Reading Bird Evidence Maps"
  description: "Ecolyst's November 29, 2026 Q&A presents KoreAves, a source-linked atlas covering 617 South Korean bird taxa. A practical look at taxonomy, regional records and map limitations."
---

> 한국어판: [Ecolyst에 소개된 KoreAves의 조류 기록 읽기 방법](/koreaves-ecolyst-public-qa-ko/)

**On November 29, 2026, [Ecolyst published a question-and-answer feature about KoreAves](https://ecolyst.org/koreaves).** The questions cover the purpose of the project, how it is maintained and why a bird map needs an explanation of its underlying records. It gave me a way to describe the development decisions behind a public bird reference without turning the map into a claim it cannot support.

I built [KoreAves](https://koreaves.com/) around a practical task: find a South Korean bird, follow its name to the relevant evidence and understand what the regional view represents. The current reference covers **597 species and 20 subspecies, 617 taxa in total**, from the national checklist. The explorer organizes eligible records across **17 first-level administrative divisions**. These numbers describe the reference and its map structure, not the number of birds living in South Korea.

<figure>
  <img src="/assets/images/portfolio/koreaves-gis.jpg" alt="Previously published KoreAves GIS interface showing regional bird-record evidence and navigation toward source information." width="1440" height="900" loading="lazy" style="width:100%;height:auto;">
  <figcaption>The project's existing GIS interface, not an image borrowed from Ecolyst.</figcaption>
</figure>

## What a coloured region can actually tell you

An observation map is easy to glance at and harder to interpret. If a region is shaded, the view has qualifying observation evidence for that taxon. It does not tell you how many birds live there. An unshaded region may reflect missing observations, differences in survey effort or a gap in the data available to the atlas.

This distinction shaped the software. The reference links checklist names, source records and the subset of evidence suitable for a particular regional view. That lets readers move past the colour of a map and examine why it appears there. The [methodology page](https://koreaves.com/methodology/) explains the limits of the representation.

## A short exercise for readers or educators

Open the [bird explorer](https://koreaves.com/gis/) and choose a taxon. Check which regions have eligible records. Follow the associated evidence and the checklist name used for that view. Then find an unshaded region and ask whether the map proves the species is absent. It does not: the honest answer requires examining the available records and coverage.

The [Ecolyst Q&A](https://ecolyst.org/koreaves) is a published project profile, not a measurement of classroom adoption or learning outcomes. Together with my earlier [One Earth development article](/koreaves-oneearth-author-achievement-en/), it shows two sides of the same work: building a traceable evidence interface and explaining its boundaries to readers outside the project.
