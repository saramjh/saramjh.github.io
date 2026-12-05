---
title: "시급이요: 자정을 넘는 근무와 과거 시급을 계산할 때 검사할 것"
description: "시급이요의 2026년 12월 3일 코드 변경에서 야간 근무 시간, 휴게시간, 시급 적용일, 저장된 급여를 어떻게 테스트했는지 원본 사례로 설명한다."
date: 2026-12-05
tags: ["Sigub", "시급이요", "급여 계산", "Software Testing", "Frontend Engineering"]
permalink: /sigub-payroll-boundaries-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /sigub-payroll-boundaries-en/
image: /assets/images/portfolio/sigub-desktop.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "시급이요 급여 계산 테스트: 야간 근무와 시급 이력"
  description: "자정 통과 근무, 휴게시간 설정, 시급 변경일, 저장된 일급을 시급이요의 실제 코드 테스트로 점검한다."
---

> English version: [Testing overnight shifts and past hourly rates in Sigub](/sigub-payroll-boundaries-en/)

시급 계산에서 중요한 것은 근무 기록을 나중에 다시 열어도 같은 근거로 금액을 설명할 수 있는지다. [시급이요](https://sigub.kr/)의 2026년 12월 3일 코드 변경에는 자정을 넘는 근무, 휴게시간 정책, 과거 시급의 적용 구간, 이미 저장된 급여를 점검하는 테스트가 포함됐다. 아래 숫자는 실제 사용자 데이터가 아닌 [원본 테스트 파일](https://github.com/saramjh/szwagecalc/tree/b11ce3e588e77b41501269e05d09113bf724f729/src/utils)에 명시된 입력값이다.

<figure>
<img src="/assets/images/portfolio/sigub-desktop.jpg" alt="기존 시급이요 로그인 화면: 스마트 급여 계산, 근무 기록 관리, 수입 인사이트와 Google로 시작하기 버튼" width="1440" height="900" loading="lazy" style="width:100%;height:auto;">
<figcaption>기존 시급이요 포트폴리오 화면. 아래 계산 사례는 화면 캡처가 아닌 12월 코드 테스트에서 가져왔다.</figcaption>
</figure>

## 자정을 넘는 근무 시간

23:00에 시작해 다음 날 02:00에 끝나는 근무는 3시간이다. 시각의 크기만 비교해 종료 시각이 시작 시각보다 작다고 오류 처리하면 이 기록을 계산할 수 없다. 시급이요의 [`getShiftDurationMinutes` 테스트](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/time.test.js)는 `23:00 → 02:00`을 **180분**, `20:00 → 09:00`을 **780분**으로 기대한다.

분 단위 계산도 확인했다. [`payroll.test.js`](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/payroll.test.js)는 휴게시간 계산을 끈 상태에서 시급 10,320원, `09:00 → 09:01`의 결과를 172원으로 검사한다. 이 시급은 해당 테스트의 입력값이며, 독자의 계약 조건을 뜻하지 않는다.

## 휴게시간 설정은 급여 계산 입력값이다

시급이요의 기본 정책 테스트에서는 4시간 근무에 휴게 30분, 8시간 근무에 60분을 적용한다. `20:00 → 09:00`의 13시간 구간에는 설정된 60분 휴게를 적용하여 계산상 근무 시간을 12시간으로 다룬다. 유급·무급 휴게 여부와 사용자가 정한 별도 정책도 각각 검사한다. [원본 테스트](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/breakTime.test.js)를 보면 오래된 8~12시간 기본 설정을 읽는 경우도 다룬다.

화면의 계산 결과는 입력된 근무시간과 휴게 정책에 좌우된다. 실제 사용한 휴게시간이나 법정 수당 지급 여부까지 앱 기록만으로 확정되는 것은 아니다.

## 과거 시급을 현재 시급으로 바꾸지 않기

시급 변경일을 기준으로 한 [시급 조회 테스트](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/rateLookup.test.js)에는 다음과 같은 가상 데이터가 있다.

| 근무 기록 날짜 | 테스트에서 적용할 시급 |
| --- | ---: |
| 2026-06-30 | 10,320원 |
| 2026-07-01 | 11,000원 |

이 예시에서는 이전 시급의 종료일을 포함하고 다음 날부터 새 시급을 사용한다. 같은 날짜에 적용 가능한 시급 기록이 중복되면 임의의 값을 골라 계산하지 않는 조건도 테스트한다.

이미 저장된 일급을 보호하는 경우도 있다. [`payroll.test.js`](https://github.com/saramjh/szwagecalc/blob/b11ce3e588e77b41501269e05d09113bf724f729/src/utils/payroll.test.js)의 메모 수정 사례는 기존 저장 금액 **12,345원**을 유지한다. 메모만 고쳤다고 과거 근무일의 급여를 현재 시급으로 다시 계산하면 기록의 의미가 달라지기 때문이다.

## 공개된 변경과 확인 범위

이 작업은 [시급이요 원본 저장소](https://github.com/saramjh/szwagecalc)의 [2026년 12월 3일 계산 로직 변경](https://github.com/saramjh/szwagecalc/commit/77acce7e15355301e6213b17bd38ebe9658a5a11)과 관련 테스트에 근거한다. [GitHub Pages 배포 실행](https://github.com/saramjh/szwagecalc/actions/runs/47122773267)은 같은 날 성공했고, 현재 [sigub.kr](https://sigub.kr/)의 공개 진입 페이지도 확인할 수 있다. 자동화 테스트는 명시된 입력 조건을 다루며, 개인별 실제 급여의 정확성이나 법적 지급 요건을 보증하지 않는다.

제품의 전체 사용법과 이전 화면은 [2025년 시급이요 소개](/pay-calculator-for-part-time-job/)에, 프로젝트 개요는 [시급이요 포트폴리오](/portfolio/sigub/)에 정리돼 있다.
