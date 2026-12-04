---
title: "혼자 여러 GitHub Pages를 굴리다 보니 생긴 애널리틱스 고민 (4) — 지금 상태와 열린 질문"
description: "속성을 병합한 지 얼마 안 됐기 때문에 '효과가 있었다'고 말할 수 있는 데이터는 아직 없습니다. 지금 보이는 스냅샷과, 여전히 답을 모르는 채로 남은 질문들을 정리하며 시리즈를 마칩니다."
date: 2026-09-18
modified: 2026-12-04
last_modified_at: 2026-12-04
tags: ["GA4", "Google Analytics", "Search Console", "Microsoft Clarity", "GitHub Pages", "SEO"]
permalink: /gh-pages-analytics-notes-4-open-kr/
layout: default
lang: ko
alternate_lang: en
alternate_url: /gh-pages-analytics-notes-4-open-en/
---

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 16px; border-radius: 4px; font-size: 0.95rem;">
  🌐 <strong>English Edition available:</strong> Read the English version at <a href="/gh-pages-analytics-notes-4-open-en/"><strong>Analytics Notes (English Edition)</strong></a>.
</p>

<p style="background: rgba(120, 90, 0, 0.08); border-left: 4px solid #b8860b; padding: 10px 14px; margin-bottom: 24px; border-radius: 4px; font-size: 0.9rem;">
  📚 <strong>시리즈 목차</strong> — <a href="/gh-pages-analytics-notes-1-problem-kr/">1편 문제 정의</a> · <a href="/gh-pages-analytics-notes-2-reasoning-kr/">2편 근거 탐색</a> · <a href="/gh-pages-analytics-notes-3-decision-kr/">3편 결정과 적용</a> · 4편 <strong>지금 상태와 열린 질문</strong> (현재 글) · <a href="/gh-pages-analytics-notes-5-followup-kr/">5편 네이버 2위와 트래픽 증가 이후</a>
</p>

## 먼저 분명히 할 것: 이건 "효과 검증"이 아닙니다

병합한 지 아직 얼마 되지 않았고, 병합 전후를 비교할 만큼 충분한 기간의 데이터도, 통제된 비교군도 없습니다. 그래서 이 글은 "GA4를 통합했더니 트래픽/순위가 올랐다"를 증명하는 글이 아닙니다. 지금 시점에 보이는 걸 스냅샷으로 남기고, 앞으로 이 구조가 맞았는지 스스로 점검할 수 있는 기준을 정리해두는 정도입니다.

## 지금 보이는 스냅샷

통합된 GA4 속성에서 최근 90일 기준 `hostName`으로 세션을 나눠보면 대략 이런 모양입니다.

| 호스트 | 세션 | 활성 사용자 |
| :--- | :--- | :--- |
| saramjh.github.io | 672 | 651 |
| 127.0.0.1 (로컬 테스트) | 16 | 16 |
| localhost (로컬 테스트) | 1 | 1 |

당시 보고서에서 운영 호스트와 로컬 테스트 호스트를 분리해서 볼 수 있었다는 사실은 확인됩니다. 다만 운영 호스트의 세션을 모두 실제 사용자로 분류할 수는 없습니다. 자동화된 접근이나 참여하지 않은 짧은 세션도 있을 수 있습니다. 이 스냅샷만으로 9월 속성 변경의 효과를 측정할 수도 없습니다.

### 2026-11-20 원본 계정 재확인

`blog` GA4 속성의 **현재 웹 스트림은 1개**이며, 스트림 이름은 `blog`, 측정 ID는 `G-4DYFKSNFBG`입니다. Search Console의 사이트 루트 URL 접두사 `https://saramjh.github.io/`은 `siteOwner`, 도메인 항목 `sc-domain:saramjh.github.io`은 `siteUnverifiedUser`입니다. 현재 스트림 수와 URL 접두사 소유권은 확인됐습니다. 9월 당시 계정 구성이나 각 도구의 실제 이벤트 전송·사용자 연결 여부까지 확인할 수는 없습니다.

### 2026-12-04 추가 측정: 같은 호스트의 14일씩 비교

원본 `blog` GA4 속성에서 `hostName = saramjh.github.io`인 데이터를 다시 확인했다. 두 기간은 Asia/Seoul 기준으로 각각 14일이며 겹치지 않는다. [Google 검색 클릭 보고서](/independent-tools-google-search-results-ko/)와는 다른 측정이다.

| GA4 지표 | 11월 5~18일 | 11월 19일~12월 2일 |
| :--- | ---: | ---: |
| 세션 | 500 | 666 |
| 페이지 조회 | 510 | 684 |
| 참여 세션 | 80 | 215 |

