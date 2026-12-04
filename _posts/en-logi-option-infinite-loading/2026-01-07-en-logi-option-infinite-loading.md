---
title: "Logi Options+ Infinite Loading Issue (Apple Devices)"
description: "A January 2026 Logi Options+ loading issue on macOS, with an update linking to Logitech’s subsequently released patch."
date: 2026-01-07
tags: ["Logi Options+", "Apple", "Infinite Loading", "Fix", "Logitech"]
permalink: /en-logi-option-infinite-loading/
layout: default
lang: en
image: /en-logi-option-infinite-loading/001.png
legacy_asset_url: /posts/en-logi-option-infinite-loading/
alternate_lang: ko
alternate_url: /kr-logi-option-infinite-loading/
---

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 24px; border-radius: 4px; font-size: 0.95rem;">
  🇰🇷 <strong>한국어 버전 안내:</strong> 이 글의 한국어 번역 및 국내 환경 가이드는 <a href="/kr-logi-option-infinite-loading/"><strong>Logi Options+ 무한 로딩 문제 안내 (한국어)</strong></a>에서 확인하실 수 있습니다.
</p>
### Logi Options+ Infinite Loading Issue: A Guide for Apple Device Users
<img src="001.png" alt="Logitech Infinite Loading">

**Update for the January 2026 incident:** Logitech released an [official patch](https://www.logitech.com/blog/2026/01/07/restoring-access-to-options-and-g-hub-on-macos/) on January 7, 2026. If your Mac was affected by that certificate-related startup failure, **do not uninstall the existing app**. Follow the [patch installation steps](/en-logi-option-infinite-loading-solution/). The patch does not address every possible cause of an infinite loading screen.

#### What happened in January 2026

Starting January 6, some macOS users reported that Logi Options+ remained stuck on its startup loading screen. Reinstalling or clearing the cache did not address the underlying certificate problem.

#### Cause and official response

Logitech identified an expired certificate used for communication between app processes. It published a patch installer on January 7 for macOS 26 Tahoe, 15 Sequoia, 14 Sonoma, and 13 Ventura, with instructions to run the installer over the existing app.

#### Before installing the patch

**Keep the existing Logi Options+ installation.** Logitech warns that uninstalling it can remove saved customizations. The [fix guide](/en-logi-option-infinite-loading-solution/) contains the official download link and installation precautions. For startup problems with other causes or dates, consult Logitech's current support guidance.
