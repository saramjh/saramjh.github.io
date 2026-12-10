---
title: "EDS Book에서 조류 관측 지도 교육 노트북의 준비 단계로 진입한 과정"
date: 2026-11-14
modified: 2026-12-11
last_modified_at: 2026-12-11
tags: ["EDS Book", "환경 데이터 과학", "조류 관측", "GBIF", "재현 가능한 노트북", "Python", "데이터 출처"]
permalink: /eds-book-bird-occurrence-notebook-preparation-ko/
related_urls:
  - /koreaves-bird-evidence-atlas/
  - /koreaves-unsustainable-bird-map-ko/
  - /koreaves-external-resources-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /eds-book-bird-occurrence-notebook-preparation-en/
description: "EDS Book 조류 지도 준비 초안은 기존 GBIF 다운로드 DOI로 2024년 기록 3,207건을 집계한다. 이전 100건 시험과 좌표·분류 검증 및 Binder의 남은 과제를 구분한다."
excerpt: "조류 관측 기록이 없는 지도 칸은 종의 부재를 증명할까? EDS Book 편집자의 후속 의견을 받아 실제 교육용 노트북을 만들면서 검증한 결과와 남은 과제를 설명한다."
seo:
  title: "EDS Book 조류 지도 교육 노트북: 제안에서 실행 초안까지"
  description: "2026년 12월: 고정 GBIF DOI 기반 3,207건 조류 지도 교육 초안. 이전 100건 시험과 분류·좌표 불확실성, 남은 Binder·편집 검토를 구분한다."
  keywords:
    - EDS Book 노트북 제안
    - 조류 관측 지도
    - 생물다양성 데이터 해석
    - GBIF 출처
    - 출현 기록
    - 공간 격자 집계
    - Python 교육 노트북
    - Binder 검증
image: /assets/img/ogp.png
image_width: 717
image_height: 341
---

# EDS Book에서 조류 관측 지도 교육 노트북을 준비한 과정

**EDS Book 편집자가 제가 제안한 교육용 노트북의 주제 적합성을 확인하고, 실행 가능한 초안이 준비되면 알려 달라고 요청했습니다.** 이전 오프라인 버전은 Binder에서 실행했습니다. 2026년 12월 10일 기준 현재 준비 초안은 기존 GBIF 관측 다운로드 DOI에서 별도로 추린 자료를 사용합니다. 다만 현 버전의 Binder 실행과 EDS Book 정식 편집 심사는 아직 확인되지 않았습니다.

<p style="border-left: 3px solid #5e9dde; padding: 10px 14px; margin: 14px 0 24px;">
  <strong>English:</strong> <a href="/eds-book-bird-occurrence-notebook-preparation-en/">EDS Book: A Bird-Map Notebook Idea Reached Preparation</a>
</p>

이번 수업의 출발점은 간단합니다. 지도에 조류 관측 기록이 표시되지 않는 장소를 보고 그곳에 새가 없다고 판단할 수 있을까요? 자발적으로 축적된 출현 기록만으로는 그렇게 결론 내릴 수 없습니다. 조사자가 접근하지 않았거나, 조사 시기와 기록 방식이 다르거나, 데이터가 충분히 수집되지 않았을 수 있기 때문입니다.

학생이 이런 한계를 문장으로 외우기보다, 같은 기록을 직접 집계해 보며 확인할 수 있는 노트북을 만들고자 했습니다.

## 외부 편집자로부터 확인받은 범위

