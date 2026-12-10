---
title: "Making teaching resources easier to find inside a Space Atlas lesson"
description: "A small navigation change connects six free Space Atlas pages to their existing teacher materials. Try the Moon Phases and Earth Seasons worksheets and inspect the original code."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /space-atlas-educator-resource-navigation-20261211-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /space-atlas-educator-resource-navigation-20261211-ko/
tags: ["Space Atlas", "Teacher resources", "Astronomy education", "Navigation", "Accessibility", "Developer notes"]
image: /assets/images/dev/space-atlas-educator-navigation-20261211/moon-phases-resource-path-original.png
image_width: 1200
image_height: 630
published: true
related_urls:
  - /space-atlas-education-resource-paths-en/
  - /space-atlas-moon-fallback-20261211-en/
seo:
  title: "Space Atlas: find teaching resources from free astronomy lessons"
  description: "A source-verified in-page link now leads from six free Space Atlas lesson introductions to teacher resources. See the Moon Phases path, free printables and code."
---

> 한국어판: [무료 천문학 수업에서 교사용 자료를 바로 찾게 만든 방법](/space-atlas-educator-resource-navigation-20261211-ko/)

**Space Atlas now links directly from the introduction of its homepage and five astronomy lessons to teaching resources further down the same page.** The link reads “Explore teaching resources”. I added it on 9 December 2026 so a teacher can find the existing materials without working through the entire simulator first.

The simulations remain free to explore. On some lessons, the resource area includes a free printable guide; separately, optional paid classroom kits are linked there. The new jump link does not itself start a download or purchase.

## Follow the path in a real lesson

Open [Moon Phases](https://spaceatlasedu.org/moon/phases/). Near the opening explanation, select **Explore teaching resources**. The browser moves to the teaching-materials section of that page. From there, you can open the [free printable Moon Phases teacher guide and student worksheet](https://spaceatlasedu.org/assets/handouts/moon-phases-cer.html) or return to the interactive model to compare what the Sun illuminates with what an observer sees from Earth.

The [Earth Seasons lesson](https://spaceatlasedu.org/earth/seasons/) follows the same path. Before using the [free Earth Seasons worksheet](https://spaceatlasedu.org/assets/handouts/earth-seasons-no-tilt.html), a class can compare the model's 23.5° tilt with the 0° setting and describe changes in sunlight angle. Both printable pages were publicly reachable when I checked on 11 December.

<figure>
  <img src="/assets/images/dev/space-atlas-educator-navigation-20261211/moon-phases-resource-path-original.png" alt="Two original Space Atlas Moon Phases interface captures: the Explore teaching resources link below the lesson introduction, followed by the existing educator materials panel on the same page." width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;">
  <figcaption>Two portions of the public Moon Phases interface, captured on 11 December 2026. The top shows the lesson entry link; the lower panel is its destination. These are original first-party UI captures, not a classroom-use or sales report.</figcaption>
</figure>

## What changed in the source

The [9 December source commit](https://github.com/saramjh/space_atlas_student/commit/8830e3a40b00ac8a64bdfde3fe4f0820a05570e0) is deliberately small. It adds a visible link near the beginning of the homepage and five relevant lessons. Where needed, the existing educator panel receives the <code>educator-resources</code> anchor ID. CSS gives the link a minimum touch target, a visible keyboard-focus outline and space above the anchor after scrolling.

The affected paths are the [homepage](https://spaceatlasedu.org/#educator-resources), [Moon Phases](https://spaceatlasedu.org/moon/phases/#educator-resources), [eclipses](https://spaceatlasedu.org/moon/eclipses/#educator-resources), [Earth Seasons](https://spaceatlasedu.org/earth/seasons/#educator-resources), [solar-system distance scale](https://spaceatlasedu.org/solar-system/distance-scale/#educator-resources) and [gravity and orbits](https://spaceatlasedu.org/solar-system/gravity-and-orbits/#educator-resources). This change did not create six new teaching kits. It made their existing page sections easier to locate.

## Why I kept the lesson and materials together

A teacher visiting from a search result may want the teaching sequence; a learner may only want to use the model. Keeping one free lesson URL for both audiences avoids sending either to an unrelated directory. The short link makes the teacher route visible without placing purchase information ahead of the scientific question.

I tested all six public routes at 390px and 1280px in a real browser. Each returned HTTP 200, had one entry link and one matching destination, and moved to <code>#educator-resources</code> when clicked. None of those twelve checks showed horizontal overflow. This verifies the navigation works in the inspected layouts; it does not establish how often teachers click or use the materials. [Original public-source verification record](/assets/data/dev-space-atlas-educator-navigation-20261211.json).

For the earlier work that brought Space Atlas to outside teacher directories, see my [NCASE and Share My Lesson write-up](/space-atlas-education-resource-paths-en/). The [Moon Phases fallback case](/space-atlas-moon-fallback-20261211-en/) covers a different problem: keeping a lesson usable when optional 3D rendering fails.
