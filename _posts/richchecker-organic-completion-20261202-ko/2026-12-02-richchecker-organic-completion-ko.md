---
title: "RichChecker 검색 유입 뒤 얼굴 분석 완료 기록까지 확인했다"
date: 2026-12-02
modified: 2026-12-13
last_modified_at: 2026-12-13
permalink: /richchecker-organic-completion-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /richchecker-organic-completion-en/
tags: ["RichChecker", "Google Analytics", "제품 사용 측정", "브라우저 개발"]
description: "RichChecker 원본 GA4에서 11월 25~29일 12건, 11월 30일~12월 3일 8건에 이어 12월 5~9일 분석 완료 이벤트 27건을 추가 확인했다."
image: /rich-face-test/rich-face-test-preview.png
image_width: 472
image_height: 900
seo:
  title: "RichChecker 분석 완료 27건 추가 확인: 12월 5~9일"
  description: "RichChecker의 12월 5~9일 GA4에서 완료 이벤트 27건 확인. 자연 검색 분류 21건, 기존 기간과 구분한 집계."
---

# 검색으로 찾은 RichChecker에서 실제 분석은 완료됐을까?

English: [RichChecker: measuring finished analyses](/richchecker-organic-completion-en/)

**2026년 11월 25~29일** [RichChecker 한국판](https://saramjh.github.io/richChecker/)의 원본 Google Analytics 4 속성에서 **`analysis_complete` 이벤트 12건**을 확인했다. GA4는 해당 이벤트에 **활성 사용자 7명**을 보고했고, 그 세션을 **Organic Search(자연 검색)** 채널로 분류했다.

이전에는 구글 검색 클릭이 얼마나 발생했는지 살펴봤다. 이번에는 브라우저 앱에서 얼굴 비교 결과 화면까지 만들어진 기록이 있는지 확인했다.

## 앱의 어떤 동작이 기록됐나

원본 `richTester` GA4 속성을 5일간 조회했다. 정확한 호스트 `saramjh.github.io`, 경로 `/richChecker/`에서 이벤트 이름별 발생 횟수와 해당 이벤트의 활성 사용자 수를 구분했다.

| 이벤트 | 발생 횟수 | 해당 이벤트의 GA4 활성 사용자 |
| :--- | ---: | ---: |
| `app_entry` (앱 진입) | 19 | 10 |
| `photo_picker_opened` (사진 선택 창) | 18 | 9 |
| `upload_started` (사진 처리 시작) | 16 | 8 |
| `analysis_started` (분석 시작) | 16 | 8 |
| `analysis_complete` (결과 렌더링 완료) | **12** | **7** |
| `analysis_error` (분석 오류) | 4 | 2 |

채널별 조회에서 앱 진입·사진 처리·분석 시작·완료·오류 이벤트는 모두 **Organic Search**로 분류됐다. 이 수치가 서로 다른 사람의 수를 나타내지는 않는다. 같은 브라우저에서 여러 번 시도할 수 있고, 이벤트 행의 활성 사용자 수를 합쳐 총 이용자를 계산해서도 안 된다.

[원본 서비스 코드](https://github.com/saramjh/richChecker/blob/0dbd6b1406028da51ca062356385fad9e2db61c3/js/script.js#L935-L964)는 분석 처리 시작 시 `analysis_started`를 기록한다. [`analysis_complete`는 결과 UI를 렌더링한 뒤](https://github.com/saramjh/richChecker/blob/0dbd6b1406028da51ca062356385fad9e2db61c3/js/script.js#L1084-L1101) 호출된다. 같은 분석 시도에서 완료와 오류를 중복 기록하지 않도록 막는 코드도 있다. 페이지에 접속했다는 기록보다 결과 동작을 구체적으로 확인할 수 있다.

## 구글 검색 클릭 10회와 앱 이벤트는 왜 다른가

같은 기간의 원본 **Google Search Console** URL 접두어 속성에서는 `/richChecker/` 페이지의 **구글 검색 클릭 10회, 노출 25회**가 확인됐다.

Search Console은 구글 검색 결과의 클릭을 집계한다. GA4의 Organic Search는 다른 검색엔진에서 발생한 방문도 포함할 수 있다. 한 방문에서 앱 이벤트가 여러 번 기록될 수도 있다. 이 두 보고서만으로 구글 클릭 10회 가운데 몇 번이 완료 이벤트로 이어졌는지 연결할 수 없다. **12 ÷ 16을 확정된 분석 성공률로 계산하지도 않는다.**

앞서 [37일간 검색 유입 기록](/independent-tools-google-search-results-ko/)에서는 여러 독립 도구가 검색 결과에 노출되고 클릭된 사실을 정리했다. 이번 기록은 그중 RichChecker 한 서비스의 결과 완료 단계에 집중했다.

## 개발 성과로 어디까지 설명할 수 있나

RichChecker에서는 사진의 얼굴 비율 여섯 가지를 브라우저에서 계산하고, 한국 부자 47인 표본과 비교한다. [기존 제품 안내](/rich-face-test/)에는 결과의 의미와 사진 오류에 대응한 개선 내역이 있다. 결과는 오락용 비교이며 재산이나 성격을 예측하지 않는다.

이번 기간의 검증 가능한 결과는 **분석 완료 이벤트 12건이 기록됐다는 것**이다. 원본 GA4 속성은 비공개이고, 개발자 테스트나 자동화 트래픽 포함 여부는 확인하지 못했다. **GA4 활성 사용자 7명을 실제 사람 7명으로 확정할 수 없다.** 재방문, 만족도, 유료 사용 실적도 측정하지 않았다.

개인 식별 정보나 얼굴 사진 없이 [집계값과 조회 범위를 JSON으로 공개](/assets/data/dev-richchecker-organic-completion-20261125-29.json)했다. 이벤트를 기록하는 [원본 JavaScript](https://github.com/saramjh/richChecker/blob/0dbd6b1406028da51ca062356385fad9e2db61c3/js/script.js)도 함께 연결했다.

## 12월 5일 추가 측정: 첫 집계 이후의 분석 완료 기록

기존 본문의 집계는 11월 29일에 끝났다. 이어서 **2026년 11월 30일~12월 3일**의 원본 `richTester` GA4 속성을 조회하고, `saramjh.github.io`의 `/richChecker/` 경로에서 발생한 `analysis_complete`만 확인했다. **추가 완료 이벤트는 8건**, 해당 이벤트의 **GA4 활성 사용자는 5명**이었다. GA4는 이 중 **7건을 자연 검색(Organic Search)**, **1건을 직접 유입(Direct)**으로 분류했다.

완료 이벤트는 11월 30일 1건, 12월 1일 5건, 12월 3일 2건이었다. 이 기간은 앞서 기록한 12건과 겹치지 않으므로, 두 기간의 **완료 이벤트 합계는 20건**이다. 다만 이벤트 20건이 서로 다른 사람 20명을 뜻하지는 않는다. 두 기간의 활성 사용자 수도 합산할 수 없고, GA4의 자연 검색 분류와 Search Console 클릭을 개별 방문 단위로 연결할 수도 없다. 개발자 테스트나 자동화 트래픽이 섞였는지도 구분하지 못했다.

[추가 집계 JSON](/assets/data/dev-richchecker-analysis-completion-20261130-1203.json)에는 조회 기간과 속성·호스트·경로·채널별 수치만 담았다. 방문자 식별 정보나 업로드한 사진은 포함하지 않았다.

## 12월 10일 추가 측정: 분석 완료 이벤트 27건

기존 기록과 겹치지 않는 **2026년 12월 5~9일**을 원본 `richTester` GA4 속성에서 조회했다. 같은 호스트의 다른 앱 기록이 섞이지 않도록 `saramjh.github.io`와 `/richChecker/` 경로를 대조했다.

이 기간에는 **분석 시작(`analysis_started`) 28건**, **결과 렌더링 후 완료(`analysis_complete`) 27건**, **오류(`analysis_error`) 1건**이 기록됐다. 완료 이벤트에 대한 GA4의 `totalUsers`는 **15**였다. 완료 이벤트 가운데 **21건은 자연 검색(Organic Search)**, 4건은 직접 유입, 1건은 추천 유입, 1건은 미분류로 집계됐다.

| 날짜 (한국 시간) | 분석 시작 | 완료 | 오류 |
| :--- | ---: | ---: | ---: |
| 12월 5일 | 5 | 5 | 0 |
| 12월 6일 | 9 | 8 | 1 |
| 12월 7일 | 4 | 4 | 0 |
| 12월 8일 | 2 | 2 | 0 |
| 12월 9일 | 8 | 8 | 0 |
| **합계** | **28** | **27** | **1** |

이전 두 기간에는 **11월 25~29일 12건**, **11월 30일~12월 3일 8건**의 완료 이벤트가 있었다. 이번 5일과는 겹치지 않는다. 12월 4일에는 이번 조회에서 이벤트 행이 반환되지 않았으므로 발생 횟수를 0으로 확정하지 않았다.

앱은 결과 화면을 만든 다음 `analysis_complete` 이벤트를 보낸다. 따라서 이번 27건은 결과 생성 코드가 해당 단계까지 실행된 기록이다. 서로 다른 사람 27명을 의미하지는 않는다. GA4의 `totalUsers` 15도 실제 사람 15명의 신원을 독립적으로 확인한 수치가 아니다. 자연 검색 분류는 Google Search Console 클릭과 일대일로 대응하지 않으며, 반복 시도나 개발자 테스트·자동화 트래픽도 분리하지 못했다. **27 ÷ 28을 사용자 완료율로 단정할 수 없는 이유다.**

[12월 5~9일의 집계 JSON](/assets/data/dev-richchecker-analysis-completion-20261205-09.json)에 날짜별 수치와 조회 범위를 공개한다. 방문자 식별 정보나 업로드된 얼굴 사진은 담지 않았다.

## 12월 13일 확인: 10~12일에 추가로 기록된 완료 8건

같은 `richTester` GA4 속성에서 후속 기간의 `analysis_complete` 이벤트를 확인했다. **2026년 12월 10~12일**에는 `saramjh.github.io`의 `/richChecker/` 경로에서 **분석 시작 8건과 결과 완료 8건**이 기록됐다. 앞서 공개한 12월 5~9일 집계와 기간이 겹치지 않는다.

| 날짜 (한국 시간) | 분석 시작 | 결과 완료 |
| :--- | ---: | ---: |
| 12월 10일 | 3 | 3 |
| 12월 11일 | 2 | 2 |
| 12월 12일 | 3 | 3 |
| **합계** | **8** | **8** |

GA4는 이번 완료 이벤트 중 4건을 **Organic Search**, 4건을 **Unassigned**로 분류했다. 이번 조회에서 `analysis_error` 이벤트 행은 반환되지 않았다. 이것이 실제 오류가 전혀 없었다거나 완료율이 100%라는 증거는 아니다. 완료 이벤트 8건은 서로 다른 사용자 8명을 뜻하지 않으며, 반복 시도와 개발자 테스트·자동화 트래픽도 분리하지 못했다.

[12월 10~12일 집계 범위와 날짜별 수치](/assets/data/dev-richchecker-analysis-completion-20261210-12.json)를 공개했다. 방문자 식별 정보나 업로드한 얼굴 사진은 포함하지 않았다.
