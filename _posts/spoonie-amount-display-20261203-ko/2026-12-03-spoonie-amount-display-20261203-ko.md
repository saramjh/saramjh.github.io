---
title: "스푸니의 인분 조절 숫자를 읽기 쉽게 바꾼 이유"
description: "레시피 분수를 자연스럽게 표시하고, 반올림과 극소량을 구분하도록 개선한 세 차례의 병합 기록과 실제 화면 검증."
date: 2026-12-03
tags: ["Spoonie", "레시피", "TypeScript", "제품 개발"]
permalink: /spoonie-recipe-amount-readability-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /spoonie-recipe-amount-readability-en/
image: /assets/img/dev/spoonie-amounts-20261203/spoonie-readable-quantities-og-ko.png
image_width: 1200
image_height: 630
published: true
seo:
  title: "스푸니: 읽기 쉬운 분수와 오해 없는 재료량 표시"
  description: "스푸니 인분 조절에서 분수를 자연스럽게 보여주고 반올림을 알리며 극소량을 0으로 잘못 표시하지 않도록 개선한 과정."
---

> English: [Making Spoonie's scaled recipe amounts easier to read](/spoonie-recipe-amount-readability-en/)

스푸니에는 이미 인분과 기준 재료의 양을 바꾸면 다른 재료도 계산하는 기능이 있었다. 문제는 계산 결과를 **어떻게 보여주느냐**였다. `6 2/3장`처럼 분수가 글자 사이에 끼어 있으면 한눈에 읽기 어렵다. 끝없이 나오는 소수를 무조건 반올림하면 실제로는 0보다 큰 재료량이 `0g`으로 보일 수도 있다.

2026년 12월 2일 병합한 [PR #54](https://github.com/saramjh/spoonie/pull/54), [#55](https://github.com/saramjh/spoonie/pull/55), [#56](https://github.com/saramjh/spoonie/pull/56)에서 이 **표시 문제**를 순서대로 고쳤다. 재료량 계산 자체를 다시 만들지는 않았다.

## 부엌에서 읽는 숫자로

- **분수 표기:** `6 2/3장`은 `6⅔장`, `1 1/2컵`은 `1½컵`처럼 표시한다. 재료 목록과 기준 재료 조절 화면, 요리 진행 화면에 같은 표시 함수를 적용했다.
- **반올림 표시:** 7분의 1장처럼 편하게 표현하기 어려운 값은 `약 ⅛장`으로 보여준다. 반올림한 값을 정확한 분수인 것처럼 숨기지 않는다. 원래 정확히 `0.3컵`인 값은 그대로 소수로 둔다.
- **아주 적은 양:** 처음에는 0.1보다 작은 값을 부등호로 보여줬다. 실제 조리 화면에서 읽기 어렵다는 문제를 확인한 뒤 [PR #56](https://github.com/saramjh/spoonie/pull/56)에서 **`아주 조금`**으로 바꿨다. 이때 단위를 붙여 `아주 조금개` 같은 표현이 나오지 않게 했다. 근거 없는 한 꼬집이나 한 방울로 바꾸지도 않는다.

화면의 `formatDisplayAmount()`와 `formatDisplayUnit()`은 수량을 *표현하는 방식*을 담당한다. RecipeSchema JSON-LD에 쓰는 기존 숫자·ASCII 변환 함수 `formatAmount()`는 그대로다. 저장된 재료량과 인분 비율 계산도 변경하지 않았다.

## 실제 공개 레시피에서 확인했다

공개된 [미타라시 당고 레시피](https://spoonie.kr/recipes/6eaa37a1-6c0f-4841-aadd-7a2d980fbdbf)의 재료에는 `1½작은술`, `½큰술`이 표시된다. 390px 모바일과 1440px 데스크톱 Chrome에서 '가진 재료 양에 맞추기'를 열고 기준 쌀가루를 70g에서 1g으로 바꿔 봤다.

다른 쌀가루는 `1g`, 반죽용 물은 **`약 1.9ml`**, 더 작은 소스·양념 재료는 **`아주 조금`**으로 표시됐다. 두 화면에서 JavaScript 오류는 없었다. 조절 결과를 적용하거나 저장하지는 않고 미리보기만 확인했다.

<figure>
  <img src="/assets/img/dev/spoonie-amounts-20261203/spoonie-scaled-ingredients-ko.png" alt="스푸니 모바일 재료량 조절 화면. 기준 쌀가루 1g, 다른 쌀가루 1g, 물 약 1.9ml, 소량의 양념 여러 가지는 아주 조금으로 표시된다." width="780" height="1860" loading="lazy" style="display:block;width:min(100%,390px);height:auto;">
  <figcaption>2026년 12월 3일 실제 390px 모바일 화면. 공개 레시피에는 원작 Shihoko Ura / Chopstick Chronicles가 별도로 표시돼 있다.</figcaption>
</figure>

## 검증 범위

[PR #54](https://github.com/saramjh/spoonie/pull/54)의 분수 표시 변경은 Vitest 430개, [PR #55](https://github.com/saramjh/spoonie/pull/55)의 정밀도·근삿값 변경은 447개, [PR #56](https://github.com/saramjh/spoonie/pull/56)의 극소량 표현 변경은 454개 테스트를 통과했다. PR #56의 [GitHub 브라우저 워크플로](https://github.com/saramjh/spoonie/actions/runs/46913561636)와 Netlify Deploy Preview 검사도 성공했다. 세 PR 모두 원본 저장소에 병합됐다.

이 결과가 실제 화면 표시를 검증하는 것은 맞지만, 요리를 완성했을 때의 맛이나 이용자 증가까지 증명하지는 않는다. 스푸니 화면도 양념과 조리 시간은 재료량과 반드시 같은 비율로 늘지 않을 수 있다고 안내한다.

## 원본 증빙

- [PR #54 — 읽기 쉬운 분수](https://github.com/saramjh/spoonie/pull/54) · [병합 커밋](https://github.com/saramjh/spoonie/commit/6ad209c24d2c296dc19be39b58cff04c99e1d4b0)
- [PR #55 — 소량과 근삿값](https://github.com/saramjh/spoonie/pull/55) · [병합 커밋](https://github.com/saramjh/spoonie/commit/3274c1a4a8386e045b0670ff9c75a35ee2931f39)
- [PR #56 — 극소량을 아주 조금으로](https://github.com/saramjh/spoonie/pull/56) · [병합 커밋](https://github.com/saramjh/spoonie/commit/556b9c52a012416ae31d58d7b8b877e4a2302fc6)
- [Spoonie 프로젝트 기록](/portfolio/spoonie/)
