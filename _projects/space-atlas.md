---
layout: project
portfolio_ui: true
last_modified_at: 2026-12-11
title: "Space Atlas | Project case study"
description: "Browser-based space-science models that let students change variables and inspect why textbook diagrams simplify reality."
slug: space-atlas
order: 2
name: Space Atlas
subtitle: Interactive astronomy for learners
field: Education / scientific visualisation
summary: Browser-based space-science models that let students change variables and inspect why textbook diagrams simplify reality.
archive_description_ko: "학생이 달의 위상, 지구의 계절, 행성 크기 등을 직접 조작하며 살펴볼 수 있는 우주 과학 학습 도구입니다."
archive_search_terms:
  - '우주 교육'
  - '우주 과학'
  - '천문학'
  - '과학교육'
  - '인터랙티브 학습'
image: /assets/images/portfolio/space-atlas-desktop.jpg
image_alt: Screenshot of the Space Atlas interactive 3D solar system homepage and planet inspector
site_url: https://spaceatlasedu.org/
writing_url: /space-atlas-eusci-diagrams-en/
status: Publicly available
stack:
  - JavaScript
  - Three.js
  - Canvas 2D
  - HTML / CSS
  - GitHub Pages
---
## The problem

Static diagrams make it easy to memorise astronomy vocabulary while missing the physical relationships between scale, position, illumination, and observation.

## What I built

A collection of interactive learning models, including Moon phases, Earth seasons, orbital motion, planetary scale, and exoplanet transits. Students can adjust variables and compare different views.

## Engineering decisions

- Expose assumptions and simplifications in classroom models.
- Pair interactive scenes with explanatory text and the next relevant topic.
- Use 3D where spatial reasoning is useful and 2D where it is clearer.
- Keep controls usable on smaller screens.

## Scientific claims in the live lessons

In [PR #2](https://github.com/saramjh/space_atlas_student/pull/2), I corrected four astronomy explanations, including the scale of the illustrative solar-system model and the uncertainty of a Milky Way–Andromeda merger. The revised text is on the live site. My [English development note](/space-atlas-science-accuracy-en/) and [Korean edition](/space-atlas-science-accuracy-ko/) link the exact pages and NASA evidence. This was a lesson-copy correction, not a physics-engine change.

## Published writing and educator discovery

[EUSci published my astronomy essay, *Three Space Diagrams, Three Missing Clues*, on November 10, 2026](https://eusci.org.uk/2026/11/10/three-space-diagrams-three-missing-clues/). It carries my author credit and explains missing viewpoints in familiar diagrams of Moon phases, seasons and eclipses. I developed those explanations while building the Space Atlas learning models. The [English development note](/space-atlas-eusci-diagrams-en/) and [Korean edition](/space-atlas-eusci-diagrams-ko/) connect the published article to the interactive lessons.

Space Atlas also appears in the [NCASE Programs directory](https://ncase.org/programs/). Its [English record](/space-atlas-ncase-programs-en/) and [Korean record](/space-atlas-ncase-programs-ko/) explain the listing and its limits. I published a separate [Moon Phases activity on Share My Lesson](/space-atlas-share-my-lesson-en/) in October 2026, pairing the simulator with a prediction and explanation worksheet for grades 4 to 8. The [Korean activity note](/space-atlas-share-my-lesson-ko/) documents the same resource.

These are verifiable publications and discovery routes. They do not establish school endorsement, classroom adoption or learning outcomes. For the original engineering overview, see [English](/space-atlas-student-en/) or [Korean](/space-atlas-student/).


## Find teaching materials from a free lesson

The [December 9 source update](https://github.com/saramjh/space_atlas_student/commit/8830e3a40b00ac8a64bdfde3fe4f0820a05570e0) added an **Explore teaching resources** link near the top of six Space Atlas pages. It jumps to the educator section of the same lesson. If you are preparing an activity, these links go straight to the corresponding sections:

- **Moon and Earth:** [Moon phases](https://spaceatlasedu.org/moon/phases/#educator-resources), [Earth's seasons](https://spaceatlasedu.org/earth/seasons/#educator-resources), [Solar and lunar eclipses](https://spaceatlasedu.org/moon/eclipses/#educator-resources).
- **Scale and motion:** [Planet distances](https://spaceatlasedu.org/solar-system/distance-scale/#educator-resources), [Gravity and orbits](https://spaceatlasedu.org/solar-system/gravity-and-orbits/#educator-resources).
- **Start from the homepage:** [Space Atlas teaching resources](https://spaceatlasedu.org/#educator-resources).

The interactive models are free to open. Their educator sections may also include optional **paid classroom kits**; those are separate from the free simulations. On December 11, I checked that all six live pages had both the jump link and its target. That verifies the navigation path, not teacher adoption or learning outcomes.


## Accepted open-source resource-list contributions

Between October 16 and November 6, 2026, **six pull requests I submitted were merged into independently maintained education and science resource lists.** The edits made Space Atlas's working astronomy models easier to find in collections for study, home learning and science. The original records include [Awesome Study Resources PR #404](https://github.com/StudentSuite/awesome-study-resources/pull/404) and [Awesome Physics PR #19](https://github.com/wbierbower/awesome-physics/pull/19).

The [English record of all six merges](/space-atlas-community-list-merges-en/) and [Korean explanation](/space-atlas-community-list-merges-ko/) link to each original pull request, including a later domain correction that was not counted as another placement. These merges document accepted resource-list edits; classroom use and learning outcomes have not been measured.

## From ten quiz questions to the lesson evidence

The [Space Atlas quiz practice case](/space-atlas-quiz-practice-evidence-20261211-en/) and [Korean edition](/space-atlas-quiz-practice-evidence-20261211-ko/) show how each of 27 lessons and the homepage selects 10 items from a 16-question pool. The case also explains why the 448 authored items were linked back to their own lessons and why private practice scores are not student outcome data.

## Earth seasons activity

The [English case study](/earth-seasons-no-tilt-experiment-en/) and [Korean edition](/earth-seasons-no-tilt-experiment-ko/) describe a guided 12–15-minute activity for grades 5–8. Students compare Earth's usual 23.5° axial tilt with a hypothetical 0° tilt using a globe and an LED lamp. The original [two-page worksheet](https://spaceatlasedu.org/assets/handouts/earth-seasons-no-tilt.html) is available on Space Atlas. For the interactive model, open the [Earth seasons simulator](https://spaceatlasedu.org/earth/seasons/?utm_source=saramjh_portfolio&utm_medium=referral&utm_campaign=space_atlas_earth_seasons). The case studies also document its appearance in The Home Ed Daily's science directory; they do not establish classroom use or an original listing date.

## Explore a model

Open [Gravity Lab](https://spaceatlasedu.org/solar-system/gravity-lab/) to compare a 3.0 m/s jump across worlds, or try [Moon Phases](https://spaceatlasedu.org/moon/phases/) to explore lunar illumination.

The new [English case study](/space-atlas-gravity-lab-moon-orbit-catcher-en/) and [한국어 개발 기록](/space-atlas-gravity-lab-moon-orbit-catcher-ko/) explain the Gravity Lab comparison, the separate Flight Trials game and Moon Orbit Catcher. They also cover where the simplified models stop matching the physical systems. The [original introduction](/space-atlas-student-en/) describes the initial project scope.
