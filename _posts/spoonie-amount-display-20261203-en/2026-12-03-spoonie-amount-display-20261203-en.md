---
title: "Spoonie now shows kitchen fractions without hiding the real quantity"
description: "Three merged changes make scaled recipe quantities easier to read, distinguish approximations from exact values, and avoid false zeroes for tiny amounts."
date: 2026-12-03
tags: ["Spoonie", "Recipe", "TypeScript", "Product Engineering"]
permalink: /spoonie-recipe-amount-readability-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /spoonie-recipe-amount-readability-ko/
image: /assets/img/dev/spoonie-amounts-20261203/spoonie-readable-quantities-og-en.png
image_width: 1200
image_height: 630
published: true
seo:
  title: "Spoonie: readable fractions and truthful scaled ingredient amounts"
  description: "How three merged Spoonie changes keep recipe fractions legible, label rounded quantities, and describe very small amounts without misleading zeroes."
---

> 한국어판: [레시피 양을 조절할 때, 숫자가 사용자를 속이지 않도록](/spoonie-recipe-amount-readability-ko/)

Spoonie already had serving-size and ingredient-reference calculations. The problem was how some results looked in the kitchen. A mixed quantity such as `6 2/3장` was hard to scan. Rounding an awkward scaled value could hide a useful decimal or turn a small positive amount into `0g`.

Three merged changes on December 2, 2026 addressed the **display**, while keeping the underlying quantity calculations separate: [PR #54](https://github.com/saramjh/spoonie/pull/54), [PR #55](https://github.com/saramjh/spoonie/pull/55), and [PR #56](https://github.com/saramjh/spoonie/pull/56).

## What changed for someone cooking

- **Recognisable fractions:** `6 2/3장` now appears as `6⅔장`, and `1 1/2컵` as `1½컵`. The same formatter is used in ingredient lists, adjustment previews and cooking steps.
- **Honest approximations:** An awkward result such as one-seventh of a sheet can display as `약 ⅛장` instead of silently presenting a rounded fraction as exact. An original exact decimal, such as `0.3컵`, stays a decimal.
- **A practical label for tiny quantities:** The initial follow-up used less-than notation for values below 0.1. After testing that in the recipe interface, [PR #56](https://github.com/saramjh/spoonie/pull/56) replaced it with **`아주 조금`** (“a very small amount”) and removed the unit suffix in that case. It does not invent a pinch, spoon or drop.

The display-only `formatDisplayAmount()` and `formatDisplayUnit()` decide how quantities read on screen. The existing `formatAmount()` still supplies machine-readable numeric/ASCII values for RecipeSchema JSON-LD. Saved ingredient quantities and the scaling arithmetic were not changed by this display fix.

## I checked the released adjustment screen

In the public [Mitarashi Dango recipe](https://spoonie.kr/recipes/6eaa37a1-6c0f-4841-aadd-7a2d980fbdbf), the ingredient list shows `1½작은술` and `½큰술`. I then opened *Match the ingredients I have* and changed the reference rice-flour amount from 70g to 1g in real Chrome at 390px and 1440px.

The preview showed the other rice flour at `1g`, dough water as **`약 1.9ml`**, and several smaller sauce and seasoning amounts as **`아주 조금`**. There were no browser JavaScript errors during those checks. This is a preview only; I did not apply or save the adjusted recipe.

<figure>
  <img src="/assets/img/dev/spoonie-amounts-20261203/spoonie-scaled-ingredients-ko.png" alt="Actual Spoonie mobile ingredient-adjustment screen: reference rice flour set to 1g, the second flour at 1g, dough water about 1.9ml, and tiny sauce ingredients marked 아주 조금." width="780" height="1860" loading="lazy" style="display:block;width:min(100%,390px);height:auto;">
  <figcaption>Actual 390px mobile preview, captured December 3, 2026. The public recipe credits Shihoko Ura / Chopstick Chronicles as its original recipe source.</figcaption>
</figure>

## How it was verified

[PR #54](https://github.com/saramjh/spoonie/pull/54) added the typographic fraction display and passed 430 Vitest tests. [PR #55](https://github.com/saramjh/spoonie/pull/55) added bounded precision and approximation marks and passed 447 tests. [PR #56](https://github.com/saramjh/spoonie/pull/56) adjusted the very-small-amount wording and passed 454 tests; its matching [GitHub browser workflow](https://github.com/saramjh/spoonie/actions/runs/46913561636) and Netlify Deploy Preview checks succeeded. Each pull request was merged into the original Spoonie repository.

The live checks establish the screen's displayed quantities, not the accuracy of a finished dish or whether more readers completed a recipe. Spoonie itself warns that seasoning and cooking time may not scale linearly with ingredient amounts.

## Original sources

- [PR #54 — typographic kitchen fractions](https://github.com/saramjh/spoonie/pull/54), [merge commit](https://github.com/saramjh/spoonie/commit/6ad209c24d2c296dc19be39b58cff04c99e1d4b0)
- [PR #55 — bounded quantities and approximation](https://github.com/saramjh/spoonie/pull/55), [merge commit](https://github.com/saramjh/spoonie/commit/3274c1a4a8386e045b0670ff9c75a35ee2931f39)
- [PR #56 — very small amounts](https://github.com/saramjh/spoonie/pull/56), [merge commit](https://github.com/saramjh/spoonie/commit/556b9c52a012416ae31d58d7b8b877e4a2302fc6)
- [Spoonie project case study](/portfolio/spoonie/)
