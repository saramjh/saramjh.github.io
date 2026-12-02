---
title: "KoreAves의 조류 정보 6,120개에서 측정값을 구분한 이유"
description: "KoreAves가 612개 조류 분류군 프로필에 6,120개 출처별 정보 필드를 공개했다. 실측값과 상한, 비교 추정치, 역사 기록을 같은 숫자로 취급하지 않는 설계를 설명한다."
date: 2026-12-02
tags: ["KoreAves", "조류 정보", "데이터 출처", "종 정보", "과학 데이터"]
permalink: /koreaves-trait-evidence-types-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /koreaves-trait-evidence-types-en/
image: /assets/images/portfolio/koreaves-desktop.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "KoreAves 조류 정보: 측정값과 추정치를 구분한 설계"
  description: "2026년 11월 29일 KoreAves는 612개 분류군의 정보 필드 6,120개를 공개했다. 측정 정의, 출처 범위, 추정치 표시를 분리해야 하는 이유를 살펴본다."
---

> English edition: [What counts as a bird measurement in KoreAves?](/koreaves-trait-evidence-types-en/)

**KoreAves는 612개 조류 분류군의 공개 프로필에 출처를 구분한 정보 필드 6,120개를 제공한다.** 종 정보 처리 과정을 구축하면서 실측값, 문헌 요약, 추정치가 화면에서 같은 종류의 숫자로 읽히지 않도록 구분했다. 공개 범위는 [2026년 11월 29일 업데이트](https://koreaves.com/updates/avian-trait-coverage/)와 [데이터셋 설명](https://koreaves.com/dataset/)에서 확인할 수 있다.

부리 길이를 비교하는 상황을 생각해 보자. 두 자료에 모두 밀리미터 단위 숫자가 있어도 측정한 부위와 표본 범위가 다르면 바로 비교하기 어렵다. 숫자가 있다는 사실만으로 그 값이 해당 분류군 전체를 대표하지도 않는다.

## 12.5mm라는 기록을 그대로 해석할 수 없는 이유

KoreAves에는 *Cyanoptila cumatilis*의 **부리 길이 12.5mm라는 역사 기록**이 있다. 한 점의 기준표본(type specimen)에 관한 값이며 측정 시작점과 끝점이 명시되지 않았다. 따라서 표준화된 부리 윗면 길이(culmen)나 그 분류군 전체의 대표값이라고 쓸 수 없다. [방법론 페이지](https://koreaves.com/methodology/)에는 이런 원문 정의와 한계를 보존했다.

범위 자료는 범위로, 한쪽 끝만 주어진 값은 상한 또는 하한으로 표시해야 한다. 다른 분류군 자료를 참고한 비교 추정치는 실제 측정과 구분하고, 해당 없음이나 자료 부재를 0으로 바꿔서는 안 된다.

## 공개 필드 6,120개의 구성

각 필드는 화면에 나타나는 근거 유형 하나로 분류된다. 이 숫자는 측정된 새의 수나 독립 연구 논문 수가 아니다.

| 근거 유형 | 공개 필드 수 |
|:--|--:|
| 데이터셋 값 및 범주 | 5,323 |
| 연구 보고 및 관찰 | 250 |
| 문헌 요약 및 보고 | 351 |
| 상·하한 및 원출처 정의값 | 74 |
| 비교 추정치 | 39 |
| 상위 분류군 참조 및 역사 검토 | 76 |
| 해당 없음 | 7 |
| **합계** | **6,120** |

이 정보는 지역별 관찰 기록과 별도 경로로 처리했다. 어떤 새의 신체 측정값이 문헌에 있다고 해서 특정 지역에 관찰 기록이 있는 것은 아니다. 반대로 지역에서 관찰된 사실만으로 몸무게나 번식 특성을 추정할 수도 없다. [KoreAves 방법론](https://koreaves.com/methodology/)은 분류군 이름, 자료의 정의, 단위와 공개 여부를 어떤 순서로 검토하는지 설명한다.

## 공개하지 않은 정보도 원장에 남겼다

로컬 관리 원장에는 **617개 분류 항목에 걸친 6,170개 필드**와 **308개의 서로 다른 출처 URL**이 기록돼 있다. 분류학적 검토가 남은 5개 항목의 50개 필드는 공개 프로필에서 제외했다. 출처 URL 개수는 연구 논문 수와 다르다. 별도의 조류 특성 데이터셋은 재배포 조건 검토가 끝나지 않아 비공개로 관리한다. 이 글은 이미 공개된 집계와 방법만 설명한다.

독자가 숫자를 읽을 때 확인해야 할 것은 값 하나보다 **무엇을, 어떤 기준으로, 어느 표본에서 측정하거나 보고했는지**다. 6,120개 공개 필드는 정보 범위가 확장됐다는 성과이지만, 모든 필드가 실측 결과이거나 실제 이용자가 늘었다는 뜻은 아니다.

[공개 필드 구성](https://koreaves.com/dataset/)에서 유형별 숫자를 살펴본 뒤, [종 정보 방법론](https://koreaves.com/methodology/)과 [KoreAves](https://koreaves.com/)의 종별 화면을 비교할 수 있다. 관련 개발 기록: [17개 지역 목록 검증](/koreaves-regional-catalogue-enumeration-ko/), [617개 분류군 영문 표시명 정리](/koreaves-english-display-labels-ko/).