[EDS Book의 공개 노트북 제안 이슈](https://github.com/eds-book/notebooks-ideas/issues/14)에 수업 아이디어를 올렸습니다. 편집자는 한국 이외 지역에도 적용 가능한지, 시각화 방법은 적절한지, 격자 크기가 무엇을 의미하는지, 학생의 해석 과제는 어떻게 구성할지 질문했습니다.

이후 편집자는 제안이 EDS Book의 주제 범위에 맞는다고 확인하고 Preparation 절차를 안내했습니다. 다음 후속 댓글에서는 실제로 실행할 수 있는 버전이 준비되면 편집장(EiC)의 실현 가능성 검토를 위해 알려 달라고 요청했습니다.

이는 **외부 편집자와의 실제 검토 전 대화**입니다. 동료 심사 통과, 정식 게재, 교육 현장 채택을 뜻하지는 않습니다. [EDS Book 저자 가이드](https://edsbook.org/guidelines-authors#preparation)에 따르면 작성자가 노트북의 재현성을 준비하고 편집장이 확인하는 과정은 정식 리뷰·게재 이전에 진행됩니다.

## 실제로 만든 수업 초안

[공개 준비 저장소](https://github.com/saramjh/bird-records-not-absence-notebook)의 [작성자 초안 PR #1](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1)에서 EDS Book Python 템플릿을 사용했습니다. 핵심은 원본 관측 좌표의 불확실성과 분석자가 선택한 지도 격자 크기를 분리하는 것입니다.

동일한 필터링 결과를 투영 좌표계의 10 km 격자와 50 km 격자로 각각 집계합니다. 어느 격자에 색이 칠해지지 않았다는 것은 **해당 조건을 만족하는 기록이 그 칸에 표시되지 않았다**는 뜻에 한정됩니다.


## 12월 10일 갱신: 현재 초안은 고정된 GBIF 다운로드를 사용

[작성자 측 현재 준비 브랜치](https://github.com/saramjh/bird-records-not-absence-notebook/tree/9f05edeb2c2e841bbfe57edcccaa8a286b481864)에서는 **이미 발급된 GBIF 관측 다운로드 DOI**에서 만든 집계 자료를 사용합니다. [GBIF 다운로드 원본 기록](https://api.gbif.org/v1/occurrence/download/0015299-260903145123482)에 DOI [10.15468/dl.u7tcq5](https://doi.org/10.15468/dl.u7tcq5), 원본 기록 **3,359건**, 국립중앙과학관 원천 데이터셋 DOI [10.15468/ya2fjz](https://doi.org/10.15468/ya2fjz)가 확인됩니다. 이번에 새 다운로드를 요청하거나 DOI를 발급한 것은 아닙니다.

| 현재 DOI 기반 입력 자료 | 작성자 측 검증 집계 |
|---|---:|
| 원본 다운로드 전체 기록 | 3,359건 |
| 2024년 사람 관측으로 선별한 기록 | 3,207건 |
| GBIF가 *Aves*(조강)로 해석한 기록 | 3,199건 |
| 해석된 분류군·학명·분류 계급이 불분명한 기록 | 8건 |
| 보고된 좌표 불확실성 값이 없는 기록 | 3,207건 |
| 10 km / 50 km 격자에서 기록이 표시된 칸 | 206개 / 49개 |

[공개된 집계 JSON](https://github.com/saramjh/bird-records-not-absence-notebook/blob/9f05edeb2c2e841bbfe57edcccaa8a286b481864/research/doi_nsmk_2024/verified_unknown_precision_grid_candidate.json)에는 원본 압축파일, 관측자 정보나 정밀 좌표를 옮기지 않았습니다. **좌표 불확실성 값을 모른다는 사실은 오차가 0이라는 뜻이 아닙니다.** 분류 해석이 불분명한 8건이 있어 조류만으로 검증된 표본이라고 단정할 수 없습니다. 격자 크기 역시 실제 좌표 정확도나 개체 수·부재를 증명하지 않습니다.

현재 원본 노트북의 코드 셀 4개는 작성자 측에서 Python 3.13 및 별도로 검증한 Python 3.11 환경으로 실행했고, 생성된 SVG 체크섬이 일치했습니다. 하지만 **현재 브랜치의 Binder 실행이나 EDS Book 편집 심사는 확인되지 않았습니다.** GBIF 메타데이터에 표시된 원본 ZIP 보존 예정일은 2027년 3월 13일입니다. 해당 날짜까지 다운로드가 보장된다는 뜻은 아니며, 원본을 다시 처리하려면 별도 보관과 이용 조건 검증이 필요합니다.

### 2026년 10월의 첫 페이지 시험

아래 표와 그림은 **이전 API 첫 페이지 시험**입니다. 2024년 관측 기록 100건만 검사한 결과이며, 위의 **DOI 기반 3,207건 집계와 다른 자료**입니다. 무작위 추출도 아닙니다.

| 작성자 측 시험 항목 | 그 페이지에서 관찰한 값 |
|---|---:|
| 검토한 기록 | 100건 |
| 보고된 좌표 불확실성이 예시 기준인 1,000 m 이하 | 50건 |
| 좌표 불확실성 필드가 없음 | 39건 |
| 기준보다 큼 | 11건 |
| 필터 후 10 km 격자에서 기록이 있는 칸 | 12개 |
| 동일한 기록을 50 km 격자로 집계했을 때 | 8개 |

이 숫자는 **입력 데이터의 선별·그리기 시험 결과**입니다. 새의 개체 수나 분포 범위, 연도별 증감, 생물학적 부재를 나타내지 않습니다. 1,000 m라는 기준도 수업에서 필터 선택의 영향을 설명하려고 사용한 예시일 뿐, 모든 연구에 적용되는 표준으로 제시하지 않았습니다.

<figure>
  <picture>
    <source media="(max-width: 560px)" type="image/svg+xml" srcset="/assets/images/dev/eds-notebook-grid-20261115/grid-comparison-ko-mobile.svg">
    <img src="/assets/images/dev/eds-notebook-grid-20261115/grid-comparison-ko.svg" alt="같은 GBIF 관측 기록 50건을 10 km 격자(표시된 칸 12개)와 50 km 격자(8개)로 그린 비교. 빈 칸은 새가 없음을 뜻하지 않음." width="1152" height="680" loading="lazy" decoding="async" style="display:block;max-width:100%;height:auto;">
  </picture>
  <figcaption>같은 기록의 다른 집계 단위입니다. 조사 범위나 종의 분포를 보여주는 지도는 아닙니다. <a href="https://github.com/saramjh/bird-records-not-absence-notebook/blob/6c411e0b7159897b164621143bb863537a606994/data/first-page-grids-20261026.json">원본 집계와 조회 조건</a>.</figcaption>
</figure>

10 km에서 12개였던 표시 칸이 50 km에서 8개로 줄었다고 해서 새가 이동한 것도 아닙니다. 같은 기록에 다른 공간 집계 단위를 적용한 결과입니다.

### 노트북 실행과 원본 데이터 재현성은 별도 검증

[초안 PR의 작성자 측 검증 기록](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1)에는 특정 커밋에서 기본 오프라인 노트북의 코드 셀 네 개를 Binder로 실행한 결과가 남아 있습니다. 지도 범례와 표시 가독성 문제도 실제 출력 화면을 보고 고쳤습니다. 과거 단위 테스트 기록 역시 PR에 정리돼 있습니다. 이는 작성자의 실행 검증이지 외부 과학 심사는 아닙니다.

### 잘못된 원본 행은 집계 전에 거부하기

데이터 출처를 고정하려는 과정에서 파서 자체도 검사했습니다. [준비 저장소 PR #2](https://github.com/saramjh/bird-records-not-absence-notebook/pull/2)에서는 GBIF DwC-A 압축파일의 TSV 열 이름이 중복되거나 행에 필드가 빠지거나 추가되면 오류로 거부하도록 했습니다. 기존 Python `csv.DictReader`는 중복된 열 이름의 값을 덮어쓰거나 행 길이가 맞지 않을 때 `None`을 넣을 수 있어, 원본 데이터가 훼손됐는데도 집계가 이어질 수 있었습니다.

세 가지 잘못된 형식을 작성자 측 합성 테스트로 재현했고, 수정 후 전체 오프라인 테스트 **81개가 통과**했습니다. 이 변경은 앞으로 인용할 관측 파일을 검사하는 코드의 무결성을 높인 것입니다. 현재 수업의 입력 자료는 바꾸지 않았습니다.

이 내용은 **10월의 첫 페이지 시험 당시** 남아 있던 DOI 문제였습니다. 지금의 원본 준비 노트북은 위에서 검증한 별도의 고정 다운로드를 사용합니다. 이후 필요한 검증은 분류군 해석, 원본 데이터 보존과 재처리, 현 버전 Binder 실행과 편집용 빌드입니다. [GBIF 인용 지침](https://www.gbif.org/citation-guidelines)도 데이터셋 DOI와 관측 다운로드 DOI를 구분합니다. 둘을 혼용해서는 안 됩니다.

## 자동 채점 기능 없이도 가능한 해석 수업

편집자가 질문한 학생 활동은 노트북의 Markdown 질문으로 구현하는 편이 적절하다고 판단했습니다.

| 질문 | 학생이 살펴볼 수 있는 답 |
|---|---|
| 지도에서 주장할 수 있는 것 | 정해진 기간과 필터를 통과한 관측 기록이 표시된 격자에 존재한다. |
| 확인할 증거 | 원본 출처, 관측 날짜, 제외 조건, 좌표 불확실성, 격자 크기 |
| 주장할 수 없는 것 | 빈 격자에 해당 종이 존재하지 않는다. 실제 조사 범위가 표시되지 않았기 때문이다. |

이 과정에 별도 점수 계산 시스템은 필요하지 않습니다. 진짜로 종의 부재를 검증하려면 조사 노력과 발견 확률을 다룰 수 있는 별도의 조사 설계가 요구됩니다.

## 개발자로서 해결하고 있는 문제

이번 작업에서는 데이터를 가져와 지도에 표시하는 코드와 함께, **그 시각화가 무엇을 말할 수 있는지**를 학생이 검증하도록 흐름을 설계했습니다. 필터링 기준, 투영·격자 계산, 실행 환경, 출처 기록을 각각 독립적으로 확인해야 수업 내용이 오해를 줄일 수 있습니다.

이 주제를 생각하게 된 계기는 제가 개발한 [KoreAves 조류 근거 지도](/koreaves-bird-evidence-atlas/)였습니다. 다만 KoreAves는 이번 노트북의 원본 관측 데이터 공급자가 아니며, 참조 지도가 1차 관측 자료를 대신하지도 않습니다.

현재 작성자 측 초안은 고정 DOI 집계 자료를 사용하며, 첫 페이지 시험은 과거 검증 기록으로 남겼습니다. 앞으로 분류 해석이 불확실한 8건과 원본의 보관·이용 조건을 확인하고, **현재 원본 노트북**을 Binder 및 편집용 빌드에서 검증해야 합니다. 로컬 코드 실행 성공을 EDS Book 심사 완료로 해석하지 않습니다.

**근거:** [EDS Book 제안 및 편집자 대화](https://github.com/eds-book/notebooks-ideas/issues/14) · [공개 초안 PR](https://github.com/saramjh/bird-records-not-absence-notebook/pull/1) · [저자 가이드](https://edsbook.org/guidelines-authors) · [GBIF 출처 인용 지침](https://www.gbif.org/citation-guidelines).

*최초 준비 기록은 2026년 11월 15일, 고정 DOI 및 준비 브랜치는 2026년 12월 11일 확인했습니다. 정식 게재·편집 승인·교육 현장 채택 사례는 아닙니다.*
