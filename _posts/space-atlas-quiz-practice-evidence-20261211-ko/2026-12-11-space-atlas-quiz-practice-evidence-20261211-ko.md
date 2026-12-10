---
title: "Space Atlas 퀴즈가 같은 문제만 반복하지 않게 만든 방법"
description: "Space Atlas의 천문학 수업 27개와 홈페이지에는 각 16문항의 퀴즈 풀이 있다. 회차당 10문항 선택, 수업 본문과 문제 근거 연결, 개인 결과의 한계를 설명한다."
date: 2026-12-11
last_modified_at: 2026-12-11
permalink: /space-atlas-quiz-practice-evidence-20261211-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /space-atlas-quiz-practice-evidence-20261211-en/
tags: ["Space Atlas", "천문학", "과학 교육", "복습 퀴즈", "문항 은행", "출처 검증"]
image: /assets/images/dev/space-atlas-quiz-20261211/quiz-private-results-source.webp
image_width: 750
image_height: 490
published: true
related_urls:
  - /space-atlas-moon-fallback-20261211-ko/
  - /space-atlas-student/
seo:
  title: "Space Atlas 천문학 퀴즈: 16문항에서 10개씩, 수업 근거와 연결"
  description: "27개 천문학 수업과 홈페이지의 448개 문항에서 회차당 10개를 고른다. 이전에 안 나온 6문항을 우선 내고, 수업에서 배운 내용만 확인한다."
---

> English: [Why Space Atlas rotates quiz questions](/space-atlas-quiz-practice-evidence-20261211-en/)

**Space Atlas 퀴즈는 각 수업의 16문항 중 10문항을 한 번에 보여준다.** 다음 회차를 시작하면 직전 회차에서 보지 못한 6문항을 먼저 포함한다. 답의 순서만 바꾸며 같은 문제를 반복하는 방식이 아니다. 천문학 수업 27개와 홈페이지에 이 구조가 적용돼 있다. 각 문제는 퀴즈가 시작되기 전에 해당 페이지에서 설명한 내용과 연결된다.

만들면서 해결하려던 문제는 두 가지였다. 같은 질문이 너무 자주 나오는 것, 그리고 수업에서 다루지 않은 배경지식을 요구하는 질문이었다.

## 금성과 수성의 온도 차이로 복습해 보기

