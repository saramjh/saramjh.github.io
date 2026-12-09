---
title: "먹어도? 개발 기록: 표시기한과 보관 조건을 구분하는 식품 사전"
description: "공개된 먹어도?(FreshExpire)의 식품 100개 항목과 회수 공고 검색. 표시기한·보관 조건·공식 출처를 분리해 설계한 과정을 정리했다."
date: 2026-12-10
modified: 2026-12-10
last_modified_at: 2026-12-10
tags: ["먹어도?", "FreshExpire", "소비기한", "식품 정보", "Next.js", "개발자 포트폴리오"]
archive_search_terms:
  - "유통기한"
  - "보관방법"
  - "식품 회수"

permalink: /freshexpire-source-first-food-lookup-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /freshexpire-source-first-food-lookup-en/
image: /assets/images/dev/freshexpire-evidence-flow-ko.png
image_width: 1200
image_height: 630
published: true
seo:
  title: "먹어도?(FreshExpire) 개발 기록 | 식품 표시기한·보관 조건·회수 조회"
  description: "식품 100개 항목과 공식 회수 공고 검색을 제공하는 먹어도?. 출처와 조건이 다른 정보를 한 화면에서 구분해 보여주기 위한 개발 과정."
---

> English version: [FreshExpire — building a source-linked food-date lookup](/freshexpire-source-first-food-lookup-en/)

**한국어 식품 정보 서비스 [먹어도?(FreshExpire)](https://freshexpire.com/ko/)를 개발해 공개했다.** 2026년 12월 10일 확인한 운영 사이트에서는 식품 100개 항목을 찾아볼 수 있고, 별도의 회수·판매중지 공고 검색도 제공한다. 두부 같은 식품을 검색해 보관 조건에 맞는 참고자료를 살펴보고, 실제 제품의 회수 여부를 공식 공고와 대조할 수 있다.

개발을 시작하며 중요하게 본 문제는 검색 결과의 '며칠'이라는 숫자 하나가 모든 식품에 적용되는 것처럼 읽히는 일이었다. 같은 식품이라도 개봉 여부, 보관 온도, 제품 종류가 다르면 참고자료의 적용 범위가 달라진다. 포장에 적힌 날짜와 일반적인 보관 안내도 서로 같은 정보가 아니다.

## 제품 표시부터 회수 공고까지, 확인 순서를 나누다

<figure>
  <img src="/assets/images/dev/freshexpire-evidence-flow-ko.png" alt="먹어도?에서 제품에 표시된 기한을 확인한 다음 개봉·보관 조건과 근거를 살펴보고, 회수가 의심되는 제품을 공식 공고와 대조하는 흐름을 나타낸 자체 제작 도식." width="1200" height="630" loading="lazy" decoding="async" style="width:100%;height:auto;">
  <figcaption>서비스의 정보 확인 흐름을 설명하기 위해 직접 제작한 도식이다. 식품의 안전을 판정하는 알고리즘이나 이용자 행동 통계는 아니다.</figcaption>
</figure>

[실제 두부 상세 페이지](https://freshexpire.com/ko/food/%EB%91%90%EB%B6%80/)에서는 제품 표시 소비기한과 특정 보관 상태에 관한 참고기간을 구분한다. 자료에 온도나 개봉 조건이 있다면 그 조건과 출처를 함께 표시한다. 소비기한 설정실험의 참고값을 개별 두부의 소비기한을 늘리는 근거로 사용하지 않는 것도 중요한 원칙이다.

[회수·판매중지 공고 조회](https://freshexpire.com/ko/recalls/)는 또 다른 문제를 다룬다. 사용자는 제품명, 업체명, 바코드로 공고를 찾을 수 있지만, 같은 이름이나 바코드만으로 회수 대상을 확정해서는 안 된다. 제품 포장의 업체와 제조일, 표시기한 등을 공식 공고의 조건과 대조하도록 구성했다.

제품 표시, 보관 자료, 회수 공고는 각각 다른 판단 근거다. 세 정보를 한 숫자로 합치는 대신 역할을 구분하는 것이 이 서비스의 설계 출발점이다.

## 실제 구현에서 다룬 문제

식품 항목별로 독립된 Next.js 경로를 구성했다. 프로젝트의 식품 데이터에서 상세 페이지 경로를 생성하고, 검색·목록에서 해당 페이지로 이동할 수 있도록 연결했다. 현재 공개 홈은 식품 100개 항목을 제공하며, 개별 페이지에는 검색 엔진과 독자가 읽을 수 있는 본문·정식 주소(Canonical)·출처 링크를 포함한다.

상세 화면에서는 먼저 답변을 보여주되, 어떤 제품과 조건에 적용되는지 바로 뒤에서 확인할 수 있도록 구성했다. 출처가 제시하는 보관 참고값과 제품 자체의 소비기한을 구별하고, 확인되지 않은 수치를 그럴듯한 평균값으로 채우지 않는다. 회수 공고 검색은 별도의 기능이지만 식품 상세 화면에서 연결된다.

개발하면서 데이터 구조와 화면 순서를 함께 다뤘다. 원자료의 조건과 출처가 빠지지 않도록 정리하고, 검색·상세 페이지·회수 조회에서 필요한 정보를 먼저 찾을 수 있도록 했다. [먹어도?의 편집·출처 기준](https://freshexpire.com/ko/about/)에는 국내 공식 자료를 우선하고 해외 보관 안내는 적용 조건을 구분해 참고한다는 원칙을 공개했다.

## 공개된 화면으로 확인할 수 있는 범위

[식품 사전](https://freshexpire.com/ko/), [두부 상세 페이지](https://freshexpire.com/ko/food/%EB%91%90%EB%B6%80/), [회수 공고 검색](https://freshexpire.com/ko/recalls/)은 2026년 12월 10일 실제로 확인한 운영 화면이다.

이 서비스는 특정 식품을 먹어도 안전한지 자동 판정하지 않는다. 제품에 적힌 소비기한, 실제 보관 이력, 공식 회수 공고가 우선이며, 눈에 띄는 변질 징후가 없다고 안전한 것도 아니다. 검색 유입이나 반복 이용 성과는 별도의 관측이 필요하다.

요리 기록과 레시피 데이터를 다른 방식으로 연결한 사례는 [Spoonie 개발일지](/spoonie-social-cooking-early-users/)에서, 다른 프로젝트는 [개발 포트폴리오](/portfolio/)에서 볼 수 있다.
