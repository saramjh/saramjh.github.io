---
title: "AI 코딩 에이전트의 세션 맥락 이어가기: cokacremote"
date: 2026-10-05
modified: 2026-12-10
last_modified_at: 2026-12-10
tags: ["Serena", "Ponytail", "claude-mem", "cokacremote", "ChatGPT MCP", "AI 코딩", "컨텍스트 유지", "세션 컨텍스트", "개발 에이전트", "프로젝트 메모리", "GitHub", "Claude Code", "Cursor", "Codex", "프로젝트 규칙"]
permalink: /ai-coding-context-continuity-cokacremote/
layout: default
lang: ko
alternate_lang: en
alternate_url: /en-ai-coding-context-continuity-cokacremote/
description: "새 코딩 세션에서 Git 상태와 프로젝트 체크포인트를 먼저 확인하고, 이전 결정은 필요할 때 조회하는 cokacremote 구성과 실제 한계를 설명합니다."
excerpt: "cokacremote에서 새 코딩 세션의 현재 Git 상태와 체크포인트를 먼저 읽고, 과거 결정은 필요할 때 조회하도록 구성한 실제 프로젝트 컨텍스트 복구 사례입니다."
seo:
  title: "Claude Code·Cursor·Codex 세션 인계 가이드 | cokacremote"
  description: "Claude Code·Cursor·Codex 세션에서 Git 상태와 체크포인트를 확인하고 검증된 프로젝트 맥락을 이어가는 로컬 구현 사례와 한계."
  keywords:
    - AI 코딩 컨텍스트 유지
    - AI 코딩 에이전트 메모리
    - AI 코딩 에이전트 세션 유지
    - persistent memory
    - context engineering
    - ChatGPT 세션 컨텍스트
    - Serena memory
    - claude-mem
    - Ponytail
    - cokacremote
    - MCP context
    - coding agent memory
image: /ai-coding-context-continuity-cokacremote/context-continuity-og.png
image_width: 1200
image_height: 630
---

# cokacremote로 AI 코딩 세션의 프로젝트 맥락을 이어가는 방법

**제 로컬 cokacremote에서는 새 코딩 세션을 시작할 때 현재 Git 상태와 프로젝트 체크포인트를 확인하고, 과거 결정은 필요한 경우에 조회하도록 구성했습니다. Serena·Ponytail·claude-mem의 역할을 정리하면서 실제로 구현한 부분과 아직 복구하지 못하는 부분을 설명합니다.**

<p style="background: rgba(0, 120, 212, 0.08); border-left: 4px solid #0078d4; padding: 10px 14px; margin-bottom: 22px; border-radius: 4px; font-size: 0.95rem;">
  🌐 <strong>English version:</strong> <a href="/en-ai-coding-context-continuity-cokacremote/">cokacremote: Carry Coding-Agent Context Across Sessions</a>
</p>

