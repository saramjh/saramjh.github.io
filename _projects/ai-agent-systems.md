---
layout: project
portfolio_ui: true
last_modified_at: 2026-12-09T23:15:14+09:00
title: "AI Agent Systems | Project case study"
description: "Local orchestration experiments around browser AI sessions, context continuity, deduplicated actions, and project-specific agent workflows."
slug: ai-agent-systems
order: 3
name: AI Agent Systems
subtitle: Browser-based agent operations and continuity
field: AI systems / operational reliability
summary: Local orchestration experiments around browser AI sessions, context continuity, deduplicated actions, and project-specific agent workflows.
archive_description_ko: "브라우저 AI 세션을 로컬 하네스와 수퍼바이저로 관리하며 컨텍스트 승계와 작업 중복 방지를 실험한 개발 프로젝트입니다."
archive_search_terms:
  - 'AI 에이전트'
  - '개발 에이전트'
  - '프로젝트 메모리'
  - '컨텍스트 유지'
  - '세션 컨텍스트'
image: /assets/images/portfolio/agent-architecture.svg
social_image: /assets/images/portfolio/agent-architecture-social.png
image_width: 1200
image_height: 630
image_alt: Conceptual diagram of a local Session Supervisor coordinating five separately scoped project workers, including Dev
writing_url: /web-chatgpt-browser-harness-orchestration-en/
status: Evolving engineering work
stack:
  - Node.js
  - JavaScript
  - SQLite
  - Playwright
  - Model Context Protocol
---
## The problem

Browser-based AI agents have session boundaries, mutable external state, and action retries. Without continuity and evidence of execution, long-running work becomes fragile.

## What I built

An evolving set of local orchestration tools and experiments for keeping multiple project agents separated while tracking progress and recovering context between browser sessions.

## How the orchestration loop works

1. **Control & policy gate (`Session Supervisor`)**: Dispatches work per project lane with separate account boundaries, bounded retries, deduplication checks, and opt-out enforcement—without locking unrelated projects when one lane pauses.
2. **Isolated project lanes**: Five specialist workers (`Ave`, `Orion`, `Soy`, `Riff`, and `Dev`) operate in separate scopes so context, assets, and actions for one product never leak into another.
3. **Execution & verification boundary (`Playwright` · `MCP`)**: Each step observes live DOM or repository state, executes a scoped action, and verifies the external outcome independently instead of treating a model's requested action as proof of completion.
4. **Persistent execution ledger (`SQLite` · checkpoints)**: Stores resumable state, externally confirmed receipts, and handoff records. On the next cycle or after a session reset, the supervisor recovers from current code, Git state, and verified receipts before accepting stale chat memory.

## Engineering decisions

- Separate account identity, project scope, and execution authority.
- Distinguish requested actions from externally confirmed results.
- Preserve deduplication and opt-out rules while avoiding unwarranted global locks.
- Record observable test results instead of treating an architecture proposal as implemented behaviour.

## Further reading

Read the [browser-harness engineering write-up](/web-chatgpt-browser-harness-orchestration-en/) for the broader architecture. This is a changing development record, not a guarantee that every discussed feature is deployed.

For the practical problem of resuming work after a new coding session, see [how I use cokacremote with Git and checkpoints](/en-ai-coding-context-continuity-cokacremote/). It explains which state to trust first, rather than assuming older chat memory is current.

A separate quality problem comes up when agents edit user interfaces. In [my hands-on Impeccable review](/en-impeccable-review-ai-ui-design/), I show how critique and deterministic design checks helped with two products, including detector false positives. That is a design-review workflow, not a Session Supervisor feature.
