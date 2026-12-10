---
title: "Spoonie 공개 페이지는 재사용하고, 수정된 레시피는 갱신하기"
description: "Spoonie 공개 페이지 캐시와 갱신 사례. PR #63의 상세 조회 공유와 PR #64의 검증형 Edge 캐시 조건, 12월 11일 실제 응답을 추가 확인했다."
date: 2026-12-03
modified: 2026-12-11
last_modified_at: 2026-12-11
tags: ["Spoonie", "Next.js", "성능", "Netlify"]
permalink: /spoonie-public-cache-freshness-20261203-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /spoonie-public-cache-freshness-20261203-en/
image: /assets/img/dev/spoonie-cache-freshness-20261203/spoonie-public-cache-freshness-ko.png
image_width: 1200
image_height: 630
published: true
seo:
  title: "Spoonie: 공개 페이지 캐싱과 수정 내용 갱신을 함께 설계"
  description: "Spoonie PR #57~#64 공개 캐시·갱신과 조건부 Edge 검증. 운영 한식 토픽에서 검증된 Edge 적중은 관찰되지 않았다."
---

> English: [Cache the public page, not the reader's private state](/spoonie-public-cache-freshness-20261203-en/)

레시피 사이트의 공개 페이지를 매번 서버에서 새로 렌더링할 필요는 없다. 그러나 캐시를 늘리기만 하면 작성자가 글을 수정하거나 비공개로 바꾼 뒤에도 오래된 공개 화면이 남을 수 있다. **Spoonie의 2026년 12월 3일 변경은 이 두 문제를 함께 다룬 작업**이다. 병합한 [PR #57](https://github.com/saramjh/spoonie/pull/57)부터 [PR #61](https://github.com/saramjh/spoonie/pull/61)까지 공개 화면과 사용자별 데이터의 경계를 나누고, 수정 내용이 공개 캐시에 반영될 경로를 다시 점검했다.

<figure>
  <img src="/assets/img/dev/spoonie-cache-freshness-20261203/spoonie-public-cache-freshness-ko.png" alt="Spoonie 공개 캐시 구조 설명도. 토픽·파트너 안내는 재사용 가능한 공개 HTML, 계정 진입은 공개 화면과 브라우저 세션을 분리, 작성자 수정은 캐시 무효화와 일시 장애 한 번 재시도 경로로 연결된다." width="1200" height="630" loading="lazy" style="display:block;width:100%;height:auto;">
  <figcaption>PR #57~#61의 원본 변경 사항을 바탕으로 그린 구조 설명도. 함수 호출 절감량을 측정한 그래프는 아니다.</figcaption>
</figure>

## 실제로 반복 렌더링하던 곳

12월 3일 수정 전 점검에서 공개 [토픽 화면](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D)과 [크리에이터 안내](https://spoonie.kr/partners/creators), 브랜드 안내 화면은 익명 방문자에게도 `private, no-store` 응답을 내보냈다. 토픽 페이지가 서버에서 URL 검색 매개변수를 읽고, 파트너 안내 화면은 서버의 인증 확인에 묶여 있었기 때문이다.

[PR #57](https://github.com/saramjh/spoonie/pull/57)은 토픽의 첫 공개 데이터와 메타데이터를 재사용할 수 있도록 서버 렌더링 경계를 바꿨다. 토픽의 `?tab=post`, `?page=2` 이동은 기존 공개 데이터 경로를 사용하는 브라우저 쪽 동작으로 옮겼다. 파트너 안내는 공개 HTML과 로그인한 사용자에게만 필요한 상태를 분리했다. 사이트의 토픽·파트너 경로는 유지했다.

계정 진입 화면도 같은 관점에서 살폈다. [PR #58](https://github.com/saramjh/spoonie/pull/58)은 `/login`, `/signup`, `/forgot-password`, `/reset-password`의 공개 첫 화면을 정적 껍데기로 분리했다. 로그인 상태와 안전한 복귀 경로의 판단은 기존 브라우저 세션 흐름을 사용한다. 비밀번호나 계정별 상태를 공개 캐시 HTML에 넣는 방식이 아니다.

## 캐시 시간을 늘렸다가 되돌린 이유

[PR #59](https://github.com/saramjh/spoonie/pull/59)는 공개 레시피·토픽의 ISR 재생성 대기 시간을 600초에서 1,800초로 늘리는 실험이었다. 하지만 콘텐츠 수정 뒤 오래된 결과가 더 오래 보일 수 있다는 문제가 남았다. [PR #60](https://github.com/saramjh/spoonie/pull/60)에서는 두 경로를 **600초로 되돌렸다.** 현재 원본 코드의 `src/app/recipes/[id]/page.tsx`와 `src/app/topics/[tag]/page.tsx`에서도 `revalidate = 600`을 확인했다.

PR #60은 공유 탐색 링크 `IntentLink`의 hover·focus 사전 RSC 요청도 제거했다. 이에 따라 [11월 19일에 기록한 hover 중심 사전 요청 방식](/spoonie-rsc-prefetch-20261119-ko/)은 당시 구현 이력이며, 현재 공통 링크의 동작과는 다르다. 기존 클릭 이동과 키보드 접근성은 유지하는 방향으로 검사했다.

## 비공개 전환 후에도 갱신 기회를 남기기

속도만 생각하면 비공개 글을 저장하거나 삭제할 때 공개 캐시 무효화 호출을 생략하고 싶어진다. 그런데 이전 공개→비공개 전환에서 캐시 갱신이 일시적으로 실패했다면, 이후 비공개 수정에서도 갱신을 건너뛰는 것은 안전하지 않다.

이 위험 때문에 [PR #61](https://github.com/saramjh/spoonie/pull/61)은 작성자의 저장·삭제 경로에서 무효화를 다시 시도할 기회를 복구했다. 공통 `revalidateItemPage` 경로는 네트워크 오류나 HTTP 429·5xx가 발생하면 **한 번만 추가 시도**한다. HTTP 401 같은 4xx 인증·검증 오류를 자동 재시도하지 않고, 끝내 실패한 갱신은 경고로 남긴다. 이 설계가 모든 오래된 캐시를 반드시 즉시 지운다는 뜻은 아니다.

## 확인한 범위

다섯 PR은 모두 원본 저장소에 병합됐고, 각 PR의 GitHub 검사와 Netlify Deploy Preview가 통과했다. PR #61은 Vitest 471개와 미사용 이미지 보호 검사 6개를 통과했다. 12월 3일 운영 [토픽](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D), [파트너 안내](https://spoonie.kr/partners/creators), [로그인](https://spoonie.kr/login) 등을 익명 HTTP 요청으로 확인했을 때 공개 캐시 헤더와 HTTP 200이 관측됐다. Chrome 390px·1440px에서도 세 공개 화면이 오류 없이 표시됐다.

**실제 Netlify Functions 호출 절감량은 확인하지 못했다.** 공개 응답 캐시 헤더만으로 과금 대상 서버 실행 횟수를 계산할 수 없고, 운영 계정에서 글을 실제로 비공개로 바꾸는 동작도 수행하지 않았다. 따라서 여기서 검증한 것은 병합된 설계, 회귀 검사와 익명 공개 화면의 상태다.

## 원본 변경과 연결된 작업

- [PR #57: 토픽·파트너 공개 화면 캐시 분리](https://github.com/saramjh/spoonie/pull/57) · [병합 커밋](https://github.com/saramjh/spoonie/commit/ee22160d309a3f455c4b264c197f7e7f2dca6925)
- [PR #58: 로그인 등 네 화면의 공개 껍데기](https://github.com/saramjh/spoonie/pull/58) · [병합 커밋](https://github.com/saramjh/spoonie/commit/3f61077f64c7a16b67ebc54bc0ad4d89cfc4dd64)
- [PR #59: ISR 갱신 간격 실험](https://github.com/saramjh/spoonie/pull/59) · [병합 커밋](https://github.com/saramjh/spoonie/commit/ac19bec0da36dd56fb8bc80c415c3720a7fef582)
- [PR #60: 간격 복구와 불필요한 사전 요청 제거](https://github.com/saramjh/spoonie/pull/60) · [병합 커밋](https://github.com/saramjh/spoonie/commit/4d8bc70f1928f4649563d9521e285ebb830a001a)
- [PR #61: 일시 장애 캐시 갱신 재시도](https://github.com/saramjh/spoonie/pull/61) · [병합 커밋](https://github.com/saramjh/spoonie/commit/296dd4e5a0850cb025e05144efa606322ac2fce8)
- [Spoonie 개발 사례](/portfolio/spoonie/) · [11월 탐색 요청 개선](/spoonie-rsc-prefetch-20261119-ko/) · [레시피 재료량 표시 개선](/spoonie-recipe-amount-readability-ko/)


## 12월 4일 추가 확인: 공개 토픽에서 중복된 데이터 조회 줄이기

공개 페이지를 캐싱해도 최초 생성이나 재생성 시 토픽 데이터가 여러 번 조회되면 불필요한 작업은 남는다. 12월 4일 병합한 [Spoonie PR #62](https://github.com/saramjh/spoonie/pull/62)는 이 문제를 별도로 다뤘다. 토픽 페이지의 메타데이터, 레시피·게시물 수, 처음 보여 줄 목록이 각각 자료를 읽는 대신, **한 번 불러온 익명 공개 토픽 스냅샷을 공유**하도록 변경했다.

원본 PR에 기록된 읽기 전용 비교에서는 '집밥', '한식', '1~2인분' 세 토픽의 **Supabase 요청이 각 4회에서 1회**로 줄었다. 원본 결과에는 목록의 항목 ID·정렬·작성자 표시가 유지됐다는 비교도 포함돼 있다. 이 값은 세 토픽을 대상으로 한 조회 횟수이며, 전체 사이트의 데이터베이스 부하나 비용이 75% 줄었다는 측정은 아니다.

같은 PR에서 삭제 전 토픽 태그를 캐시 무효화 대상으로 유지하고, 과도하게 넓은 요청이나 다른 소유자의 항목을 처리하지 않도록 제한도 검사했다. 인코딩된 역슬래시가 포함된 일부 잘못된 공개 주소에 대해서는 Next.js 핸들러에 도달하기 전에 404를 반환하는 Netlify Edge 규칙을 추가했다. 일반 토픽 주소와 정상적인 검색 매개변수는 이 차단 규칙의 대상이 아니다.

[PR #62의 GitHub 검사](https://github.com/saramjh/spoonie/actions/runs/47272580973)와 [Netlify Deploy Preview](https://deploy-preview-62--spoonie-web.netlify.app/topics/%ED%95%9C%EC%8B%9D)는 확인됐다. 12월 4일 읽기 전용 요청으로 [운영 한식 토픽](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D)과 Preview의 해당 페이지에서도 HTTP 200을 확인했다. **운영 사이트가 PR #62의 정확한 병합 커밋을 배포했는지는 별도로 확인되지 않았고, Netlify Functions·Edge 호출 감소량도 측정하지 못했다.** 따라서 여기서 검증한 성과는 원본 저장소의 병합·검사, 지정 토픽의 데이터 조회 비교, 공개 페이지의 응답이다.

- [PR #62: 공개 토픽 조회와 잘못된 경로 처리](https://github.com/saramjh/spoonie/pull/62) · [병합 커밋](https://github.com/saramjh/spoonie/commit/3bae8e357091921cddbb5e67be8f95419c3c5eff)


## 12월 11일 추가 확인: 공개 상세 조회 공유와 Edge 캐시 적중 조건

12월 5일 병합된 [PR #63](https://github.com/saramjh/spoonie/pull/63)은 공개 레시피·레시피드 상세 페이지의 메타데이터와 본문 렌더링이 같은 항목을 별도로 조회하던 경로를 정리했다. React의 렌더링 범위 `cache`를 이용해 동일 요청 안에서 익명 공개 항목 정보를 공유한다. 로그인한 사용자의 개별 상태나 ISR 갱신 간격은 바꾸지 않았다. 원본 로컬 Next 서버 계측에서 항목 REST 조회는 렌더링당 1건이었다. 다른 요청까지 합하면 레시피는 6건, 댓글을 포함한 레시피드는 7건이다. 실제 Netlify 과금 호출 수는 측정하지 않았다.

같은 날 병합된 [PR #64](https://github.com/saramjh/spoonie/pull/64)는 공개 토픽 HTML을 Netlify Edge 내부 캐시에서 재사용할 조건을 구현했다. 로그인 쿠키·인증·쿼리 매개변수·RSC 요청이 없는 정규 토픽 문서가 대상이다. 최신 공개 항목이 최대 12개이고 검증용 JSON이 128KiB 이하인 경우, 저장된 HTML의 SHA-256 지문을 새 공개 스냅샷과 비교한 뒤 일치할 때만 재사용한다. 그렇지 않으면 기존 Next.js 응답을 사용한다. 내부 Edge 항목의 12시간 보관과 기존 ISR 600초 설정은 서로 다른 기준이다.

12월 11일 [운영 한식 토픽](https://spoonie.kr/topics/%ED%95%9C%EC%8B%9D)에 익명 HTTP 요청을 두 번 보냈다. 모두 HTTP 200이었지만 검증된 Edge 적중을 나타내는 `x-spoonie-topic-cache: hit-verified` 헤더는 없었다. [PR #64 원본 Deploy Preview](https://deploy-preview-64--spoonie-web.netlify.app/topics/%ED%95%9C%EC%8B%9D)도 두 요청 모두 HTTP 200과 `x-spoonie-topic-probe: miss:marker`를 반환했다. 이 토픽에서 적격 스냅샷 표시가 확인되지 않았으며, 어느 조건 때문인지는 응답만으로 알 수 없다.

**이 토픽에서 검증된 Edge 캐시 적중은 관찰하지 못했다.** 원본 병합·검사 통과가 운영 캐시 적중이나 비용 절감을 보장하지는 않는다. 다른 토픽의 적중 여부, 전체 기능 장애, Netlify Functions 비용과 Supabase 전송량 감소도 판단하지 않았다. [원본 코드와 익명 HTTP 검증 기록](/assets/data/dev-spoonie-cache-pr63-pr64-native-readback-20261211.json)에 범위와 수치를 남겼다.

- [PR #63 병합 커밋](https://github.com/saramjh/spoonie/commit/599c20b595a29c47c4fcb11dfa9366cf570392e6) · [원본 CI](https://github.com/saramjh/spoonie/actions/runs/47463699836)
- [PR #64 병합 커밋](https://github.com/saramjh/spoonie/commit/f9b775bc66426c427ed750ecae22a2c0c1ccb0d5) · [원본 CI](https://github.com/saramjh/spoonie/actions/runs/47485577249)
