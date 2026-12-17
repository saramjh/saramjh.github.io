---
title: "Gemini에서 내 Windows PC 원격 제어하기: cokacremote MCP 커넥터 연결 방법"
description: "웹 Gemini에 커스텀 MCP 서버를 연결해 내 Windows PC를 원격으로 쓰는 방법. cokacremote Desktop 다운로드, MCP URL 복사, Gemini + Custom 추가, OAuth 승인, 401 오류 해결까지 정리했습니다."
date: 2026-12-17
tags: ["Gemini", "MCP", "cokacremote", "Windows", "AI 에이전트"]
permalink: /cokacremote-gemini-connector-ko/
layout: default
lang: ko
alternate_lang: en
alternate_url: /cokacremote-gemini-connector-en/
image: /assets/img/cokacremote-gemini/steps.png
image_width: 1200
image_height: 630
seo:
  title: "Gemini 커스텀 MCP 커넥터 연결 방법 — cokacremote로 Windows PC 원격 제어"
  description: "Gemini 커넥터 > + Custom에 cokacremote MCP URL을 붙여넣고 OAuth 승인 후 읽기 전용으로 검증하는 방법. 다운로드와 401 해결 포함."
  keywords: ["cokacremote Gemini", "Gemini 커스텀 커넥터 연결 방법", "Gemini MCP 서버 연결", "Windows PC 원격 제어 AI", "Gemini 커넥터 401"]
---

> **English:** [Connect cokacremote Desktop to Gemini Web](/cokacremote-gemini-connector-en/)

**핵심 답변:** cokacremote Desktop은 Windows PC를 원격 MCP 서버로 열어줍니다. 웹 Gemini에서 **커넥터**를 열고 **+ Custom**을 선택한 뒤 cokacremote MCP URL을 붙여넣고, OAuth 화면에서 인증 키를 입력해 승인하면 됩니다. 연결 후에는 채팅에서 **@**로 커넥터를 지정하고, 처음에는 읽기 전용 요청으로 검증하세요.

<figure>
  <img src="/assets/img/cokacremote-gemini/steps.png" alt="cokacremote Desktop을 웹 Gemini에 연결하는 5단계" width="1200" height="630" loading="lazy" style="width:100%;height:auto;">
  <figcaption>그림 1. 전체 연결 흐름 5단계.</figcaption>
</figure>

## 먼저 cokacremote Desktop 다운로드하기

다운로드 페이지: **[cokacremote Desktop Manager 다운로드](/cokacremote-desktop/)**

