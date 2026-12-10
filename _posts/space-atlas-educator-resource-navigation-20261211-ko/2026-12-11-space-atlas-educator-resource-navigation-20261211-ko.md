---
title: "무료 천문학 수업에서 교사용 자료를 바로 찾게 만든 방법"
description: "Space Atlas의 무료 수업 5개와 홈페이지에 교사용 자료 바로가기 링크를 추가했다. 달 위상·계절 활동지로 이어지는 실제 화면과 원본 코드 변경을 확인한다."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /space-atlas-educator-resource-navigation-20261211-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /space-atlas-educator-resource-navigation-20261211-en/
tags: ["Space Atlas", "교사용 자료", "천문학 교육", "웹 접근성", "내부 링크", "개발 기록"]
image: /assets/images/dev/space-atlas-educator-navigation-20261211/moon-phases-resource-path-original.png
image_width: 1200
image_height: 630
published: true
related_urls:
  - /space-atlas-education-resource-paths-ko/
  - /space-atlas-moon-fallback-20261211-ko/
seo:
  title: "Space Atlas 무료 수업에서 교사용 활동지 찾기"
  description: "무료 천문학 수업과 홈페이지 6개 화면에서 교사용 자료로 바로 이동하도록 개선했다. 달 위상·지구 계절 활동지, 실제 화면과 변경 코드를 확인한다."
---

> English version: [Making teaching resources easier to find inside a Space Atlas lesson](/space-atlas-educator-resource-navigation-20261211-en/)

**Space Atlas 홈페이지와 천문학 수업 5개에 ‘Explore teaching resources’ 바로가기 링크를 추가했다.** 교사는 수업 설명을 처음 열었을 때 이 링크를 누르면 같은 페이지 아래쪽의 교사용 자료 구역으로 이동할 수 있다. 2026년 12월 9일 반영한 변경이다.

시뮬레이터 자체는 무료로 이용할 수 있다. 교사용 자료 구역에는 무료 인쇄용 안내서가 있는 수업도 있고, 별도로 유료 교실용 자료 묶음을 안내하는 링크도 있다. 이번 바로가기 링크를 누른다고 다운로드나 결제가 시작되지는 않는다.

## 달 위상 수업에서 직접 확인하기

[달 위상 시뮬레이터](https://spaceatlasedu.org/moon/phases/)를 열어 첫 설명 아래의 **Explore teaching resources**를 누르면 된다. 화면이 같은 페이지 안의 교사용 자료 영역으로 이동한다. 여기서 [무료 달 위상 교사 안내서·학생 활동지](https://spaceatlasedu.org/assets/handouts/moon-phases-cer.html)를 열거나, 시뮬레이터로 돌아가 태양이 비추는 달의 반쪽과 지구에서 밝게 보이는 부분을 비교해 볼 수 있다.

[지구 계절 수업](https://spaceatlasedu.org/earth/seasons/)도 같은 방식이다. 23.5°로 기울어진 자전축을 0°로 바꿔 보면서 햇빛의 입사각 차이를 관찰한 뒤, [무료 지구 계절 활동지](https://spaceatlasedu.org/assets/handouts/earth-seasons-no-tilt.html)에 예상과 관찰 결과를 정리할 수 있다. 두 활동지 주소는 12월 11일 공개 접속 상태를 확인했다.

<figure>
  <img src="/assets/images/dev/space-atlas-educator-navigation-20261211/moon-phases-resource-path-original.png" alt="Space Atlas 달 위상 수업의 실제 화면 두 부분. 수업 소개 아래 교사용 자료 바로가기 링크와 같은 페이지의 교사용 자료 구역이 차례로 보인다." width="1200" height="630" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;">
  <figcaption>2026년 12월 11일 공개된 달 위상 수업에서 캡처한 두 영역이다. 위쪽은 수업 시작 부분의 바로가기, 아래쪽은 이동할 자료 영역이다. 실제 사용량이나 구매 실적을 나타내는 이미지는 아니다.</figcaption>
</figure>

## 코드에서는 무엇을 바꿨나

[12월 9일 원본 커밋](https://github.com/saramjh/space_atlas_student/commit/8830e3a40b00ac8a64bdfde3fe4f0820a05570e0)에는 크게 세 가지 변경이 있다. 수업 첫머리에 바로가기 링크를 놓고, 아래쪽의 기존 자료 영역에 <code>educator-resources</code> 앵커 ID를 연결했으며, CSS에 터치 영역·키보드 초점 표시·이동 후 상단 여백을 추가했다.

적용된 곳은 [홈페이지](https://spaceatlasedu.org/#educator-resources), [달 위상](https://spaceatlasedu.org/moon/phases/#educator-resources), [일식·월식](https://spaceatlasedu.org/moon/eclipses/#educator-resources), [지구 계절](https://spaceatlasedu.org/earth/seasons/#educator-resources), [태양계 거리 비율](https://spaceatlasedu.org/solar-system/distance-scale/#educator-resources), [중력과 궤도](https://spaceatlasedu.org/solar-system/gravity-and-orbits/#educator-resources) 총 6개 화면이다. 교사용 자료 6종을 새로 만든 것이 아니라 기존 자료를 찾는 경로를 짧게 만든 변경이다.

## 학습 화면 안에서 자료로 연결한 이유

검색으로 들어온 교사는 활동지나 지도 순서를 찾을 수 있고, 학생은 먼저 시뮬레이터를 조작할 수 있다. 서로 다른 목적 때문에 수업 페이지를 두 개로 나누지 않고, 무료 수업의 설명을 유지하면서 교사용 경로를 첫 화면에서 알아볼 수 있도록 했다.

실제 브라우저로 여섯 경로를 모바일 390px과 데스크톱 1280px에서 각각 확인했다. **12개 조합 모두 HTTP 200 응답**, 바로가기 링크 1개와 해당 자료 영역 1개가 있었고, 클릭 시 <code>#educator-resources</code>로 이동했다. 가로 넘침도 발견되지 않았다. 여기서 확인한 것은 해당 화면에서의 이동 동작이지, 교사의 실제 이용률이나 수업 효과가 아니다. [공개 원본·화면 검증 기록](/assets/data/dev-space-atlas-educator-navigation-20261211.json)을 함께 남겼다.

과거 [NCASE 및 Share My Lesson 등재 기록](/space-atlas-education-resource-paths-ko/)은 외부 교육 자료 목록에서 Space Atlas를 발견하는 경로를 다룬다. [달 위상 대체 화면 개발 기록](/space-atlas-moon-fallback-20261211-ko/)은 3D 그래픽이 동작하지 않아도 수업을 이어갈 수 있게 만든 별도의 사례다.
