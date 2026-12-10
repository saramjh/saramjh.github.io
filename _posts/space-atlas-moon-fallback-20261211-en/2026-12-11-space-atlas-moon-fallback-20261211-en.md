---
title: "Learning Moon phases when 3D cannot load: a Space Atlas fallback"
description: "A source-verified Space Atlas change keeps its Moon phase diagram and quiz logic separate from optional WebGL rendering. Includes a short lesson activity and the limits of the evidence."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /space-atlas-moon-fallback-20261211-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /space-atlas-moon-fallback-20261211-ko/
tags: ["Space Atlas", "Moon Phases", "WebGL", "Accessibility", "STEM Education", "Progressive Enhancement"]
image: /assets/images/portfolio/space-atlas-moon-phases.png
image_width: 1280
image_height: 820
published: true
seo:
  title: "Moon phases without 3D: Space Atlas SVG fallback and quiz"
  description: "Space Atlas now starts with a 2D Moon orbit diagram and keeps quiz initialization separate from optional 3D rendering. Original code, live lesson, and scope."
---

> 한국어판: [3D가 열리지 않아도 달의 위상을 배울 수 있게](/space-atlas-moon-fallback-20261211-ko/)

**The [Space Atlas Moon Phases lesson](https://spaceatlasedu.org/moon/phases/) now starts with a 2D Sun–Earth–Moon diagram, even before its optional 3D scene is ready.** The orbit controls and quiz initialisation are separated from the 3D renderer. I verified the [original change on 5 December 2026](https://github.com/saramjh/space_atlas_student/commit/3f9c3af90653f383f7d0b81b796fd49eff9d93e0) and checked the publicly served page and JavaScript on 11 December.

The student's question is straightforward: why does the bright part of the Moon change? That question should remain visible if a graphics library or WebGL scene cannot load.

## The model shown before 3D starts

<figure>
  <img src="/assets/images/portfolio/space-atlas-moon-fallback-20261211.svg" width="640" height="600" loading="lazy" alt="Space Atlas's 2D fallback: Earth at the centre of a circular orbit with the Moon on the right, a dashed sightline and sunlight coming from the left." style="display:block;width:100%;max-width:560px;height:auto;margin:auto;">
  <figcaption>A static copy of the SVG orbit diagram in the live lesson on 11 December 2026. In the actual page, the slider and orbit gestures move the Moon. Sizes and distances are not to scale.</figcaption>
</figure>

The HTML includes the `moonSystemFallback` SVG and an initial phase explanation. The 3D canvas starts hidden. Once the optional module and scene are ready, the page can show the 3D view instead. If scene creation fails or the WebGL context is lost, the code displays the 2D view.

The order of JavaScript initialisation matters. The lesson calls `initQuiz` before starting `initMoonSpatialModel`. A failed optional graphics import therefore does not, by itself, prevent the quiz from being initialised. The [public JavaScript source](https://spaceatlasedu.org/assets/js/moon-phases.js) shows this separation.

## Try the phase question

1. Open the [Moon Phases lesson](https://spaceatlasedu.org/moon/phases/). Before touching the model, predict **how much of the Moon's visible disk is bright at First Quarter**.
2. Move the 0–360° orbit slider or choose a phase preset. Compare the top-down Sun–Earth–Moon arrangement with the illuminated disk shown from Earth.
3. Read the explanation and check your prediction with the quiz. First Quarter is about a quarter of the way through the phase cycle. Roughly **half of the visible disk** is illuminated.

Ordinary Moon phases are caused by changing viewing geometry, not Earth's shadow falling across the Moon. This teaching model simplifies the orbit and maps one phase cycle to about 29.5 days. It is not a local night-sky forecast or an eclipse prediction.

## What the release evidence shows

Before the change, the page imported Three.js during its initial module load. The revised code loads it inside an optional 3D initialisation function. The [repository's regression checks](https://github.com/saramjh/space_atlas_student/blob/3f9c3af90653f383f7d0b81b796fd49eff9d93e0/ci/verify_moon_learning_geometry.mjs) cover the initial SVG, delayed 3D import, quiz order and WebGL context-loss handler.

On 11 December 2026, the live lesson and `moon-phases.js` returned **HTTP 200**, and their source contained these fallback paths. This verifies the published implementation, not compatibility across every low-powered device, school network or browser. The interactive slider and quiz still need the core JavaScript to run. The static diagram and explanation can appear without it. This change is not a claim that the entire website works offline.

The original file paths, observation date and live response hashes are also recorded in the [source and live-readback JSON](/assets/data/dev-space-atlas-moon-fallback-20261211.json).

My earlier [Moon Orbit Catcher write-up](/space-atlas-gravity-lab-moon-orbit-catcher-en/) covered the scientific model behind the activity. This update is about keeping the learning route available when the optional graphics layer fails. The [Space Atlas project case](/portfolio/space-atlas/) links to the wider engineering and lesson work.
