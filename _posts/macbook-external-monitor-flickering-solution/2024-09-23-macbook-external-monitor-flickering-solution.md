---
title: "MacBook External Monitor Flickering Fix"
modified: 2026-12-09
last_modified_at: 2026-12-09
description: "An archived 2024 MacBook external-monitor flickering guide covering cable checks and model-dependent reset procedures."
date: 2024-09-23
tags: ["MacBook External Monitor Flickering Fix", "MacBook Pro External Monitor Flickering Solution", "MacBook Air External Monitor Flickering Problem", "MacBook External Display Flickering Issue", "MacBook Pro External Display Flickering Solution", "iMac External Monitor Flickering Fix", "iMac External Display Flickering Solution"]
permalink: /macbook-external-monitor-flickering-solution/
layout: default
legacy_asset_url: /posts/macbook-external-monitor-flickering-solution/
lang: en
image: /macbook-external-monitor-flickering-solution/28d26ef777b3e7.webp
social_image: /assets/images/social/macbook-display-flicker-en.png
image_width: 1200
image_height: 630
alternate_lang: ko
alternate_url: /kr-macbook-external-monitor-flickering-solution/
---

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 24px; border-radius: 4px; font-size: 0.95rem;">
  🇰🇷 <strong>한국어 버전 안내:</strong> 이 글의 한국어 번역 및 국내 환경 가이드는 <a href="/kr-macbook-external-monitor-flickering-solution/"><strong>맥북 외장 모니터 깜빡임 문제 해결 가이드 (한국어)</strong></a>에서 확인하실 수 있습니다.
</p>

> **Model note (updated 9 December 2026):** The reset shortcuts in this 2024 guide are for some older Intel Macs. They are not universal fixes for external-display flickering. Apple says an SMC reset is unnecessary on Apple silicon, and its `Option` + `Command` + `P` + `R` NVRAM shortcut is for Intel Macs. Check your exact Mac model before trying the steps below. See [Apple's SMC guidance](https://support.apple.com/en-us/102623) and [startup key combinations](https://support.apple.com/en-us/102603).

## MacBook Air / MacBook Pro / MacBook Trackpad External Monitor Flickering Problem Solution

Flickering alone does not establish that a MacBook has a power-supply fault. Before attempting a reset, check the display cable, adapter and the supported resolution or refresh rate. Apple's [external-display troubleshooting guide](https://support.apple.com/en-us/102501) explains these connection checks; they are a starting point, not a diagnosis of every flicker.

## Solution

Here's a step-by-step guide to help you resolve the issue:
<img src="28d26ef777b3e7.webp" alt="MacBook External Monitor Flickering Fix">

1. **Use Official Adapter and Cable:** Use the official adapter and cable provided with your MacBook Air or MacBook Pro to connect your external monitor.
2. **Turn Off the Power:** Turn off your MacBook Air or MacBook Pro.
3. **Press the Keys:** Press the four keys on the left side of your keyboard `Shift` + `Control` + `Option` + `Power` simultaneously for about 10 seconds. (Note: For Touch Bar models or later, the Power button is a fingerprint reader.)
4. **Release the Keys and Turn On:** Release the keys after 10 seconds and turn on your MacBook Air or MacBook Pro.

## For Desktop Computers

If you're using a desktop computer, follow these steps:

<img src="2e82528b602df.webp" alt="Mac External Monitor Flickering Fix">

1. **Shut Down the Mac:** Shut down your Mac and unplug the power cord.
2. **Wait for 15 Seconds:** Wait for 15 seconds before plugging the power cord back in.
3. **Wait for 5 Seconds:** Wait for 5 seconds before turning on your Mac.

By following these steps, you should be able to resolve the external monitor flickering issue on your MacBook Air, MacBook Pro.

## If the Above Method Does Not Work

NVRAM/PRAM is a memory space where various settings for macOS are stored, including external monitor connection information. Sometimes, conflicts can arise when trying to retrieve this information, preventing the proper signal from being sent to the monitor.
Resetting NVRAM or PRAM on macOS:
Refer to troubleshooting guides from overseas sites and try the following method:

<img src="howtoreset.png" alt="MacBook External Monitor Flickering Fix">

## Reset Method

1. Turn off your computer.
2. Turn it back on and immediately press and hold the `option` + `command` + `P` + `R` keys.
3. Keep holding the keys until you hear the startup sound (ding~) or see the Apple logo appear and disappear, then release the keys.
4. Done.
