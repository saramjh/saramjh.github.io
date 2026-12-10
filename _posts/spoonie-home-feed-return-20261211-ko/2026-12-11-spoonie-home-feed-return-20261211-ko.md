---
title: "Spoonie 레시피를 읽고 뒤로 돌아와도 홈 피드 위치가 유지되도록"
description: "Spoonie PR #65가 홈 피드에서 레시피로 이동한 뒤 원래 카드와 불러온 목록을 되찾는 과정을 설명한다. 공개 모바일 브라우저에서 30개 카드와 추가 요청 0건을 확인했다."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /spoonie-home-feed-return-20261211-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /spoonie-home-feed-return-20261211-en/
tags: ["Spoonie", "레시피", "홈 피드", "뒤로 가기", "스크롤 위치", "브라우저 내비게이션"]
image: /assets/images/dev/spoonie-home-feed-return-20261211/spoonie-home-feed-return-ko.png
image_width: 1200
image_height: 630
published: true
related_urls:
  - /spoonie-pwa-search-state-recovery-ko/
  - /spoonie-public-cache-freshness-20261203-ko/
seo:
  title: "Spoonie 홈 피드 뒤로 가기: 보던 카드 위치로 돌아오는 방법"
  description: "홈 피드를 깊게 내린 뒤 레시피를 열고 돌아올 때 같은 카드 위치를 찾도록 만든 Spoonie PR #65. 실제 모바일 브라우저에서 목록 30개 유지와 추가 피드 요청 0건을 확인했다."
---

> English: [How Spoonie keeps your place in the home feed](/spoonie-home-feed-return-20261211-en/)

레시피를 보려고 홈 피드를 한참 내렸다가 상세 화면에 들어간 뒤, 브라우저에서 뒤로 가기를 누르면 방금 보던 자리가 남아 있어야 한다. Spoonie의 [PR #65](https://github.com/saramjh/spoonie/pull/65)는 이 동작을 2026년 12월 6일 수정했다. 깊게 불러온 카드 목록을 다시 가져오지 않고, 떠나기 전에 화면에 보이던 카드와 위치를 기억한다.

12월 11일 공개 [Spoonie 홈 피드](https://spoonie.kr/)를 익명 모바일 Chrome에서 확인했다. 카드 30개를 불러온 뒤 약 9,115px 아래에 있는 레시피를 열고 돌아왔다. 원래 카드의 화면 내 위치는 위에서 83px였고, 복귀 후에도 83px였다. 불러온 카드 30개가 남았으며 복귀 후 추가 `optimized_feed_view` 페이지 요청은 0건이었다. 이 수치는 **한 번의 공개 브라우저 재현 결과**다.

<figure>
  <img src="/assets/images/dev/spoonie-home-feed-return-20261211/spoonie-home-feed-return-ko.png" alt="Spoonie 홈 피드의 여러 카드를 내린 뒤 레시피를 열고 뒤로 돌아오는 흐름. 같은 카드를 강조했고, 익명 모바일 Chrome 1회 검사에서 카드 30개 유지, 위치 오차 0px, 추가 피드 요청 0건을 관찰했다." width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;">
  <figcaption>원본 구현을 설명하기 위해 직접 그린 동작 도식이다. 실제 Spoonie 게시물 이미지나 이용자 화면 캡처는 아니다.</figcaption>
</figure>

## 직접 확인하는 순서

[Spoonie](https://spoonie.kr/) 홈에서 레시피 목록을 여러 페이지 내린다. 중간에 있는 레시피 하나를 열어 내용을 본 뒤, 브라우저의 뒤로 가기로 홈에 돌아온다. 원래 보던 카드가 같은 위치에 있는지 살펴보자. 홈 메뉴를 새로 누르는 경우에는 목록 맨 위로 이동하는 동작이 따로 유지된다.

이 흐름은 검색 결과 탭의 뒤로 가기와 구분된다. [11월 검색 상태 복원 작업](/spoonie-pwa-search-state-recovery-ko/)은 URL에 검색어와 탭을 보관하는 것이었고, 이번 작업은 홈의 긴 피드에서 보던 카드가 어디였는지 기억하는 것이다.

## 복귀할 카드를 어떻게 찾는가

기존 구현에서는 홈으로 돌아오는 `popstate` 이벤트마다 피드 캐시를 다시 확인했다. 불러온 페이지가 많을수록 복귀 전후에 목록과 위치가 달라질 여지가 있었다. [원본 병합 코드](https://github.com/saramjh/spoonie/commit/7c7e7e7bfc8bb770322dd80081b7bead62b0194a)는 다음과 같이 나뉜다.

1. 레시피로 이동하기 직전, `saveHomeReturn`이 현재 브라우저 방문 기록의 `history.state`에 임의 토큰을 저장한다. Next.js가 사용 중인 기존 기록 정보는 유지한다. 화면에 보이던 카드 ID, 카드의 위쪽 위치, 스크롤 좌표와 현재 방문자 구분값은 메모리에 보관한다.
2. 뒤로 가기 후 `beginHomeReturn`이 같은 방문 기록 항목과 방문자에 해당하는지 확인한다. 최근 5분 이내의 복귀라면 `useSWRInfinite`에서 이미 가진 피드 페이지를 재사용하고 불필요한 재요청을 피한다.
3. `SeamlessItemList`는 카드가 다시 그려진 뒤 저장한 카드의 화면 내 위치를 맞춘다. 필요한 경우 최대 약 1.2초 동안 카드 렌더링을 기다리며, 그 사이 사용자가 스크롤하거나 입력을 시작하면 위치 복원 시도를 중단한다.

원본 위치 정보는 현재 브라우저 세션의 메모리와 방문 기록 항목에 묶인다. 새로고침이나 다른 계정으로 바뀐 상황에서도 같은 목록을 영구 보존한다는 뜻은 아니다. 원래 홈 메뉴를 누르면 의도적으로 맨 위부터 읽기 시작할 수 있다.

## 병합 기록과 실제 화면 확인

[PR #65](https://github.com/saramjh/spoonie/pull/65)는 12월 6일 병합됐다. [GitHub Actions 브라우저 검사](https://github.com/saramjh/spoonie/actions/runs/47601364909)가 성공했고, 원본 테스트는 브라우저 뒤로 가기와 앱 내부 뒤로 가기를 구분해 깊게 내려간 피드의 복원을 확인한다.

공개 홈페이지는 HTTP 200을 반환했다. 실제 배포된 JavaScript 파일에는 `spoonieHomeReturn` 기록과 `data-home-feed-item` 카드 식별자를 사용하는 코드가 있었다. 익명 Chrome의 390px 화면에서 직접 측정한 결과도 위와 같이 일치했다. 다만 이 소스 확인만으로 배포 자산이 특정 Git 커밋과 바이너리 수준으로 완전히 일치한다고 단정하지는 않는다.

로그인 계정 간 전환, 기기별 복원 성공률, 실제 이용자의 재방문 증가나 서버 비용 변화는 이번 검사에서 측정하지 않았다. [원본 소스와 공개 브라우저 검증 기록](/assets/data/dev-spoonie-home-feed-return-20261211.json)에는 사용한 코드 경로와 숫자, 검증 범위가 들어 있다.

앞서 작성한 [Spoonie 공개 데이터 캐시 글](/spoonie-public-cache-freshness-20261203-ko/)은 서버가 페이지를 만드는 횟수를 줄이는 변경을 다룬다. 홈에서 보던 카드를 복원하는 방식과는 별개다. 이 외 Spoonie 작업은 [개발 포트폴리오](/portfolio/spoonie/)에서 연결해 두었다.