- **Windows 10/11 (안정판 v0.3.0):** 다운로드 페이지에서 **Windows downloads**를 선택해 ZIP을 받고, 파일 전체를 압축 해제한 뒤 최상위 `INSTALL.cmd`를 확인하고 실행하세요. 서명되지 않은 설치 파일이라 Windows SmartScreen이 확인을 요구할 수 있습니다.
- **Mac Apple Silicon (프리뷰 v0.4.0-rc.2):** **Mac preview downloads**를 선택하세요. 미리 빌드된 DMG/ZIP은 Apple 공증을 받지 않아 macOS가 실행을 막을 수 있고, 소스 설치 패키지는 Node.js, Rust, Xcode Command Line Tools가 필요합니다. Gatekeeper를 전체 비활성화하지 마세요.
- 데스크톱 매니저에는 업스트림 MCP 서버가 포함돼 있지 않습니다. 아직 없다면 [kstost/cokacremote GitHub 저장소](https://github.com/kstost/cokacremote)에서 받아 README대로 설치한 뒤, 매니저로 서버·터널·OAuth 상태를 확인하세요.

## 시작 전에

- **cokacremote Desktop**이 설치돼 실행 중인 Windows PC. 커넥터를 쓰는 동안 앱을 켜 두세요. 앱이나 터널이 멈추면 Gemini가 PC에 닿지 못합니다.
- Gemini **커스텀 앱/커넥터**를 쓸 수 있는 Google 계정. 메뉴 이름과 사용 가능 여부는 계정, 지역, 언어에 따라 다릅니다. 커스텀 커넥터는 **웹 Gemini**에서 먼저 추가하고, 이후 모바일 앱에서도 쓸 수 있습니다.
- cokacremote Desktop에 표시되는 **MCP URL**과 **인증 키**. 둘 다 비밀값으로 취급하세요. `https://…trycloudflare.com/mcp` 같은 터널 URL은 터널이 재시작되면 바뀔 수 있으니, 다시 연결할 때는 현재 URL을 복사하세요.

> **보안 경고:** 이 커넥터를 승인하면 cokacremote가 노출하는 도구에 따라 Gemini가 PC에서 명령을 실행하고 파일을 바꿀 수 있습니다. 본인 서버만 연결하고, MCP URL과 인증 키를 공개하지 마세요. 처음에는 읽기 전용 요청으로 검증하세요.

## 1단계. cokacremote Desktop 실행하고 MCP URL 복사하기

1. Windows PC에서 **cokacremote Desktop**을 실행합니다.
2. 터널이 연결될 때까지 기다립니다.
3. **MCP URL**을 복사합니다. `https://your-tunnel.trycloudflare.com/mcp`처럼 `/mcp`로 끝나야 합니다.
4. **인증 키**를 준비해 둡니다. 인증 키는 Gemini 채팅이 아니라 cokacremote 승인 페이지에 입력합니다.

## 2단계. 웹 Gemini에서 추가하기

1. 컴퓨터에서 [gemini.google.com/customize/connectors](https://gemini.google.com/customize/connectors)를 엽니다.
2. **+ Custom**을 클릭합니다. 계정에 따라 **설정 > 연결된 앱 > 커스텀 앱 > 커스텀 앱 추가** 또는 **설정 > Personal Intelligence > 연결된 앱** 아래에 있을 수 있습니다.
3. **MCP Server URL** 칸에 cokacremote MCP URL을 붙여넣습니다.
4. **Next** 또는 **Connect**를 클릭합니다.

<figure>
  <img src="/assets/img/cokacremote-gemini/connect-dialog.png" alt="MCP Server URL 입력란, 위험 동의 체크박스, Connect 버튼이 있는 Gemini 커스텀 MCP 커넥터 대화상자 도식" width="1200" height="630" loading="lazy" style="width:100%;height:auto;">
  <figcaption>그림 2. 연결 대화상자 도식. 실제 메뉴 이름은 계정에 따라 다를 수 있습니다.</figcaption>
</figure>

## 3단계. Google 연결과 cokacremote OAuth 승인하기

1. Gemini가 위험 동의 체크박스를 보여주면 **I understand and accept the security and privacy risks**에 체크하고 **Connect**를 클릭합니다.
2. Google 계정 연결 화면에서 연결 내용을 확인하고 **Agree and continue** / **Accept and continue**를 선택합니다.
3. cokacremote 승인 페이지가 열리면 cokacremote Desktop의 **인증 키**를 입력하고 승인합니다. 이 단계가 PC 소유를 증명합니다.
4. 로그인 후 Gemini가 **Connect this MCP server** 대화상자를 체크박스 해제 상태로 다시 열면, 체크하고 **Connect**를 한 번 더 클릭하세요. 커스텀 커넥터 흐름에서 알려진 동작입니다.

cokacremote는 OAuth 동적 클라이언트 등록을 지원하므로 클라이언트 ID나 시크릿을 따로 입력할 필요가 없습니다. Gemini가 자동으로 등록합니다.

## 4단계. 읽기 전용 요청으로 검증하기

새 Gemini 채팅에서 **@**를 입력해 cokacremote 커넥터를 선택하고, 먼저 무해한 요청을 해보세요.

```text
@cokacremote 내 Documents 폴더 파일 목록을 보여줘. 아무것도 바꾸지 마.
```

```text
@cokacremote 현재 작업 폴더와 남은 디스크 용량을 보여줘. 읽기 전용으로만.
```

PC의 실제 결과가 돌아오면 연결이 된 것입니다. 그다음에야 파일 쓰기나 명령 실행 작업을 맡기고, 승인 프롬프트는 매번 확인하세요.

## 평소 사용법

- Gemini가 일반 지식으로 답하지 않고 PC를 쓰게 하려면 **@**로 커넥터를 명시하세요.
- 폴더, 정확한 작업, 바꾸면 안 되는 것을 적으세요. 예: `@cokacremote C:\DEV\my-project에서 테스트를 실행하고 실패만 요약해줘. 파일은 수정하지 마.`
- cokacremote Desktop과 터널을 켜 두세요. 요청이 갑자기 실패하면 앱부터 확인하고, 터널 URL이 바뀌었는지 보세요. URL이 바뀌었으면 Gemini에서 기존 커스텀 커넥터를 제거하고 새 URL로 다시 추가해야 합니다.
- 더 이상 필요 없으면 Gemini 설정에서 커넥터를 해제하고, 인증 키가 공유된 적이 있으면 교체하세요.

## Gemini 커스텀 커넥터 연결 안 될 때 (401·+Custom 없음)

- **+ Custom 옵션이 없음:** 커스텀 앱은 계정별로 다릅니다. 컴퓨터 웹 Gemini에서 개인 Google 계정으로 **Customize > Connectors**와 **설정 > 연결된 앱**을 모두 확인하세요. 옵션이 없으면 아직 계정에 기능이 열리지 않은 것입니다.
- **연결 후 401/unauthorized:** OAuth 승인이 끝나지 않은 것입니다. 다시 연결해 cokacremote 인증 키 페이지까지 완료하세요. 인증 키를 채팅에 붙여넣지 마세요.
- **연결은 되는데 도구가 실패함:** 터널이 새 URL로 재시작됐거나 cokacremote Desktop이 종료됐을 수 있습니다. 앱을 다시 실행하고 현재 MCP URL을 복사한 뒤, URL이 바뀌었으면 커넥터를 다시 추가하세요.
- **위험 체크박스 화면으로 되돌아감:** 체크하고 **Connect**를 다시 클릭하세요. 로그인 후 두 번째 확인이 필요한 경우가 있습니다.
