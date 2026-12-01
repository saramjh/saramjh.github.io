---
title: "Ecolyst에 KoreAves의 조류 관찰 근거 읽기 방법이 소개됐다"
description: "2026년 11월 29일 Ecolyst가 KoreAves의 출처 기반 조류 지도와 개발 목적을 묻는 Q&A를 게시했다. 지도에서 무엇을 확인해야 하는지 독자가 직접 따라 해볼 수 있도록 정리했다."
date: 2026-12-02
tags: ["KoreAves", "Ecolyst", "조류 관찰 기록", "생물다양성 데이터", "GIS", "데이터 리터러시"]
permalink: /koreaves-ecolyst-public-qa-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /koreaves-ecolyst-public-qa-en/
image: /assets/images/portfolio/koreaves-gis.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "KoreAves, Ecolyst Q&A에서 조류 관찰 지도 읽기 설명"
  description: "Ecolyst가 2026년 11월 29일 KoreAves Q&A를 게시했다. 617개 분류군과 17개 지역의 조류 관찰 근거를 지도에서 읽을 때 살펴야 할 출처와 한계를 소개한다."
---

> English edition: [KoreAves and evidence-first bird maps in an Ecolyst Q&A](/koreaves-ecolyst-public-qa-en/)

**2026년 11월 29일, 환경·과학 소통 웹사이트 [Ecolyst에 KoreAves 소개 Q&A](https://ecolyst.org/koreaves)가 게시됐다.** 질문은 누가 이 프로젝트를 운영하는지, 어떤 문제를 해결하려는지, 지도의 기록을 어떻게 이해해야 하는지에 집중돼 있다. 별도의 연구 결과를 발표한 글은 아니다. 한국의 새를 찾는 웹 도구를 개발하면서 중요하게 여긴 **관찰 기록과 실제 개체 수의 구분**을 해외 독자에게 설명할 수 있는 기회였다.

[KoreAves](https://koreaves.com/)는 한국 국가 생물종 목록을 기준으로 **597종과 20아종, 총 617개 분류 항목**을 다룬다. 지도에서는 **17개 광역 행정구역**을 단위로 적격 관찰 근거를 탐색할 수 있다. 종 이름을 찾는 데서 끝나지 않고 그 이름을 어디서 확인했는지, 어떤 자료가 지역 표시의 근거가 됐는지 따라갈 수 있도록 만든 것이 개발의 핵심이다.

<figure>
  <img src="/assets/images/portfolio/koreaves-gis.jpg" alt="KoreAves의 기존 GIS 탐색 화면. 조류 관찰 기록이 있는 지역을 확인하고 출처를 살펴볼 수 있는 실제 개발 화면." width="1440" height="900" loading="lazy" style="width:100%;height:auto;">
  <figcaption>기존 KoreAves GIS 화면. Ecolyst에서 가져온 사진이 아닌 프로젝트 자체 화면이다.</figcaption>
</figure>

## 지도에 색이 있다고 새가 몇 마리 사는 것은 아니다

Q&A에서는 조류학과 생물다양성 정보학이 왜 함께 필요한지 이야기한다. 분류군을 정리하고 자료의 출처를 연결하는 일은 지도에 색을 칠하는 것만큼 중요하다. 어떤 지역에 적격 기록이 있다는 뜻과 그 지역에 실제로 새가 많이 산다는 뜻은 다르기 때문이다.

개발 과정에서도 화면이 알려주는 사실의 범위를 먼저 결정해야 했다. 기록이 비어 있는 지역은 실제 부재 지역일 수도 있지만, 조사나 자료 수집의 공백일 수도 있다. 그래서 [KoreAves 방법론](https://koreaves.com/methodology/)에는 지도 표시와 자료의 한계를 구분해 두었다.

## 독자가 직접 확인하는 방법

[조류 탐색 화면](https://koreaves.com/gis/)에서 한 종을 선택한 뒤 지역별 기록 표시를 살펴보면 된다. 그다음 해당 표시의 출처와 사용한 분류 기준을 확인한다. 마지막으로 지도에 표시되지 않은 지역을 보면서 *기록이 없다는 것*과 *그 새가 없다는 것*을 구분해 보면 좋다. 이 세 단계는 교실에서나 개인적으로 생물다양성 지도를 읽을 때 모두 적용할 수 있다.

이번 Ecolyst 게재는 원본 [Q&A 페이지](https://ecolyst.org/koreaves)에서 확인할 수 있는 공개 프로젝트 소개다. 실제 수업 적용이나 학습 효과가 검증됐다는 뜻은 아니다. 이전에 [One Earth에 게재된 개발 기고](/koreaves-oneearth-author-achievement-ko/)와 함께 읽으면, 출처를 보존하는 데이터 설계와 그 결과를 일반 독자에게 설명하는 두 작업이 어떻게 연결되는지 살펴볼 수 있다.
