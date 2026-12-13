---
title: "판매가 끝난 복권 게임의 기록을 지키는 방법"
description: "텍사스 복권 2종이 판매 중 목록에서 빠지면서 공식 청구 통계 갱신이 중단됐다. 상태를 검증하고 게임별 기존 이력 45개를 보존해 복구한 과정을 정리한다."
date: 2026-11-30
modified: 2026-12-13
last_modified_at: 2026-12-13
tags: ["ScratchLottery", "데이터 무결성", "웹 서비스 안정성", "Texas Lottery", "GitHub Actions"]
permalink: /scratch-lottery-closed-games-tracker-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /scratch-lottery-closed-games-tracker-en/
published: true
image: /scratch-lottery-closed-games-tracker-en/tracker-20261130-og.png
image_width: 1200
image_height: 630
seo:
  title: "판매 종료된 게임 때문에 멈춘 공식 데이터 갱신 복구"
  description: "ScratchLottery의 공식 당첨금 청구 현황 갱신 오류를 수정했다. 판매 종료일과 청구 마감일을 검증하고 과거 데이터를 보존한 개발 기록."
---

> English: [When a lottery game closes, its prize-claim history should not disappear](/scratch-lottery-closed-games-tracker-en/)

**내가 개발한 [ScratchLottery의 공식 당첨금 청구 현황](https://saramjh.github.io/scratchLottery/#prizeTracker)이 게임 판매 종료 때문에 갱신되지 않는 문제를 수정했다.** 추적하던 텍사스 게임 3종 중 2종이 운영사의 판매 중 목록에서 빠지면서 발생한 오류다. [2026년 11월 30일 PR #1](https://github.com/saramjh/scratchLottery/pull/1)을 병합하고 GitHub Pages에 배포한 뒤 공개 화면과 데이터를 직접 확인했다.

판매가 종료된 게임이라도 이미 판매된 티켓의 당첨금은 일정 기간 청구할 수 있다. 그래서 판매 상태와 과거 청구 기록을 같은 기준으로 판단하면 안 된다.

![공식 자료 기준일과 판매 중 게임 1종·판매 종료 게임 2종이 표시된 ScratchLottery 청구 현황 화면. 개발자 검증용 원본 코드 실행 화면이다.](/scratch-lottery-closed-games-tracker-en/tracker-20261130-og.png)

*원본 배포 코드를 로컬에서 실행해 촬영한 화면이며 실제 방문자의 사용 기록을 나타내지 않는다.*

## 판매 중 목록에서 사라진 게임 번호

기존 프로그램은 텍사스 복권위원회의 [현재 판매 중인 게임 목록](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/all.html)에서 세 게임을 모두 확인한 다음, 각 게임의 당첨금 청구 현황을 읽었다. 하지만 게임 하나가 목록에서 빠지면 **“Game 2751: current-games entry not found”**라는 예외가 발생하며 프로그램 전체가 종료됐다.

[11월 29일 GitHub Actions 원본 실행 기록](https://github.com/saramjh/scratchLottery/actions/runs/46272444133)에서 그 오류를 확인했다. **11월 18일부터 29일까지 정기 실행이 12회 연속 실패**했다. 여전히 판매 중인 게임의 새로운 통계까지 갱신하지 못했다.

운영사의 [판매 종료 게임 목록](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/expired.html)을 보니 게임 자체가 사라진 것이 아니라 상태가 바뀐 것이었다.

| 게임 | 11월 30일 확인한 공식 상태 | 당첨금 청구 마감일 |
| --- | --- | --- |
| Houston Texans, #2755 | 판매 중 목록에 있음 | 해당 목록에 표시되지 않음 |
| Azulejos, #2751 | 2026년 11월 18일 판매 종료 | 2027년 5월 17일 |
| 50X The Cash, #2712 | 2026년 11월 18일 판매 종료 | 2027년 5월 17일 |

종료된 [Azulejos 공식 상세 페이지](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/details.html_252698620.html)에도 11월 28일 기준 청구 통계가 남아 있었다. 판매 중 목록에 없다는 이유만으로 추적 대상에서 삭제했다면 유효한 기록까지 놓쳤을 것이다.

## 게임 상태와 기록의 유효성을 분리했다

수정한 프로그램은 먼저 게임 번호를 판매 중 목록에서 찾는다. 없다면 판매 종료 목록에서 번호와 이름이 정확히 일치하는 항목을 확인한다. 종료일과 청구 마감일도 날짜로 검사하며, 마감일이 종료일보다 이른 경우는 오류로 처리한다. 항목이 없거나 중복됐거나 출처 정보가 모순되는 상황에서는 임의로 종료 상태를 추측하지 않는다.

상태를 검증한 뒤에는 기존과 동일한 공식 게임별 청구 통계를 읽는다. 공식 통계의 기준일이 이전 저장 기록보다 과거로 돌아가면 갱신을 중단한다. 공개 화면에는 현재 판매 중인지 종료됐는지를 표시하고, 종료 게임에는 판매 종료일·청구 마감일·공식 출처 링크를 제공한다.

각 게임의 기존 **과거 스냅샷 45개**를 원본 Git 데이터와 대조해 모두 보존했다. 이어 11월 28일 자료를 한 개씩 추가해 **게임별 46개 이력**을 만들었다. 11월 28일은 공식 통계 기준일이고 11월 30일은 코드가 배포된 날짜다. 두 날짜를 혼동하면 최신 데이터의 범위를 잘못 알릴 수 있다.

이 작업에서 복권 시뮬레이터의 확률 계산은 변경하지 않았다. 청구되지 않은 당첨권이 있다는 사실만으로 지금 매장에서 살 수 있는 복권 한 장의 당첨확률을 계산할 수는 없다.

## 실제로 검증한 범위

새로운 Python 회귀 테스트 **8건**은 현재 판매 게임과 종료 게임 구분, 잘못된 이름·중복 항목, 날짜 검증, 이력 보존을 다룬다. 기존 웹사이트·수학 학습·아키텍처·내비게이션 검사도 통과했다. 브라우저에서는 **320·390·768·1440px** 화면을 확인했고 가로 넘침이나 JavaScript 오류는 없었다. 같은 공식 데이터로 갱신 코드를 다시 실행해도 파일에 추가 변경이 생기지 않았다.

[PR #1](https://github.com/saramjh/scratchLottery/pull/1)의 원격 CI와 [GitHub Pages 배포](https://github.com/saramjh/scratchLottery/actions/runs/46351842898)가 성공했다. 공개 홈페이지·JSON·사이트맵의 HTTP 200 응답을 별도로 확인했고, 판매 중 게임 1종·종료 게임 2종과 게임별 46개 이력이 반영돼 있었다.

**2026년 12월 1일 추가 확인:** 수정 이후 [11월 30일 정기 실행](https://github.com/saramjh/scratchLottery/actions/runs/46438721548)과 [12월 1일 정기 실행](https://github.com/saramjh/scratchLottery/actions/runs/46667717725)이 모두 성공했다. 두 실행에서 refresh와 deploy 작업도 정상 종료됐다. [공개 데이터](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json)는 게임별 **48개 이력**과 **11월 30일 기준 공식 통계**를 담고 있다. 수정 후 첫 두 차례의 자동 갱신은 확인됐지만, 앞으로의 실행 결과까지 보장하는 것은 아니다.

**2026년 12월 3일 운영 확인:** [12월 2일 정기 갱신](https://github.com/saramjh/scratchLottery/actions/runs/46903357027)에서 파일 생성과 검사는 성공했지만, 마지막 `main` 푸시를 GitHub가 `fatal error in commit_refs_rules`로 거부했다. 배포 작업은 실행되지 않았다. 이때 [공개 JSON](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json)에는 게임별 **48개 스냅샷**이 남아 있었고, 마지막 공식 통계 기준일은 **11월 30일**이었다. 저장소에 공개된 규칙 조회만으로는 푸시 거부의 정확한 원인을 확인할 수 없었다. 청구 통계를 읽을 때는 추적기에 표시된 자료 기준일을 함께 확인해야 한다.

**2026년 12월 4일 추가 확인:** [12월 3일 정기 실행](https://github.com/saramjh/scratchLottery/actions/runs/47127317318)에서 데이터 갱신·검사·커밋·Pages 배포가 모두 성공했다. [공개 JSON](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json)에는 게임 3종 각각 **49개 스냅샷**이 있으며, 최신 공식 자료 기준일(`sourceDate`)은 **2026년 12월 2일**이다. 파일 갱신 시각(`updatedAt`)은 **2026년 12월 3일 14:30 UTC**다. 12월 2일 실행 실패 이후 다시 공개 갱신이 이루어진 것은 확인됐지만, 앞선 푸시 거부의 원인은 여전히 알 수 없다.

**2026년 12월 13일 추가 확인:** [12월 4일 실행](https://github.com/saramjh/scratchLottery/actions/runs/47353506843)부터 [12월 12일 실행](https://github.com/saramjh/scratchLottery/actions/runs/48985224944)까지, 기존 GitHub Actions의 **9회 연속 정기 갱신**에서 `refresh`와 `deploy` 작업이 모두 성공한 것을 원본 실행 기록으로 확인했다. [공개 JSON](https://saramjh.github.io/scratchLottery/data/live/texas-scratch-watch.json)은 게임 3종 각각 **58개 스냅샷**을 유지하며, 최신 공식 자료 기준일(`sourceDate`)은 **12월 11일**, 파일 갱신 시각(`updatedAt`)은 **12월 12일 14:24 UTC**다. GitHub `main`의 원본 데이터와 공개 파일도 일치한다. 앞서 확인한 푸시 거부의 근본 원인은 여전히 불명확하다. 이 기록은 9번의 갱신·배포 성공을 보여줄 뿐, 실제 사용자 수나 이후 실행의 성공을 보장하지 않는다.

## 활성 목록과 과거 기록은 다르다

상품이 단종되거나 문서가 만료되거나 관측 항목이 보관 상태가 돼도 비슷한 문제가 생긴다. *지금 이용할 수 있는가*, *과거 기록이 유효한가*, *원본 출처가 데이터를 계속 제공하는가*는 서로 다른 질문이다. 이번 수정은 항목 하나의 판매 상태 변화가 전체 데이터 수집을 멈추지 않도록 그 기준을 나눈 작업이다.

[ScratchLottery](https://saramjh.github.io/scratchLottery/)는 실제 돈을 걸지 않는 무료 시뮬레이터다. 공식 청구 현황은 공개된 기록이지 실제 판매 티켓의 당첨 확률이 아니다. [기존 확률 실험 글](/scratch-lottery-simulation-ko/)과 [인터랙티브 수학 학습 화면](https://saramjh.github.io/scratchLottery/math/)에서 독립 시행과 실제 인쇄된 복권의 차이를 볼 수 있다.

원본 자료: [수정 PR과 테스트](https://github.com/saramjh/scratchLottery/pull/1) · [공식 판매 중 게임](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/all.html) · [공식 판매 종료 게임](https://www.texaslottery.com/export/sites/lottery/Games/Scratch_Offs/expired.html) · [공개 추적 화면](https://saramjh.github.io/scratchLottery/#prizeTracker).
