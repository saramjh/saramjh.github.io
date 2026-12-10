---
title: "시급이요 급여 계산기 6종: 야간수당부터 실수령액까지, 기록은 어떻게 남을까?"
description: "2026년 12월 10일 배포된 시급이요 v0.2.4의 공개 계산기 여섯 개와 종료 직업 기록 조회를 원본 코드로 확인했다. 실제 저장과 미리보기의 차이도 정리한다."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /sigub-six-pay-tools-v024-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /sigub-six-pay-tools-v024-en/
tags: ["시급이요", "시급 계산기", "급여 계산", "근무 기록", "앱 개발", "소프트웨어 검증"]
archive_search_terms:
  - "4대보험"
  - "근무기록"
  - "연장수당"
  - "휴일수당"
  - "원천징수"
  - "3.3% 세금"
image: /assets/images/portfolio/sigub-desktop.jpg
image_width: 1440
image_height: 900
published: true
seo:
  title: "시급이요 급여 계산기 6종과 종료 직업 기록 | v0.2.4"
  description: "야간·연장·휴일수당, 실수령액, 3.3% 원천징수, 4대보험 계산기 6종을 비교하고 종료된 직업의 과거 기록 조회 방법과 미리보기 한계를 확인한다."
---

> English version: [Six pay calculators and historical job records in Sigub](/sigub-six-pay-tools-v024-en/)