[금성·수성 온도 비교 수업](https://spaceatlasedu.org/solar-system/temperature-comparison/)을 열어 보자. 퀴즈를 풀기 전에 금성의 두꺼운 대기와 수성의 낮과 밤 온도 차이를 설명한 부분을 읽는다. 특히 '평균 표면 온도' 하나로 대기가 거의 없는 행성의 하루 변화를 설명할 수 있는지 생각해 본다.

문항 10개에 답하고 각 해설을 읽는다. 마지막에는 **첫 번째 선택에서 맞힌 수**와 문제별 검토 내용이 표시된다. 다시 시작하면 16문항 중 지난 회차에 없었던 6문항이 새로 나오고, 나머지 4개는 이전 문항과 겹칠 수 있다.

[일식·월식 수업](https://spaceatlasedu.org/moon/eclipses/)에서도 달 궤도의 교점 방향을 움직여 보고 왜 매 삭·보름마다 식이 발생하지 않는지 확인할 수 있다. 각 수업은 자기 주제에 맞는 별도의 문제 풀을 사용한다.

<figure>
  <img src="/assets/images/dev/space-atlas-quiz-20261211/quiz-private-results-source.webp" alt="Space Atlas 격리된 미리보기의 열 문제 퀴즈 결과. 첫 선택 정답 10개 중 7개와 문제별 피드백, 비활성 상태의 커뮤니티 비교가 보인다. 실제 학생 기록이 아니다." width="750" height="490" loading="lazy" decoding="async" style="display:block;max-width:750px;width:100%;height:auto;margin:auto;">
  <figcaption>2026년 12월 5일 원본 프로젝트의 격리된 배포 미리보기에서 만든 예시 화면이다. 7/10은 실제 학생 성적이나 전체 학습자 평균이 아니다. <a href="https://github.com/saramjh/space_atlas_student/blob/8830e3a40b00ac8a64bdfde3fe4f0820a05570e0/docs/screenshots/quiz-private-results-2026-12.webp">원본 화면 이미지</a>.</figcaption>
</figure>

## 문항 수보다 중요한 것은 수업과의 연결

12월 5일 [원본 문항 선택 변경](https://github.com/saramjh/space_atlas_student/commit/00db4e224e4f7bd449d529b055d6a67fb024eeb0)은 16개에서 10개를 고르는 방식을 도입했다. **28개 경로 × 16문항 = 문항 ID 448개**다. [실제 공개 선택 코드](https://spaceatlasedu.org/assets/js/quiz-selection.js)는 직전 회차에 없던 문제를 우선 선택하고, 보기 순서도 바꾼다.

문항을 많이 넣는 것만으로 충분하지는 않았다. 이후 [수업 내용 정렬 변경](https://github.com/saramjh/space_atlas_student/commit/c5b1a3984b8035bb1dd14dd953e2db673b85a6ca)에서 **24개 경로의 문제 79개**를 수정했다. 기존 일부 질문은 해당 페이지에 없는 고급 개념이나 다른 수업의 지식을 요구했다. 현재 문항 ID 448개에는 각각 퀴즈 시작 전에 **같은 페이지 본문에 실제로 등장하는 설명 문구**가 연결돼 있다. [원본 검증 기록](https://github.com/saramjh/space_atlas_student/blob/c5b1a3984b8035bb1dd14dd953e2db673b85a6ca/docs/QUIZ_LESSON_ALIGNMENT_20261205.md)에는 수정 기준과 검사 방법이 정리돼 있다.

온도 수업에서는 해당 페이지가 보여 주는 금성의 대기, 수성의 낮·밤 온도, 비교 기준을 묻는다. 월식 수업에서는 해당 시뮬레이터로 관찰할 수 있는 궤도 교점의 정렬을 확인한다.

다만 설명 문구가 연결돼 있다는 사실만으로 문제의 난이도·교육 효과까지 입증된 것은 아니다.

## 점수와 개인정보를 해석하는 범위

퀴즈 결과는 브라우저에서 개인 복습용으로 보여 준다. [원본 프로젝트 설명](https://github.com/saramjh/space_atlas_student#quizzes-and-privacy-gated-learning-insights)에 따르면 별도의 퀴즈 응답 수집 서비스는 아직 비활성화돼 있어, 실제 이용자의 퀴즈 평균 통계가 제공되지 않는다. 이 설명은 퀴즈 수집 기능에 관한 것이며 사이트 전체에 분석 도구나 광고가 없다는 뜻은 아니다.

다른 회차의 문제 구성이 일부 달라지므로 두 번의 점수 차이를 **학습 능력 향상의 증거**라고 해석할 수 없다. 실제 학교 채택이나 교육 효과도 측정된 사실로 주장하지 않는다.

12월 11일 공개 28개 경로에서 퀴즈 영역과 HTTP 200 응답을 확인했고, 홈페이지·금성/수성·월식의 문항과 보기 4개를 실제 브라우저에서 확인했다. 학생 답안을 전송하거나 통계 서비스를 켜지는 않았다. [원본 근거·공개 화면 확인 기록](/assets/data/dev-space-atlas-quiz-evidence-20261211.json).

앞선 [달 위상 WebGL 대체 화면 글](/space-atlas-moon-fallback-20261211-ko/)은 3D 그래픽 오류와 학습 경로에 관한 것이다. 이번 글은 복습 문항을 고르고 수업 내용에 맞춘 방법을 다뤘다. 다른 구현 과정은 [Space Atlas 개발 포트폴리오](/portfolio/space-atlas/)에서 확인할 수 있다.