세션은 **166회(33.2%)** 늘었지만 유입처별 방향은 달랐다. `naver / organic`은 **17→121세션**, `google / organic`은 **44→24세션**, `bing / organic`은 16→27세션이다. `m.search.naver.com / referral`은 15→66세션인데, **이 추천 유입을 자연검색에 합산하지 않는다.** 최근 구간의 `(direct) / (none)`은 **419/666세션(62.9%)**으로, 정확한 유입 출처를 알 수 없는 비중도 크다.

이 수치는 **해당 호스트 전체에서 GA4가 기록한 데이터**다. 블로그와 별도로 운영하는 GitHub Pages 도구 일부가 같은 호스트를 공유한다. 따라서 블로그 글만 읽은 사람 수가 아니며 자동화 트래픽을 독립적으로 배제하지도 못했다. 참여 세션 또한 이해·만족·정비 성공을 뜻하지 않는다. 최근 구간에 엡손 한국어 안내 경로의 페이지 조회가 232회였지만, 경로별 세션을 호스트 전체 세션에 다시 더해서는 안 된다. 검색 순위가 오른 원인이나 실제 제품 이용도 확인할 수 없다.

조회 조건과 출처별 합계를 개인정보 없이 옮긴 [집계 JSON](/assets/data/dev-c143-ga4-hostname-20261204.json)을 첨부했다. 위의 9월 스냅샷이나 이전 검색 유입 보고서와 기간이 달라 수치를 합산할 수 없다.

## 여전히 답을 모르는 것들

- **SEO에 실제로 영향이 있었는가**: [2편](/gh-pages-analytics-notes-2-reasoning-kr/)에서 짚었듯, 루트 도메인 신뢰 공유는 인과관계가 실증된 적이 없는 설명입니다. Search Console에서 몇 달 뒤 색인/노출 추이를 지켜봐야 뭔가 말할 수 있을 텐데, 지금은 판단할 근거가 없습니다.
- **Clarity를 언제 통합해야 하는가**: 지금은 트래픽이 적어 미룬 결정인데, 어느 시점(어느 정도 트래픽)이 되면 다시 검토해야 할지 기준을 정해두지 않았습니다.
- **도구가 더 늘어날 때 어떤 방식으로 측정할 것인가**: 현재 속성에는 스트림이 약 10개가 아니라 1개입니다. 앞으로 도구가 늘어나면 각 도구의 태그, 이벤트 경로와 보고 목적부터 확인한 뒤 스트림 또는 속성을 추가할지 판단해야 합니다. 데이터 임계값에 미칠 영향은 아직 측정하지 않았습니다.
- **애초에 이 문제가 "1인 개발자, 다중 프로젝트, 단일 루트 도메인"이라는 조합에서만 유효한 고민인지**: 팀 단위로 여러 서비스를 운영하는 경우와는 상황이 다를 수 있어서, 이 시리즈의 결론을 그대로 일반화하기는 조심스럽습니다.

## 같은 고민을 하는 분들께

같은 상황(커스텀 도메인 없는 GitHub Pages 프로젝트 페이지 여러 개)에 계신 분이라면, 최소한 아래 세 가지는 자신의 계정에서 직접 확인해보시길 권합니다.

1. 실제로 커스텀 도메인을 안 붙인 프로젝트들이 전부 같은 루트 도메인 아래 있는지 (`https://<계정>.github.io/<레포>/` 형태인지)
2. GA4에서 "속성"과 "데이터 스트림"을 구분해서 쓰고 있는지, 아니면 저처럼 매번 속성을 새로 만들고 있었는지
3. `https://saramjh.github.io/`의 사이트 루트 **URL 접두사 속성(URL-prefix property)**이 검증됐는지. 같은 HTTPS 호스트의 프로젝트 경로를 포함하며, 도메인 속성은 별도로 **DNS 검증**이 필요합니다([Google 공식 속성 범위](https://support.google.com/webmasters/answer/34592?hl=en)).

이 시리즈가 정답을 제시하지는 못했지만, 적어도 이 세 가지 질문 자체는 확인해볼 가치가 있다고 생각합니다. 저도 트래픽이 늘거나 새로운 사실을 알게 되면, 이 시리즈에 이어서 다시 기록을 남기겠습니다.

← [1편부터 다시 보기](/gh-pages-analytics-notes-1-problem-kr/)

→ [5편: 네이버 2위와 트래픽 증가 이후로 이어집니다](/gh-pages-analytics-notes-5-followup-kr/)