야간근무 수당을 확인할 때 필요한 입력값과 실수령액을 추정할 때 필요한 입력값은 다르다. [시급이요](https://sigub.kr/)는 2026년 12월 10일 [v0.2.4 소스 변경](https://github.com/saramjh/szwagecalc/commit/cc35703a6e1e7855574160393f224427d5a62507)에서 **서로 다른 여섯 가지 공개 계산 도구**를 배포했다. 이전에 일했던 직업의 근무기록을 계속 찾아볼 수 있도록 직업 조회 호환성도 수정했다.

**먼저 확인할 계산기:** 시급·출퇴근·무급 휴게시간을 입력해 알바비를 예상하려면 [시급 계산기](https://sigub.kr/hourly-pay/?utm_source=saramjh_blog&utm_medium=referral&utm_campaign=sigub_c455_task_links&utm_content=hourly)를 연다. 일한 시간만 합산하려면 [근무시간 계산기](https://sigub.kr/work-time/?utm_source=saramjh_blog&utm_medium=referral&utm_campaign=sigub_c455_task_links&utm_content=worktime), 주휴수당을 추정하려면 [주휴수당 계산기](https://sigub.kr/weekly-holiday-pay/?utm_source=saramjh_blog&utm_medium=referral&utm_campaign=sigub_c455_task_links&utm_content=weeklyholiday)를 이용한다. 이 세 가지는 아래에서 소개하는 v0.2.4 신규 계산기 6종과 별도로 공개된 기본 도구다. 계산 결과는 실제 근무·지급 내역을 대신하지 않는다.

저는 이번 글에서 공개 URL, [원본 릴리스 설명](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/docs/releases/v0.2.4.md), 실제 배포 실행을 대조했다. 계산기가 답할 수 있는 질문과, 사용자가 계약·지급 내역으로 따로 확인해야 할 항목을 구분했다.

<figure>
  <img src="/assets/images/portfolio/sigub-desktop.jpg" alt="시급이요의 기존 공개 포트폴리오 화면. 현재 6종 계산기 화면을 촬영한 이미지가 아니다." width="1440" height="900" loading="lazy" style="display:block;width:100%;height:auto;">
  <figcaption>기존 시급이요 인터페이스의 자체 보유 이미지. 새 계산기 여섯 개의 최신 화면 캡처는 아니며, 실제 화면은 아래 링크에서 확인할 수 있다.</figcaption>
</figure>

## 어떤 금액을 확인하려는가?

| 궁금한 내용 | 실제 공개 계산기 | 먼저 확인할 것 |
| --- | --- | --- |
| 야간근무에 따른 예상 수당 | [야간수당 계산기](https://sigub.kr/night-pay/) | 근무한 시간, 시급, 적용할 가산 조건 |
| 정해진 시간을 넘긴 근무 | [연장근로수당 계산기](https://sigub.kr/overtime-pay/) | 오늘·이번 주 근무 이력과 가산 적용 조건 |
| 휴일에 일한 시간 | [휴일근로수당 계산기](https://sigub.kr/holiday-pay/) | 휴일근무 시간과 적용 조건 |
| 세금·공제 후 예상 금액 | [알바 실수령액 계산기](https://sigub.kr/net-pay/) | 소득 유형, 과세급여, 공제 항목 |
| 특정 지급 건의 원천징수 추정 | [3.3% 세금 계산기](https://sigub.kr/withholding-tax/) | 해당 소득 유형과 지급 건의 과세 대상 금액 |
| 보험료 공제 추정 | [4대보험 계산기](https://sigub.kr/social-insurance/) | 보험별 적용 여부와 산정 기준 금액 |

6종 모두 12월 11일 **공개 페이지 HTTP 200**을 확인했다. 각 페이지에는 해당 계산기를 렌더링할 영역이 있었다. 이 확인만으로 개인의 실제 급여가 맞게 산정됐다는 뜻은 아니다.

3.3% 계산기를 모든 아르바이트 근로자에게 일괄 적용하는 것도 적절하지 않다. 소득 유형과 실제 계약·지급 방식에 따라 필요한 계산을 구별해야 한다.

## 계산 결과를 운영 장부에 곧바로 저장하나?

**아니다. 새 계산기에서 나온 결과와 실제 계정 장부의 저장은 별도 단계다.** 공개 계산기에서 제공하는 ‘미리보기 장부에서 확인’ 경로는 [데모 장부](https://sigub.kr/demo/)를 연다. [원본 공개 계산기 연결 코드](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/design/seo/advanced-tools-client.js)는 계산 입력값을 브라우저의 임시 세션 데이터에 담아 데모 화면으로 이동시킨다. 실제 로그인 계정의 새 급여 저장 기능으로 연결되는 동작은 아니다.

[원본 릴리스 노트](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/docs/releases/v0.2.4.md)는 자동 가산수당 저장, 반복 지급액, 수령 장부, 예상 급여명세서 저장을 **가상 데이터 미리보기 범위**로 구분한다. 운영 계정은 기존 데이터 형식을 사용하며, 과거 근무기록을 새 급여 스키마로 일괄 변경하지 않았다.

## 끝난 아르바이트의 기록이 사라졌다면?

직업을 더 이상 신규 근무 선택 목록에 표시하지 않더라도, **그 직업에 이미 연결된 과거 근무기록을 수정할 때는 이전 직업 식별자가 필요하다.**

[2026년 12월 10일 직업 이력 회귀 테스트](https://github.com/saramjh/szwagecalc/blob/cc35703a6e1e7855574160393f224427d5a62507/src/features/account/accountJobHistory.test.js)는 종료 표시가 붙은 가상의 직업 `job-shop`을 일반 활성 목록에서는 제외하면서도, 해당 직업으로 저장된 근무기록을 편집할 때는 다시 선택할 수 있음을 확인한다. 다른 사용자의 직업 목록을 요청했을 때 빈 결과가 반환되는 경우도 검사한다. 이 기록은 테스트용 가상 데이터이며 실제 이용자의 급여 내역이 아니다.

이전의 [자정 통과 근무·과거 시급 검증 글](/sigub-payroll-boundaries-ko/)에서는 근무시간과 시급 변경일을 계산하는 부분을 다뤘다. 이번 v0.2.4에서 중요한 변화는 계산 도구의 공개와 **종료된 직업의 기록 접근성을 유지하는 호환성 수정**이다.

## 실제 검증 범위

[GitHub Pages 배포 실행](https://github.com/saramjh/szwagecalc/actions/runs/48510995312)은 v0.2.4 소스 커밋 `cc35703a6e1e`을 대상으로 성공했다. 12월 11일 여섯 계산기 URL의 응답과 HTML의 계산기 영역을 확인했다. 별도의 GitHub Release 항목은 조회 당시 v0.2.3까지 확인돼, 여기서 'v0.2.4'는 **소스·배포 버전**을 뜻한다.

원본 검증 문서에는 535개 Jest 테스트, 173개 공개 URL, 브라우저/뷰포트 조합별 계산기 확인을 기록해 두었다. 그 수치는 프로젝트에 남은 검증 기록이며, 이 글을 위해 동일한 브라우저 실험을 다시 실행한 것은 아니다. 실제 수령액의 일치, 법적 지급 의무, 모든 기기에서의 동작, 사용자 채택률은 별도로 검증하지 않았다. 검증한 URL과 SHA-256은 [원본 출처 기록 JSON](/assets/data/dev-sigub-v024-six-tools-original-20261211.json)에 정리했다. 이전부터 공개된 제품 소개와 기술 배경은 [시급이요 포트폴리오](/portfolio/sigub/)에서 볼 수 있다.