MCP 도구 자체는 [cokacremote GitHub 저장소](https://github.com/kstost/cokacremote)에서 확인할 수 있습니다. 아래에서는 제 로컬 코딩 작업에서 사용한 프로젝트 컨텍스트 복구 흐름을 설명합니다.

별도로 공개한 [cokacremote Desktop Manager](https://github.com/saramjh/cokacremote-desktop)는 원본 MCP 서버의 Windows/macOS 연결과 터널을 관리하는 앱입니다. [화면 데모](https://saramjh.github.io/cokacremote-desktop/)는 사용자의 실제 기기 상태가 아닌 시뮬레이션입니다.

**공개 버전과 제 로컬 확장은 다릅니다.** 2026년 11월 23일 확인한 공개 `kstost/cokacremote`는 원격 명령·파일 작업을 위한 MCP 서버입니다. 이 글에서 소개하는 `project_context_bootstrap`, `project_context_checkpoint`, `project_context_recall`은 제가 로컬에서 덧붙인 프로젝트 맥락 관리 기능으로, 공개 저장소를 그대로 설치해도 제공되지 않습니다. 동일한 확장이 없다면 아래의 [수동 인계 메모](#다음-코딩-에이전트를-위한-인계-메모)처럼 Git 상태와 결정을 직접 기록하고 다음 세션에서 확인해야 합니다.

새 코딩 에이전트 세션에서 작업을 이어갈 때는 먼저 `git status --short`와 `git rev-parse HEAD`로 현재 저장소를 확인합니다. 파일을 수정하기 전에 프로젝트 지침과 마지막 체크포인트 또는 [수동 인계 메모](#다음-코딩-에이전트를-위한-인계-메모)를 읽습니다. 인계 메모에는 마지막으로 승인된 결정, 아직 확인되지 않은 작업, 다음에 확인할 테스트나 증빙이 있어야 합니다. 지난 세션에서 그 결정을 저장하지 않았다면 저장소만 읽어서 되살릴 수는 없습니다.

이 순서를 이해하려면 세 가지 컨텍스트의 역할을 구분해야 합니다.

| 개념 | 무엇을 저장/제공하나 | 세션을 넘나드나 |
|---|---|---|
| **Context window** | 지금 모델이 한 번에 볼 수 있는 대화·파일·도구 결과 | 기본적으로 현재 세션 중심 |
| **Instruction file** | `AGENTS.md`, `CLAUDE.md` 같은 반복 규칙·명령 | 파일이 다시 로드되면 유지 가능 |
| **Persistent project memory** | 결정, 폐기안, blocker, 검증 결과, 다음 작업처럼 이어져야 할 의미 상태 | 별도 저장·복구 lifecycle이 있어야 함 |

즉 **큰 컨텍스트 윈도우가 persistent memory를 대신하지 않고, instruction file도 진행 중인 프로젝트 상태 전체를 대신하지 않습니다.** 제 경우 실제 실패 지점도 정확히 여기였습니다.

[웹 ChatGPT를 MCP로 제 Mac에 붙여 로컬 프로젝트를 직접 다루게 만든 뒤](/chatgpt-mcp-local-development-setup/), 이 문제는 더 위험해졌습니다. 도구가 프로젝트 파일을 볼 수 있어도 새 채팅이 이전 세션의 의도·금지사항·폐기안·검증 결과를 정확히 이어받는 것은 별개이기 때문입니다.

저는 그 전에 Serena, Ponytail, claude-mem을 설치해 둔 상태였습니다. 하지만 **설치된 도구가 있다는 사실만으로는 새 세션에 올바른 프로젝트 상태가 자동 복구되지 않았습니다.**

<picture>
  <source media="(max-width: 600px)" srcset="before-context-mobile.svg">
  <img src="before-context.svg" alt="Serena Ponytail claude-mem을 설치했지만 각각의 역할이 분리되어 새 세션에 자동 컨텍스트가 주입되지 않는 상태" width="1200" height="700" style="width:100%;height:auto;">
</picture>

## 왜 AI 코딩 에이전트는 새 세션에서 프로젝트를 잊는가

문제는 각 도구의 역할부터 달랐습니다.

### Serena

Serena는 프로젝트 구조를 이해하고 메모리를 저장·검색하는 데 활용할 수 있습니다. 하지만 **설치돼 있다는 사실 자체가 모든 새 ChatGPT 세션이 Serena 메모리를 자동으로 읽는다는 뜻은 아닙니다.**

어떤 세션에서 언제 조회할지, 무엇을 읽을지, 현재 코드와 충돌하면 어떻게 할지까지 따로 결정해야 합니다.

### claude-mem

claude-mem 역시 과거 세션 맥락을 저장하고 검색하기 위한 도구로 기대했습니다.

그런데 현재 제 로컬 상태를 실제로 검사해 보니 claude-mem은 설치되어 있지만 SQLite corpus의 `observations`, `session_summaries`, `user_prompts`, `tool_uses`가 모두 **0건**이었습니다.

즉 **설치했다는 것과 실제로 내 워크플로우에서 기록이 쌓이고 있다는 것은 전혀 다른 이야기**였습니다.

### Ponytail

이건 더 근본적인 착각이었습니다.

제가 설치해 둔 Ponytail의 실제 역할은 YAGNI, 기존 코드 재사용, 표준 라이브러리 우선, 최소 diff 같은 **구현 정책**입니다.

프로젝트의 과거 결정을 기억하는 메모리 저장소가 아닙니다.

그래서 지금은 Ponytail을 아예 다음처럼 분류합니다.

> 구현 규율은 제공하지만, 프로젝트 메모리의 source of truth는 아니다.

## cokacremote를 쓰면서 세션 문제가 더 선명해졌다

MCP를 통해 웹 ChatGPT가 로컬 파일과 터미널을 직접 다루기 시작하니 오히려 이 문제가 위험해졌습니다.

새 채팅에서 모델이 과거 상태를 잘못 기억하면 단순히 답변을 틀리는 데서 끝나지 않습니다. **실제 파일을 수정하고 명령을 실행할 수 있기 때문입니다.**

예를 들어 이전 세션에서 이미 폐기한 접근을 새 세션이 다시 구현하거나, 오래된 메모리가 현재 Git보다 우선하면 문제가 생깁니다.

제가 필요했던 건 "기억을 많이 넣는 시스템"이 아니라 다음 질문에 답하는 시스템이었습니다.

1. 새 세션은 어디서 현재 상태를 시작해야 하는가?
2. 과거 기억과 현재 코드가 충돌하면 무엇이 이기는가?
3. 중요한 결정은 언제 저장하는가?
4. 과거 이유가 정말 필요할 때만 느린 검색을 할 수 있는가?
5. 매번 Serena·claude-mem을 다 돌리지 않고도 빠르게 시작할 수 있는가?

## 세션 간 컨텍스트 유지의 핵심은 capture → authority → restore였다

결국 cokacremote 안에 별도의 **project context lifecycle**을 넣었습니다.

<picture>
  <source media="(max-width: 600px)" srcset="final-context-flow-mobile.svg">
  <img src="final-context-flow.svg" alt="웹 ChatGPT 세션이 cokacremote bootstrap으로 Git 현재 문서 checkpoint를 먼저 읽고 필요할 때만 Serena claude-mem deep recall을 사용하는 구조" width="1200" height="760" style="width:100%;height:auto;">
</picture>

기본 흐름은 단순합니다.

```text
새 세션 / 프로젝트 재개
        ↓
project_context_bootstrap
        ↓
Git + 현재 상태 문서 + checkpoint + 로컬 정책
        ↓
현재 작업
        ↓
중요한 결정/변경 발생
        ↓
project_context_checkpoint
        ↓
다음 세션이 다시 bootstrap
```

과거의 세부 이유가 부족할 때만:

```text
project_context_recall
        ↓
Serena semantic retrieval
+ claude-mem (실제 corpus가 있을 때만)
```

즉 **빠른 길과 느린 길을 분리**했습니다.

## 실제 코드에서 핵심만 남기면

현재 구현의 핵심 흐름을 개인 경로·인증·운영 설정을 빼고 단순화하면 대략 이렇습니다.

```ts
server.registerTool("project_context_bootstrap", schema, async ({ path, query }) => {
  const root = await resolveProjectRoot(path);
  const checkpoint = await inspectCheckpoint(root);

  const [docs, serena, ponytail, continuity] = await Promise.all([
    collectDocs(root),
    collectSerenaLocalMemories(root, query),
    ponytailLocalPolicy(),
    continuityStatus(root),
  ]);

  const snapshot = projectSnapshot(root);
  const contextHandle = guard.issue(root, snapshot);

  return boundedBootstrap({
    contextHandle,
    checkpoint: checkpoint.snapshot?.data ?? null,
    project: snapshot,
    documents: docs,
    serena,
    ponytail,
    continuity,
  });
});
```

쓰기나 쉘 실행 계열은 bootstrap 없이 바로 실행하지 못하게 했습니다.

```ts
async function mutate(projectPaths, contextHandle, operation) {
  await guard.require(projectPaths, contextHandle);
  return operation();
}
```

그리고 과거 검색은 기본 bootstrap과 분리합니다.

```ts
server.registerTool("project_context_recall", recallSchema, async ({ path, query }) => {
  const root = await resolveProjectRoot(path);

  const [serena, claudeMem] = await Promise.all([
    serenaDeepContext(root, query),
    claudeMemDeepContext(root, query),
  ]);

  return { serena, claudeMem };
});
```

실제 구현은 journal 복구, revision/CAS, working-tree fingerprint, output budget 같은 처리가 더 들어갑니다. 여기서는 **세션 연속성 설계에 필요한 골격만** 남겼습니다.

## 1. Fast bootstrap: 매 세션 시작에서 필요한 것만

`project_context_bootstrap`은 프로젝트 경계나 새 세션에서 먼저 호출합니다.

현재 구현은 기본적으로 다음을 봅니다.

- Git branch / HEAD / working tree
- 현재 상태 문서, source-of-truth, checkpoint, handoff
- 로컬 Serena memory 파일이 있으면 짧은 포인터
- Ponytail의 구현 정책
- 마지막 checkpoint 이후 working tree가 달라졌는지

중요한 점은 **기본 bootstrap에서 Serena나 claude-mem subprocess를 매번 띄우지 않는다는 것**입니다.

한때 모든 기억 도구를 시작 시점마다 다 돌리는 방향도 검토했지만, 그건 지연과 입력량을 키울 수 있어 폐기했습니다.

실제로 한 별도 lifecycle 비교에서는 컨텍스트 provider를 더 붙인 candidate가 baseline보다 입력량과 시간이 오히려 늘었습니다. 그 결과를 "컨텍스트 도구가 많을수록 좋다"는 반례로 보고 중단했습니다.

## 2. Checkpoint: 세션 끝을 기다리지 않고 중요한 변화만 저장

또 하나 바꾼 점은 **세션 종료 시 한 번 저장**하는 방식에 의존하지 않는 것입니다.

다음 같은 사건이 생기면 `project_context_checkpoint`에 남깁니다.

- 사용자가 승인하거나 거절한 방향
- 아키텍처 결정
- 이전 접근의 폐기
- 새로운 금지사항이나 제약
- 중요한 blocker
- 구현 milestone
- 검증 결과
- 다음 세션이 반드시 알아야 할 handoff

현재 구조는 `.context/CONVERSATION.jsonl`에 durable journal을 두고, `.context/SNAPSHOT.json`, `SESSION_CHECKPOINT.md`, `HANDOFF.md`, `DECISIONS.md` 같은 읽기 쉬운 view를 만듭니다.

전체 대화를 그대로 덤프하는 게 목적이 아닙니다.

**다음 세션이 잘못된 방향으로 가지 않기 위해 필요한 의미 상태를 남기는 것**이 목적입니다.

### 다음 코딩 에이전트를 위한 인계 메모

코딩 도구를 바꿀 때 새 도구가 이전 대화를 볼 수 있다고 가정하지 않습니다. 프로젝트의 짧은 인계 메모를 읽게 하고, 작업에 들어가기 전에 현재 저장소 상태와 대조합니다.

아래는 사람이 읽기 위한 예시입니다. `project_context_checkpoint`의 실제 저장 형식을 그대로 옮긴 것은 아닙니다.

~~~text
Goal: 기존 폼에서 저장된 입력값 유지
Branch / HEAD: <현재 브랜치> / <확인된 커밋 SHA>
Decision: 기존 폼 재사용, 데이터베이스 스키마 변경 보류
Verified: <테스트 명령>, <결과>, <실행 일시>
Held / unknown: 이전 배포 결과 미확인, 재실행 금지
Next action: 수정 전에 원본 배포 기록부터 확인
Evidence: <소스 파일>, <테스트 또는 이슈>, <원본 실행 기록>
~~~

각 항목에는 확인한 값만 적습니다. 다음 세션에서 `git status --short`, `git rev-parse HEAD`로 메모와 현재 코드 상태가 맞는지 확인합니다. 반복되는 개발 규칙은 저장소의 지침 파일에 두고 각 도구에서 읽게 할 수 있습니다. 다만 그 지침 파일이 진행 중인 작업 상태까지 자동으로 전달해 주지는 않습니다. 공유될 수 있는 메모에는 인증 정보나 비공개 연락처를 넣지 않습니다.

### Claude Code, Cursor, Codex에서 프로젝트 규칙 공유하기

클라이언트를 바꿔도 유지할 팀 규칙은 Git으로 관리하는 저장소 지침 파일에 두는 편이 좋습니다. 다만 각 도구가 파일을 찾는 방식은 서로 다릅니다.

- `Codex`는 저장소 루트부터 현재 작업 디렉터리까지 `AGENTS.md`를 읽습니다. 같은 위치의 `AGENTS.override.md`가 우선하며, 하위 디렉터리 파일로 영역별 규칙을 둘 수 있습니다.
- `Cursor`는 프로젝트 루트와 하위 디렉터리의 `AGENTS.md`를 읽습니다. 파일 경로나 조건에 따라 적용하려면 `.cursor/rules/*.mdc`를 사용합니다.
- `Claude Code`는 프로젝트의 `CLAUDE.md`를 읽습니다. 공통 규칙을 가져오려면 `CLAUDE.md`에 `@AGENTS.md`를 적고, 경로별 규칙은 `.claude/rules/*.md`에 둡니다.

기본 파일 구조는 다음과 같습니다.

```text
AGENTS.md
CLAUDE.md
.cursor/rules/
.claude/rules/
```

프로젝트 `CLAUDE.md`의 첫 줄에 `@AGENTS.md`를 넣고, 그 아래에는 Claude Code 전용 내용만 추가합니다. Codex와 Cursor는 `AGENTS.md`를 직접 읽고, Claude Code는 import를 통해 공통 규칙을 불러옵니다. Cursor도 루트의 `CLAUDE.md`와 `AGENTS.md`를 읽으므로 공통 규칙을 두 파일에 반복해서 적지 말고, 현재 버전에서 실제로 적용된 지침을 확인하세요. Claude Code에서는 `/context`로 로드된 파일을 확인할 수 있고, Codex에는 어떤 지침 파일을 읽었는지 목록을 요청할 수 있습니다.

팀이 공유할 규칙은 저장소에 커밋해 두는 편이 안전합니다. 여러 저장소에서 쓸 개인 기본값은 도구별 사용자 설정에 둡니다. Codex는 `~/.codex/AGENTS.md`, Claude Code는 `~/.claude/CLAUDE.md`, Cursor는 Customize의 User Rules를 사용합니다. 세 설정은 서로 자동으로 공유되지 않습니다. Cursor User Rules는 계정과 함께 동기화되지만 Codex와 Claude의 홈 디렉터리 파일은 해당 환경에 저장됩니다. Claude Code의 auto memory도 로컬 머신에 저장되며 다른 컴퓨터나 클라우드 환경과 공유되지 않습니다. 진행 중인 작업 상태는 별도의 checkpoint에 기록하세요.

지침 파일은 모델의 행동을 안내합니다. 반드시 지켜야 하는 검사는 CI, hook, 도구의 권한 설정으로 강제해야 합니다. 자세한 내용은 공식 [Codex AGENTS.md 안내](https://developers.openai.com/codex/guides/agents-md), [Cursor의 Rules 모범 사례](https://cursor.com/blog/agent-best-practices), [Claude Code 메모리 안내](https://code.claude.com/docs/en/memory)를 참고하세요.

제 환경에서는 cokacremote가 이런 저장과 복구 중 일부를 자동화합니다. 연동되지 않은 다른 코딩 도구로 옮길 때도 위와 같은 메모를 직접 전달할 수 있습니다.

## 3. Deep recall: 과거 이유가 정말 필요할 때만

`project_context_recall`은 기본 경로가 아닙니다.

현재 정보만으로 부족할 때만 Serena를 한 MCP 세션으로 열어 semantic retrieval을 하고, claude-mem은 실제 corpus가 있을 때만 조회합니다.

현재 제 claude-mem corpus는 비어 있기 때문에 health check에서 자동으로 skip됩니다.

이게 중요한 이유는 **설치 여부가 아니라 실제 유효한 데이터가 있는지 검사하기 때문**입니다.

## 4. 가장 중요한 규칙: 과거 기억이 현재 코드를 이길 수 없다

<picture>
  <source media="(max-width: 600px)" srcset="authority-order-mobile.svg">
  <img src="authority-order.svg" alt="현재 코드와 Git을 가장 높은 권위로 두고 현재 문서 결정 Serena claude-mem 과거 대화 순으로 낮아지는 컨텍스트 권위 구조" width="1200" height="680" style="width:100%;height:auto;">
</picture>

제가 지금 사용하는 권위 순서는 다음과 같습니다.

```text
현재 실행 코드 / runtime / Git
        ↓
현재 source-of-truth / checkpoint / handoff
        ↓
확정된 결정과 아키텍처 계약
        ↓
Serena memory
        ↓
claude-mem historical memory
        ↓
오래된 채팅 기억
```

이 구조가 없으면 "메모리가 많다"가 오히려 위험할 수 있습니다.

3주 전 Serena 메모리에 적힌 구조와 오늘 Git의 실제 구현이 다르면 **오늘 Git이 이깁니다.**

## 5. contextHandle은 기억이 아니라 안전장치다

현재 cokacremote의 쓰기·쉘 실행 계열 도구는 bootstrap이 발급한 `contextHandle`을 요구하도록 설계했습니다.

이건 모델에게 더 많은 기억을 주기 위한 토큰이 아닙니다.

**"이 세션이 적어도 이 프로젝트의 현재 컨텍스트를 bootstrap한 뒤 변경 작업을 시작했는가?"**를 확인하는 continuity guard입니다.

branch나 HEAD가 바뀌거나, 오래 비활성 상태가 되거나, 서버가 재시작되면 handle은 다시 받아야 합니다.

다만 이 역시 sandbox는 아닙니다. 쉘 명령의 실제 효과를 분석해 막아주는 보안 격리 시스템과는 역할이 다릅니다.

## 실제 성능은 어땠나

한 차례 로컬 검증에서 fast bootstrap은 세 프로젝트에서 대략 **40~96ms 평균 범위**, rolling checkpoint는 약 **30ms**, 필요할 때 실행한 한 deep recall은 약 **2.1초**였습니다.

이 숫자를 일반적인 성능 보장으로 보지는 않습니다. 머신, 프로젝트 크기, 구현 변경에 따라 달라집니다.

제가 여기서 얻은 결론은 숫자 자체보다 **fast path와 deep path를 분리한 이유가 실제로 있었다**는 정도입니다.

그리고 더 중요한 점: 컨텍스트 주입을 늘렸다고 해서 전체 토큰/시간 비용이 자동으로 줄어드는 것은 아니었습니다. 한 비교에서는 오히려 비용 proxy와 시간이 나빠졌기 때문에 그 접근을 폐기했습니다.

## 아직 해결됐다고 과장하면 안 되는 부분

현재 구조에도 경계가 있습니다.

**웹 ChatGPT에서 MCP 도구를 전혀 호출하지 않고 끝난 대화는 cokacremote가 볼 수 없습니다.**

즉 서버가 전달받지 못한 채팅 내용을 마법처럼 수집하는 시스템은 아닙니다.

의미 있는 결정이 다음 세션에 남으려면 checkpoint가 실제로 호출되거나, 다른 지원되는 lifecycle 경로를 통해 저장돼야 합니다.

그래서 지금도 "완전 자동 기억"보다는 **검증 가능한 프로젝트 연속성**이라는 표현을 쓰는 편이 맞다고 봅니다.

## 지금은 각 도구를 이렇게 본다

| 도구 | 현재 역할 |
|---|---|
| Git / 현재 코드 | 구현 사실의 최우선 근거 |
| CURRENT / checkpoint / handoff | 현재 의도와 상태 |
| cokacremote bootstrap | 새 세션의 빠른 시작점 |
| cokacremote checkpoint | 중요한 의미 상태 저장 |
| Serena | 필요할 때 과거 프로젝트 맥락 검색 |
| claude-mem | corpus가 실제로 있을 때만 역사 검색 |
| Ponytail | YAGNI·reuse·최소 변경 같은 구현 정책 |
| 오래된 채팅 기억 | 가장 낮은 우선순위의 참고 |

이 구분을 하고 나서야 "도구를 많이 설치했다"가 아니라 **어떤 정보가 언제, 어떤 권한으로 다음 세션에 전달되는가**를 설계하게 됐습니다.

## 이 구조가 웹 ChatGPT와 특히 잘 맞는 이유

[웹 ChatGPT의 일상적인 텍스트 채팅 사용량과 Codex 사용량이 별도라는 점](/chatgpt-unlimited-text-vs-codex-limits/)도 이 구조를 만들면서 더 흥미롭게 느껴졌습니다.

브라우저의 일반 ChatGPT 채팅을 장기간 개발 컨트롤 플레인으로 쓰려면 단순히 메시지를 많이 보낼 수 있는 것보다 **세션을 갈아타도 프로젝트 의미가 이어지는가**가 훨씬 중요합니다.

제가 처음에는 Serena, Ponytail, claude-mem이라는 개별 도구에 그 문제를 맡기려 했다면, 지금은 **cokacremote가 lifecycle을 소유하고 개별 도구는 각자 잘하는 역할만 하게 하는 쪽**으로 바뀌었습니다.

## 개념과 도구를 확인한 1차 자료

이 글에서 말하는 `context window`, 세션 메모리, 프로젝트 메모리의 구분과 각 도구의 역할은 다음 1차 자료도 함께 확인했습니다.

- [OpenAI Cookbook — Short-Term Memory Management with Sessions](https://developers.openai.com/cookbook/examples/agents_sdk/session_memory): 세션 단위로 대화 이력을 유지·관리하는 방법과 context management 예시
- [Serena — official repository](https://github.com/oraios/serena): 코드베이스 semantic retrieval/editing과 project memory를 제공하는 MCP 기반 도구
- [claude-mem — official repository](https://github.com/thedotmack/claude-mem): 세션 사이의 관찰·요약을 저장하고 검색하는 persistent context 도구
- [Ponytail — official repository](https://github.com/DietrichGebert/ponytail): YAGNI → reuse → stdlib/native → minimum working code 순의 구현 정책. 이 글에서는 프로젝트 메모리로 분류하지 않습니다.

이 자료들이 **제 cokacremote 구조 자체를 정답이라고 보증하는 것은 아닙니다.** 위의 구현과 성능 수치는 제 로컬 환경에서 직접 검증한 부분이고, 링크는 개념과 개별 도구의 원래 역할을 확인하기 위한 자료입니다.

## 공개하지 않은 것

이 글에서는 개인적인 로컬 경로, 실제 인증정보, live MCP endpoint, OAuth key, 구체적인 사용자 데이터는 제외했습니다.

또 현재 구현의 전체 소스를 복붙하지 않았습니다. 핵심은 특정 파일을 그대로 따라 쓰는 것이 아니라 다음 설계 원칙입니다.

- 설치 여부와 실제 사용 여부를 분리해서 검사할 것
- 현재 코드가 과거 메모리보다 우선할 것
- fast bootstrap과 deep recall을 분리할 것
- 중요한 결정은 세션 끝이 아니라 발생 시점에 저장할 것
- 컨텍스트를 많이 넣는 것과 비용을 줄이는 것을 같은 목표로 착각하지 말 것

세부 구현 중 궁금한 부분이 있으면 댓글에 남겨 주세요. 공개 가능한 범위에서 bootstrap/checkpoint schema, journal 구조, contextHandle gate, Serena/claude-mem 연동 방식 중 필요한 부분을 따로 정리할 수 있습니다.
