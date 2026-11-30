---
title: "KoreAves의 617개 분류군에 영문 표시명을 제공하며"
description: "KoreAves의 2026년 11월 업데이트에서 597종과 20아종 모두에 영문 표시명을 제공했다. 조합형 아종 표시명과 독립적인 통용명의 차이를 설명한다."
date: 2026-11-28
tags: ["KoreAves", "한국 조류", "분류학", "영문 표시명", "데이터 출처"]
permalink: /koreaves-english-display-labels-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /koreaves-english-display-labels-en/
published: true
seo:
  title: "KoreAves의 617개 분류군 영문 표시명"
  description: "KoreAves 2026년 11월 업데이트에서 597종과 20아종 모두에 영문 표시명을 제공했다. 12개 조합형 아종 표시명의 의미와 한계를 살펴본다."
---

> English version: [What an English display label means in a 617-taxon bird checklist](/koreaves-english-display-labels-en/)

영문 이름이 붙은 조류 목록을 보면 모든 값이 독립적인 통용명이라고 생각하기 쉽습니다. 종과 아종은 서로 다른 분류학적 계급이고, 화면에 표시되는 문자열도 그 계급과 관계를 따라 읽어야 합니다.

2026년 11월 26일 KoreAves 업데이트에서 채택한 한국 조류 기준 목록 617개 분류군 모두에 영문 표시명을 제공했습니다. 이제 목록 전체를 영어 표시명으로 탐색할 수 있습니다. 기준 분류군의 정체성과 관찰 기록은 그대로 유지했습니다.

## 먼저 617개 분류군의 기준부터

현재 목록은 국립생물자원관의 「국가생물종목록」 2025년판 v1.0을 기준으로 합니다.

- 조류 597종
- 조류 20아종
- 합계 617개 분류군

종과 아종을 합쳐 617종이라고 부르면 기준이 달라집니다. KoreAves에서는 두 계급을 구분해 표시합니다. 이번 영문 표시명 업데이트도 같은 기준 목록을 유지합니다.

## 11월 26일 업데이트에서 달라진 점

업데이트 기록은 영문 표시명 작업을 다음과 같이 설명합니다.

- 이전에 비어 있던 명칭 44개를 검토된 동일 계급 참조 관계로 연결했습니다.
- 역사적 명칭 4개와 출처가 있는 아종 명칭 또는 표시 8개를 추가했습니다.
- 아종 표시명 12개는 상위 종의 영문명과 아종명을 결합한 형태입니다. 업데이트는 이 값들을 독립적인 통용명이 아닌 표시명으로 구분합니다.

사진 표시 방식, 검색 결과 행 전체의 선택 동작, 마우스와 터치 환경의 툴팁 동작도 함께 개선했습니다. 정식 업데이트 기록은 [English display names for all 617 taxa](https://koreaves.com/updates/english-display-names/)에서 확인할 수 있습니다.

## 표시명과 통용명은 같은 말이 아닙니다

KoreAves의 각 분류군에는 학명과 계급이 있습니다. 영문 표시명은 독자가 목록에서 해당 분류군을 찾고 읽을 수 있도록 화면에 보여주는 값입니다. 두 정보는 연결되지만 역할은 다릅니다.

아종 표시명 12개는 상위 종의 영문명 뒤에 아종명을 붙인 형태입니다. 이 조합은 목록에서 아종을 찾기 위한 표시 방식입니다. 각각이 별도의 국제 공통명으로 채택됐다는 뜻은 아닙니다.

이 구분을 놓치면 화면의 문자열을 실제 분류학적 이름이나 통용명보다 강한 의미로 받아들일 수 있습니다. KoreAves에서는 표시명과 분류군의 정체성, 원천 기록을 서로 다른 정보로 유지합니다.

실제 항목을 비교하면 차이가 분명합니다. 종 [중대백로(*Ardea alba*)](https://koreaves.com/species/ardea-alba/)의 영문 표시명은 `Great Egret`입니다. 아종 [대백로(*Ardea alba alba*)](https://koreaves.com/species/ardea-alba-alba/)에는 `Great Egret (alba)`라는 표시명이 쓰입니다. 괄호 속 `alba`는 조합형 표시 규칙에 따른 부분이며, 그 문자열만으로 독립된 표준 영문 통용명이 인정됐다고 볼 수는 없습니다. 11월 30일 두 공개 페이지와 매니페스트의 계급·표시명을 확인했습니다.

## 공개 매니페스트에서 확인한 범위

11월 26일 공개 당시 확인한 데이터 매니페스트 버전은 `evidence-v1-3cf525699943`이었습니다. 617개 분류군 모두에 `identity.english_name` 값이 있었습니다. 11월 30일 [현재 공개 매니페스트](https://koreaves.com/data/koreaves-evidence-release.json)를 다시 확인했을 때 버전은 `evidence-v1-009cc43f69a4`였으며, 종 597개와 아종 20개 모두에 영문 표시명이 있었습니다.

이 검사는 영문 표시 필드가 전체 목록에 채워졌는지 확인한 결과입니다. 각 이름이 모든 국가 목록이나 탐조 커뮤니티에서 통용된다는 의미는 아닙니다. 번역의 적절성이나 분류학적 판단 전체를 독립적으로 재검토한 결과도 아닙니다.

이번 업데이트에서 기준 분류군의 정체성과 관찰 기록은 그대로 유지됐습니다. 데이터셋의 범위와 출처별 역할은 [데이터셋 설명](https://koreaves.com/dataset/)과 [방법론](https://koreaves.com/methodology/)에서 확인할 수 있습니다.

## 실제 목록에서 확인하기

[전체 종·아종 목록](https://koreaves.com/species/browse/)에서 한글명, 영문 표시명 또는 학명으로 분류군을 찾을 수 있습니다. 예를 들어 [물까치(Azure-winged Magpie)](https://koreaves.com/species/cyanopica-cyanus/) 페이지에서는 영문 표시명, 학명, 한글명이 함께 보입니다. 지역별 기록 근거는 이름과 별도의 영역에서 확인합니다.

KoreAves의 전체 목적과 자료 구조는 [한국 조류 지도와 기록 출처를 함께 확인하는 법](/koreaves-bird-evidence-atlas/)에 정리했습니다. 기록을 지도에 연결할 때 지켜야 할 해석상의 한계는 [BOU에 게재된 KoreAves 기고](/koreaves-bou-when-records-become-maps-ko/)에서도 설명했습니다.

영문 표시명은 617개 분류군을 영어로 탐색하는 진입점입니다. 각 표시명을 해당 분류군의 계급과 원천 기록에 연결해 읽을 수 있도록 유지하는 것이 이번 작업의 목적입니다. 명칭이나 연결에 오류가 보이면 [KoreAves 정정·기여 안내](https://koreaves.com/contact/)에 해당 분류군과 근거 자료를 알려주세요.
