---
title: "Korean typing fails in Whale over Jump Desktop: a tested fix"
description: "Korean works in NAVER Whale's address bar but disappears in ChatGPT over Jump Desktop Fluid? Use this tested Whale extension and optional macOS input helper."
date: 2026-12-10
modified: 2026-12-10
last_modified_at: 2026-12-10
layout: default
lang: en
alternate_lang: ko
alternate_url: /jump-desktop-whale-korean-input-fix/
permalink: /en-jump-desktop-whale-korean-input-fix/
tags: ["Jump Desktop", "NAVER Whale", "Korean input", "Remote desktop", "macOS", "Browser debugging"]
image: /jump-desktop-whale-korean-input-fix/jump-whale-korean-cover.png
published: true
seo:
  title: "Fix Korean input in Whale over Jump Desktop Fluid"
  description: "Tested workaround when Korean keys reach NAVER Whale but fail in ChatGPT fields through Jump Desktop Fluid. Extension setup, optional ABC helper and limits."
---

> 한국어 안내: [점프데스크톱에서 웨일 한글 입력 오류 해결하기](/jump-desktop-whale-korean-input-fix/)

**If Korean works in NAVER Whale's address bar but fails in the ChatGPT message field while using Jump Desktop Fluid, this workaround may fit your setup.** In a test on October 13, 2026, Korean key events reached the page without inserting the expected text. I wrote a Whale extension to handle the missing insertion and verified Korean typing in the tested ChatGPT and Wrtn editors.

The workaround has two parts. The [Whale extension](#install-the-whale-extension) handles text insertion in web editors. A separate [macOS helper](#optional-macos-abc-helper) holds the remote Mac's input method on ABC while Jump is connected. Holding ABC alone did not resolve the missing insertion in Whale.

![Diagram introducing the Jump Desktop and Whale Korean input workaround](/jump-desktop-whale-korean-input-fix/jump-whale-korean-cover.png)

*This guide reports tests from October 13, 2026. The tools are independently developed workarounds, not official NAVER Whale or Jump Desktop patches.*

## Check whether your symptoms match
{: #check-symptom }

While connected to the Mac from an iPad using Jump Desktop Fluid, compare Korean input in two places:

1. Type a Korean word in Whale's address bar.
2. Type the same word in a ChatGPT message field, without sending it.

In the reproduced issue, the address bar worked while characters disappeared or failed to insert in the web editor. Backspace still worked.

| Observation | Next check |
|---|---|
| Korean works in the address bar but fails in ChatGPT | Try the Whale extension |
| Web typing works, but the Mac changes input methods during a Jump session | Consider the optional ABC helper |
| Korean fails in every application, including the address bar | Check the iPad and Mac keyboard settings first |
| The same issue occurs in Chrome or Safari | Test that browser separately; this extension was verified in Whale |

The documented environment used Jump Desktop for iPad 10.15.42, Jump Desktop Connect for Mac 10.15.42.0, macOS 26.6.2 and Whale 5.39.412.57 (Chromium 150). These are the versions used for the test, not minimum compatibility guarantees.

## Install the Whale extension
{: #install-the-whale-extension }

[Download the JumpHangulWhale 0.1.1 ZIP](/jump-desktop-whale-korean-input-fix/JumpHangulWhale-0.1.1.zip).

1. Extract the ZIP to a folder you plan to keep.
2. Open **whale://extensions** in Whale on the Mac.
3. Turn on **Developer mode** and choose the option to load an unpacked extension.
4. Select the extracted folder containing **manifest.json**, **fix.js** and **background.js**.
5. Refresh ChatGPT and try Korean input in a message draft.

In the documented configuration, the extension activates automatically for ChatGPT. On Wrtn or another site, click its toolbar button in the relevant tab to turn the correction on. You may need to enable it again after reloading or reopening that site.

Review the [source repository](https://github.com/saramjh/whale-jump-hangul-fix) before installing an unpacked extension. The original blog also publishes [SHA-256 checksums](/jump-desktop-whale-korean-input-fix/SHA256SUMS.txt) for the downloadable archives.

## Optional macOS ABC helper
{: #optional-macos-abc-helper }

If the remote Mac keeps switching input methods during a session, the separate [JumpInputGuard 2.0.3 macOS ZIP](/jump-desktop-whale-korean-input-fix/JumpInputGuard-2.0.3-macos-universal.zip) manages the Mac's ABC input state. The intended setup is to compose Korean on the iPad while the Mac remains on ABC.

After placing the app in Applications, choose **Auto** in its settings. The October test showed ABC being selected during an active Jump session and the previous input method being restored when the last session ended. Manual On, Off and Quit controls are also available.

![Diagram of the ABC helper's automatic, manual, off and quit modes](/jump-desktop-whale-korean-input-fix/guard-controls.svg)

The helper targets macOS 13 or later. The Apple Silicon build was run in the test; the Intel build was checked at build and signing-verification level. The published app was not Apple Developer ID signed or notarized. Review the source and verify that you trust the package before considering any macOS security exception.

You can skip the helper when the Mac's input method already behaves as needed. The Whale editor insertion issue still requires its own test.

## Verify Korean typing without sending a message
{: #verify-input }

Enter this text in ChatGPT's message box, including the final space:

    안녕하세요 테스트 때 때가 됐다

Look for disappearing syllables or errors around the double consonants. In Wrtn, first enable the extension for that tab and run the same test. To test ABC switching, connect, disconnect and reconnect through Jump, watching the input indicator on the Mac.

Automatic session detection was checked with the original Jump Connect version. If a later version changes that behavior, the helper's manual On and Off controls are available.

## Why the web editor lost characters
{: #technical-evidence }

The first suspicion was a mismatch between Korean and ABC keyboard layouts. Yet the insertion problem remained with the Mac on ABC. In the failing Whale editor, Korean keydown events arrived, but the corresponding beforeinput and input insertion events were missing. Backspace deletion events still worked.

The original run recorded 202 native key events, including 100 keydown events and 59 Unicode-key events. During the correction test, 56 insertText commands succeeded and none failed. Those counts come from the tested run; they do not measure a success rate across users or other editors.

The [public test evidence](https://github.com/saramjh/whale-jump-hangul-fix/blob/main/docs/evidence.md) describes the event observations and the [project repository](https://github.com/saramjh/whale-jump-hangul-fix) contains the implementation. The correction targets the editor insertion step, leaving the separate ABC management problem to the optional helper.

## Troubleshooting and limits

If the editor still loses Korean text, confirm that the extension is enabled and refresh the page. On sites other than ChatGPT, enable it using the toolbar button for that tab. If the Mac remains on ABC after a Jump session, check whether the helper is in manual On mode; switch to Auto or Off to restore the previous method.

I verified this workaround in ChatGPT and Wrtn under the October 2026 environment. Canvas editors, other browsers, later Jump releases and every possible Korean input method were outside the test. The exact internal cause in Whale was not established.

For more diagnostic detail, read the [original Korean guide](/jump-desktop-whale-korean-input-fix/). A related article covers [keeping AI coding context across remote devices](/en-ai-coding-context-continuity-cokacremote/).
