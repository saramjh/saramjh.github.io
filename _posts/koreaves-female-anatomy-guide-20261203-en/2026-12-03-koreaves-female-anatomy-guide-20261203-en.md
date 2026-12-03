---
title: "How KoreAves refined female anatomy art without inventing bird details"
description: "The November 2026 KoreAves release refined 606 female bird illustrations, retained ten earlier files and kept one shared representation. What the source and QA rules actually show."
date: 2026-12-03
tags: ["KoreAves", "Bird Data", "Anatomy", "Image Quality", "Scientific Data"]
permalink: /koreaves-female-anatomy-guide-20261203-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /koreaves-female-anatomy-guide-20261203-ko/
image: /assets/img/dev/koreaves-female-anatomy-guide-20261203/koreaves-female-anatomy-guide-en.png
image_width: 1200
image_height: 630
published: true
seo:
  title: "KoreAves: improving 606 female bird illustrations without inventing detail"
  description: "A source-backed account of how 606 female illustrations were refined, ten original images retained, and one male/female image shared, with a clearer bird Guide."
---

> 한국어판: [KoreAves 암컷 도판 606개를 다듬고도 일부를 교체하지 않은 이유](/koreaves-female-anatomy-guide-20261203-ko/)

Sharper edges can make an illustrated bird easier to read. They can also make a weak colour boundary look like a real plumage marking. **The November 29, 2026 KoreAves release reports 606 refined female illustrations, ten previous female images retained, and one shared male/female representation for Eurasian Oystercatcher.** Those are the published outcomes in the [original release note](https://koreaves.com/updates/female-anatomy-and-guide/). They are not 617 newly redrawn birds or 617 scientifically certified images.

<figure>
  <img src="/assets/img/dev/koreaves-female-anatomy-guide-20261203/koreaves-female-anatomy-guide-en.png" alt="Source-based overview of the November KoreAves female illustration decisions: 606 refined files, ten previous female images retained, and one shared male/female image for Eurasian Oystercatcher. Technical image QA is explicitly separate from biological validation." width="1200" height="630" loading="lazy" style="display:block;width:100%;height:auto;">
  <figcaption>The three outcomes reported in the release note. This original diagram contains no copied bird art and is not a measured chart of biological accuracy.</figcaption>
</figure>

## The image quality rule that mattered

The published [illustration methodology](https://koreaves.com/methodology/#method-illustrations) describes non-generative raster processing: bounded edge restoration and adjustments around local colour transitions, with adaptive processing strength. It does not claim to generate new feather patterns or recover biological features that were missing from the original.

The release checks compare source-image hashes, canvas and transparency preservation, protected edges, colour deviation and output size. If a candidate does not meet the checks, or requires biological review, the previous image remains. The public release gives **ten retained images** but does not identify a separate reason for each one. Retention is a deliberate outcome, not something to hide from the release count.

Eurasian Oystercatcher (*Haematopus ostralegus*) has the same source illustration in both sex positions. I checked the image references on its [live species page](https://koreaves.com/species/haematopus-ostralegus/#species-anatomy): Male and Female use the same URL. That display decision does not assert that all biological characteristics are identical between sexes.

## An illustration is not a measurement

The anatomy interface highlights approximate body regions and can bring a region into focus. A visual focus area is not an instrument for obtaining bill length, body mass or wing measurements. Published values need their own sources and definitions. Even successful edge tests and synthetic-blur checks cannot establish an anatomical fact that the input did not support.

That distinction also shapes the [KoreAves species trait evidence case](/koreaves-trait-evidence-types-en/). Reported measurements, literature summaries, bounds and estimates keep their own labels. The illustration pipeline separately checks taxon identity, imagery and presentation. The November female-art revision did not change existing measurements or regional occurrence evidence.

## The working reader path

On December 3 I opened [Oriental Magpie](https://koreaves.com/species/pica-serica/#species-anatomy), [Ring-necked Duck](https://koreaves.com/species/aythya-collaris/#species-anatomy) and [Eurasian Oystercatcher](https://koreaves.com/species/haematopus-ostralegus/#species-anatomy) in a 390px mobile Chrome viewport. All three public pages returned HTTP 200. The Male and Female controls changed their pressed state and moved the illustration to the selected view. No JavaScript errors or horizontal overflow appeared in those samples. The Oystercatcher's two image references were identical, as the release describes.

The expanded [Guide](https://koreaves.com/guide/) makes the next step clearer. Its [anatomy section](https://koreaves.com/guide/#guide-anatomy) shows how to focus a body region; its [ecology and breeding section](https://koreaves.com/guide/#guide-ecology) explains reported values and ranges; the [map section](https://koreaves.com/guide/#guide-map) explains what regional evidence can and cannot mean. The published examples use an Oriental Magpie anatomy view and illustrated ecology and map screens. This connects the controls to the evidence needed to interpret them.

## What the verification establishes

The **606 + 10 + 1** partition comes from the public November 29 release note. My read-only test checked three species pages and the Guide, not a pixel-by-pixel comparison of all 606 changed images. The source methodology distinguishes technical restoration from biological validation; I did not independently assess every species illustration or measure an effect on learning or adoption.

The useful source trail is the [original release note](https://koreaves.com/updates/female-anatomy-and-guide/), the [illustration quality methodology](https://koreaves.com/methodology/#method-illustrations), and the [working anatomy Guide](https://koreaves.com/guide/#guide-anatomy). For the broader separation between species identity and documented occurrence records, see the [KoreAves project case study](/portfolio/koreaves/).
