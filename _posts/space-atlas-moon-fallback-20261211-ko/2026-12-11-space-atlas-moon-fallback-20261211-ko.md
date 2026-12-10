---
title: "3D가 열리지 않아도 달의 위상을 배울 수 있게: Space Atlas 2D 대체 모델"
description: "Space Atlas 달 위상 페이지의 WebGL 의존성을 분리한 실제 수정 기록. 2D SVG, 위상 조절, 퀴즈가 3D 렌더러와 어떻게 분리되는지 설명한다."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /space-atlas-moon-fallback-20261211-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /space-atlas-moon-fallback-20261211-en/
tags: ["Space Atlas", "달의 위상", "WebGL", "접근성", "과학 교육", "점진적 향상"]
image: /assets/images/portfolio/space-atlas-moon-phases.png
image_width: 1280
image_height: 820
published: true
seo:
  title: "달 위상 2D 대체 화면과 퀴즈: Space Atlas WebGL 개선"
  description: "달 위상 시뮬레이터가 3D 렌더링에 실패해도 2D 궤도 그림과 퀴즈를 유지하도록 고쳤다. 원본 코드·공개 화면과 실제 학습 방법."
---

> English version: [Learning Moon phases when 3D cannot load](/space-atlas-moon-fallback-20261211-en/)

**[Space Atlas 달 위상 시뮬레이터](https://spaceatlasedu.org/moon/phases/)는 3D 장면을 만들지 못해도 먼저 2D 태양·지구·달 궤도 그림을 보여주도록 바뀌었다.** 달의 위치를 조절하는 학습 로직과 퀴즈 초기화도 선택적인 3D 렌더러에서 분리했다. 2026년 12월 5일 [원본 소스 변경](https://github.com/saramjh/space_atlas_student/commit/3f9c3af90653f383f7d0b81b796fd49eff9d93e0)을 확인했고, 12월 11일 공개 페이지와 JavaScript 파일에 반영된 상태를 검증했다.

학습자가 알고 싶은 것은 달의 밝은 부분이 왜 달라지는가이다. 3D 그래픽을 불러오지 못한다는 이유로 그 질문과 활동까지 사라지지 않게 구성했다.

## 화면이 먼저 제공하는 2D 모델

<figure>
  <img src="/assets/images/portfolio/space-atlas-moon-fallback-20261211.svg" width="640" height="600" loading="lazy" alt="왼쪽에서 오는 햇빛을 기준으로 지구를 가운데 두고 원형 궤도에 달을 표시한 Space Atlas의 2D 대체 그림. 점선은 지구에서 달로 향한다." style="display:block;width:100%;max-width:560px;height:auto;margin:auto;">
  <figcaption>12월 11일 공개 달 위상 페이지에 포함된 SVG 궤도 그림을 정적 도판으로 옮겼다. 실제 학습 페이지에서는 슬라이더와 궤도 조작으로 달의 위치가 바뀐다. 그림의 거리와 크기는 실제 비율이 아니다.</figcaption>
</figure>

페이지의 기본 HTML에는 `moonSystemFallback` SVG와 초기 위상 설명이 들어 있다. 3D 캔버스는 처음에 숨겨 두고, 필요한 모듈과 그래픽 장면 생성이 성공하면 3D 화면으로 전환한다. 그 과정에서 오류가 발생하거나 WebGL 컨텍스트가 손실되면 2D 궤도를 유지하거나 다시 표시한다.

이때 퀴즈를 실행하는 `initQuiz`는 3D 초기화 함수 `initMoonSpatialModel`보다 먼저 호출된다. 학습 활동을 3D 모듈 로딩의 성공 여부와 별개로 구성한 것이 이번 변경의 핵심이다. [현재 공개 JavaScript](https://spaceatlasedu.org/assets/js/moon-phases.js)에서 해당 순서를 직접 확인할 수 있다.

## 달의 위상을 확인하는 짧은 활동

1. [달 위상 페이지](https://spaceatlasedu.org/moon/phases/)를 열고 상현달(First Quarter)에서 **지구에서 본 달 원반의 몇 퍼센트가 밝을지** 먼저 예측한다.
2. 0`360° 궤도 슬라이더나 위상 바로가기를 조절한다. 위에서 본 태양·지구·달 배치와 지구에서 바라본 밝은 부분을 비교한다.
3. 화면의 설명과 퀴즈로 예측을 점검한다. 상현달의 'quarter'는 위상 주기의 약 4분의 1 지점이라는 뜻이며, 보이는 달 원반의 약 절반이 밝다.

일반적인 달의 위상은 **지구 그림자가 달을 가려서** 생기는 현상이 아니다. 태양에 비친 달을 지구에서 바라보는 방향이 달라지면서 밝게 보이는 면적이 바뀐다. 이 모델은 단순화한 원형 궤도와 약 29.5일의 위상 주기를 사용하며, 관측 지역의 실제 밤하늘이나 식을 예보하지 않는다.

## 어디까지 확인했는가

변경 전에는 Three.js를 페이지 시작 시 직접 불러왔지만, 현재는 선택적인 3D 장면 생성 함수 안에서 불러온다. [원본 회귀 검사](https://github.com/saramjh/space_atlas_student/blob/3f9c3af90653f383f7d0b81b796fd49eff9d93e0/ci/verify_moon_learning_geometry.mjs)도 기본 SVG, 3D 지연 초기화, 퀴즈 실행 순서와 WebGL 오류 처리를 점검한다.

2026년 12월 11일 공개 페이지와 `moon-phases.js`의 **HTTP 200 및 소스 구조**를 확인했다. 이는 배포된 코드의 구조를 검증한 결과다. GPU가 없는 모든 학교 기기나 제한된 브라우저에서 실제 수업이 문제없이 진행되는지 시험했다는 의미는 아니다. 기본 JavaScript가 실행되지 않으면 정적 설명과 그림은 남지만 슬라이더 반응과 퀴즈는 동작하지 않는다. 이 변경을 전체 사이트의 오프라인 지원으로 해석해서도 안 된다.

원본 파일, 확인 날짜 및 공개 페이지의 SHA-256은 [검증 원본·배포 해시 JSON](/assets/data/dev-space-atlas-moon-fallback-20261211.json)에도 남겼다.

앞선 [Moon Orbit Catcher 구현 기록](/space-atlas-gravity-lab-moon-orbit-catcher-ko/)에서는 위상 게임의 과학 모델을 설명했다. 이번 수정은 같은 달 위상 수업을 그래픽 기능이 제한된 환경에서도 볼 수 있도록 만드는 **학습 경로의 설계 변경**이다. [Space Atlas 개발 기록](/portfolio/space-atlas/)에서도 다른 검증·교육 자료를 살펴볼 수 있다.
