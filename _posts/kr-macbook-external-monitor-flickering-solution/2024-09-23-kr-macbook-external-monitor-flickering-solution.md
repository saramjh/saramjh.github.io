---
title: "맥북 에어 / 맥북 프로 / 맥북 트럭탑 외장 모니터 깜빡임 문제 해결"
modified: 2026-12-09
last_modified_at: 2026-12-09
description: "맥북 외장 모니터의 깜빡임 문제를 다룬 2024년 문제 해결 기록입니다. 케이블 점검과 일부 모델의 재설정 절차를 소개합니다."
date: 2024-09-23
tags: ["맥북에어", "맥북m1", "맥북m2", "화면깜빡임", "외부모니터깜빡임", "플리커링", "HDMI연결불량", "외부모니터깜빡임해결"]
permalink: /kr-macbook-external-monitor-flickering-solution/
layout: default
legacy_asset_url: /posts/kr-macbook-external-monitor-flickering-solution/
lang: ko
image: /kr-macbook-external-monitor-flickering-solution/28d26ef777b3e7.webp
social_image: /assets/images/social/macbook-display-flicker-ko.png
image_width: 1200
image_height: 630
alternate_lang: en
alternate_url: /macbook-external-monitor-flickering-solution/
---

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 24px; border-radius: 4px; font-size: 0.95rem;">
  🌐 <strong>English Edition available:</strong> Looking for the English version? Read <a href="/macbook-external-monitor-flickering-solution/"><strong>MacBook External Monitor Flickering Fix (English Edition)</strong></a>.
</p>

> **모델별 적용 범위 (2026년 12월 9일 확인):** 이 글은 2024년 기록으로, 아래 키 조합은 일부 구형 Intel Mac을 대상으로 합니다. 모든 맥북의 외장 모니터 깜빡임 문제에 적용되는 방법은 아닙니다. Apple에 따르면 Apple silicon Mac은 SMC 초기화가 필요하지 않으며, `Option` + `Command` + `P` + `R` NVRAM 키 조합은 Intel Mac용입니다. 사용 중인 모델을 먼저 확인하고 [Apple의 SMC 안내](https://support.apple.com/en-us/102623)와 [시동 키 조합 안내](https://support.apple.com/en-us/102603)를 참고하세요.

## 맥북 에어 / 맥북 프로 / 맥북 트럭탑 외장 모니터 깜빡임 문제 해결

외장 모니터 화면이 깜빡인다는 증상만으로 배터리나 전원 공급 문제라고 단정할 수는 없습니다. 먼저 디스플레이 케이블 연결과 어댑터, 지원 해상도·주사율을 확인하세요. Apple의 [외장 디스플레이 점검 안내](https://support.apple.com/en-us/102501)에도 이러한 연결 확인 절차가 나옵니다. 이것만으로 모든 깜빡임의 원인을 진단할 수 있는 것은 아닙니다.

## 해결 방법

<img src="28d26ef777b3e7.webp" alt="MacBook External Monitor Flickering Fix">

해외 사이트의 트러블 슈팅을 참고하여 다음과 같은 방법을 시도해 보세요.

- **정식 어댑터와 케이블 사용:** MacBook 에어 또는 MacBook 프로의 정식 어댑터와 정식 케이블을 사용하여 전원을 연결해 주세요.
- **전원 끄기:** 전원을 끕니다.
- **키 누름:** 사진 속의 빨간 사각형을 친 키 4개(왼쪽에 위치한 `shift` + `control` + `option` + `power`)를 동시에 약 10초간 누릅니다. (터치 바 모델의 전원 버튼은 지문 인식하는 버튼입니다.)
- **키에서 손을 뗀 후 전원 켜기:** 10초 후 4개의 키에서 손을 뗍니다. 그리고 전원을 켭니다.

## 데스크탑 컴퓨터의 경우

Mac이 노트북 컴퓨터가 아닌 경우 다음 단계를 따릅니다.

<img src="2e82528b602df.webp" alt="Mac External Monitor Flickering Fix">
- **Mac 시스템 종료:** Mac 시스템을 종료하고 전원 코드를 뽑습니다.
- **15초 후 전원 코드 다시 꽂기:** 15초 후 전원 코드를 다시 꽂습니다.
- **5초 기다리기:** 5초 동안 기다렸다가 전원 버튼을 눌러 Mac을 켭니다.

## 만약 위 방법으로도 해결이 안되는 경우

맥 os의 NVRAM 혹은 PRAM 초기화
맥os의 여러가지 설정값들이 저장되는 메모리 공간으로 이는 외부 모니터 연결정보도 포함되어 기존과 동일한 모니터로 인식이 될때 기존 정보를 불러와 연결을 돕습니다.
이때 기존정보와 충돌이 발생하여 모니터에 신호를 제대로 전달하지 못할때가 있습니다.

<img src="howtoreset.png" alt="MacBook External Monitor Flickering Fix">

## 리셋 방법

1. 컴퓨터 전원을 종료합니다.
2. 전원 켠뒤 곧바로 `option` + `command` + `P` + `R` 키를 누르고 있는다.
3. 시작 사운드(딩~) 가 나거나, 로고가 나타났다가 사라지고나서 몇초후까지 누르고 있는다.
4. 끝
