---
title: "Why Space Atlas rotates quiz questions and checks the lesson first"
description: "Space Atlas uses 10 questions from a 16-item bank on 27 astronomy lessons and its homepage. See the real source checks, a practical student activity, and why a practice score is not a learning outcome."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /space-atlas-quiz-practice-evidence-20261211-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /space-atlas-quiz-practice-evidence-20261211-ko/
tags: ["Space Atlas", "Astronomy", "Learning quizzes", "Question banks", "Science education", "Evidence"]
image: /assets/images/dev/space-atlas-quiz-20261211/quiz-private-results-source.webp
image_width: 750
image_height: 490
published: true
related_urls:
  - /space-atlas-moon-fallback-20261211-en/
  - /space-atlas-student-en/
seo:
  title: "Space Atlas quizzes: 10 of 16 questions, checked against each lesson"
  description: "Learn how Space Atlas selects 10 questions from 16, brings back six unseen items in a second round, and ties 448 items to teaching text on 28 pages."
---

> 한국어: [Space Atlas 퀴즈는 왜 매번 다른 문제를 낼까?](/space-atlas-quiz-practice-evidence-20261211-ko/)

**A Space Atlas quiz draws 10 questions from a bank of 16 on each astronomy lesson.** A second round includes the six questions you did not see in the first round, rather than simply moving the same answer choices around. This is available on the site's 27 astronomy lessons and homepage. The questions have also been checked against material that appears *before* the quiz on their own lesson page.

That addresses two problems I wanted to avoid while building the learning activities: repeating the same small set of prompts and asking students to guess facts a page never taught.

## Try it with a real science question

Open the [Venus and Mercury temperature comparison](https://spaceatlasedu.org/solar-system/temperature-comparison/). Before opening its Quick Check, read the explanation and compare what an average surface temperature tells you about Venus with the extreme daytime and nighttime temperatures on airless Mercury.

Answer the ten questions, reading the explanation after each choice. At the end, the page shows how many answers you chose correctly on the **first try**, plus a question-by-question review. Then start another round. With 16 items in the pool and ten used previously, the selector brings in all six previously unseen questions. The other four can recur.

For another example, the [eclipse lesson](https://spaceatlasedu.org/moon/eclipses/) lets you change the Moon's orbital alignment before checking why not every new or full Moon produces an eclipse. These are different lessons, so each has its own question bank.

<figure>
  <img src="/assets/images/dev/space-atlas-quiz-20261211/quiz-private-results-source.webp" alt="Space Atlas isolated preview showing a ten-question practice result, a first-choice score of seven out of ten, feedback and a disabled community comparison. This is not a student record." width="750" height="490" loading="lazy" decoding="async" style="display:block;max-width:750px;width:100%;height:auto;margin:auto;">
  <figcaption>An illustrative result from the original project's isolated release-preview build, 5 December 2026. The 7/10 figure is a demonstration, not a real student's score or a community average. <a href="https://github.com/saramjh/space_atlas_student/blob/8830e3a40b00ac8a64bdfde3fe4f0820a05570e0/docs/screenshots/quiz-private-results-2026-12.webp">Original first-party image</a>.</figcaption>
</figure>

## How the question pool changed

The [original source change on 5 December](https://github.com/saramjh/space_atlas_student/commit/00db4e224e4f7bd449d529b055d6a67fb024eeb0) introduced ten-question selection from sixteen items. There are **28 routes × 16 items = 448 authored question IDs**. The [public selector](https://spaceatlasedu.org/assets/js/quiz-selection.js) gives questions absent from the immediately preceding round priority; it also varies the order of answer choices.

A separate [lesson-alignment change](https://github.com/saramjh/space_atlas_student/commit/c5b1a3984b8035bb1dd14dd953e2db673b85a6ca) revised **79 questions across 24 routes**. Some earlier prompts depended on off-page knowledge or introduced terms students had not met. In the revised bank, each of the 448 question IDs is linked to a quotation from teaching text that appears earlier on the same page. The [alignment audit](https://github.com/saramjh/space_atlas_student/blob/c5b1a3984b8035bb1dd14dd953e2db673b85a6ca/docs/QUIZ_LESSON_ALIGNMENT_20261205.md) records how that rule is checked.

For example, the temperature lesson now asks about its comparison of Venus's atmosphere, Mercury's temperature range and the displayed reference values. The eclipse lesson uses its node-alignment model instead of expecting unrelated eclipse facts.

A source quote in the right place is an engineering check on *what the lesson introduces*. It does not prove the question is age-perfect or that students understand the explanation.

## What a score means here

A result is a private practice review in the browser. According to the project's [published source documentation](https://github.com/saramjh/space_atlas_student#quizzes-and-privacy-gated-learning-insights), the separate quiz-answer collection service remains disabled. There are no measured community quiz averages to show. This is a statement about the quiz collector, not a promise that the wider website has no analytics or advertisements.

Scores from two rounds use partly different questions. A higher second-round score therefore **cannot by itself demonstrate learning gains**. I have not claimed school adoption or independently validated test quality.

On 11 December I checked the live quiz containers on all 28 routes (28/28 HTTP 200), the public selection scripts and rendered four-option questions on the homepage, temperature comparison and eclipses pages. I did not submit student answers or activate the analytics backend. [Source and readback manifest](/assets/data/dev-space-atlas-quiz-evidence-20261211.json).

The earlier [Moon Phases fallback article](/space-atlas-moon-fallback-20261211-en/) explains how one lesson keeps its basic diagram and quiz separate from optional 3D rendering. This case is about the practice design. The [Space Atlas portfolio](/portfolio/space-atlas/) contains the broader product work.
