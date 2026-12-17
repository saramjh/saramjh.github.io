---
title: "Control Your Windows PC from Gemini: cokacremote MCP Connector Setup"
description: "How to connect a custom MCP server to Gemini Web and control your Windows PC remotely: download cokacremote Desktop, copy the MCP URL, add it as a custom connector, approve OAuth, and fix 401 errors."
date: 2026-12-17
tags: ["Gemini", "MCP", "cokacremote", "Windows", "AI Agents"]
permalink: /cokacremote-gemini-connector-en/
layout: default
lang: en
alternate_lang: ko
alternate_url: /cokacremote-gemini-connector-ko/
image: /assets/img/cokacremote-gemini/steps.png
image_width: 1200
image_height: 630
seo:
  title: "Gemini Custom MCP Connector Setup — Control Your Windows PC with cokacremote"
  description: "Add a custom MCP server to Gemini via Connectors > + Custom, paste the cokacremote MCP URL, approve OAuth, verify read-only. Download and 401 fixes included."
  keywords: ["cokacremote Gemini", "how to add custom MCP connector to Gemini", "Gemini MCP server setup", "control Windows PC from Gemini", "Gemini connector 401"]
---

> **한국어:** [웹 Gemini에 cokacremote Desktop 커넥터 연결하기](/cokacremote-gemini-connector-ko/)

**Short answer:** cokacremote Desktop exposes your Windows PC as a remote MCP server. In Gemini Web, open **Connectors**, choose **+ Custom**, paste the cokacremote MCP URL, then approve the OAuth screen and enter the cokacremote auth key. After that, mention the connector with **@** in chat and start with a read-only request.

<figure>
  <img src="/assets/img/cokacremote-gemini/steps.png" alt="Five steps to connect cokacremote Desktop to Gemini Web" width="1200" height="630" loading="lazy" style="width:100%;height:auto;">
  <figcaption>Figure 1. The whole flow in five steps.</figcaption>
</figure>

## Download cokacremote Desktop first

Download page: **[cokacremote Desktop Manager downloads](/cokacremote-desktop/)**

- **Windows 10/11 (stable v0.3.0):** on the download page, choose **Windows downloads**, download the ZIP, extract all files, then review and run the top-level `INSTALL.cmd`. Windows SmartScreen may ask you to review the unsigned installer.
- **Mac Apple Silicon (preview v0.4.0-rc.2):** choose **Mac preview downloads**. The prebuilt DMG/ZIP is not Apple-notarized, so macOS may block launch; the source-install package needs Node.js, Rust, and Xcode Command Line Tools. Never disable Gatekeeper globally.
- The desktop manager does not bundle the upstream MCP server. If you do not have it yet, get it from the [kstost/cokacremote GitHub repository](https://github.com/kstost/cokacremote) and follow its README, then use the manager to check the server, tunnel, and OAuth state.

## Before you start

- A Windows PC with **cokacremote Desktop** installed and running. Keep it running while you use the connector; if the app or tunnel stops, Gemini cannot reach the PC.
- A Google account where Gemini **custom apps/connectors** are available. Menu names and eligibility vary by account, region, and language. Custom connectors are added in **Gemini Web** first, then become available in the mobile app.
- The **MCP URL** and **auth key** shown by cokacremote Desktop. Treat both as secrets. A tunnel URL such as `https://…trycloudflare.com/mcp` can change when the tunnel restarts, so copy the current one each time you reconnect.

> **Security warning:** approving this connector can give Gemini the ability to run commands and change files on your PC, depending on the tools cokacremote exposes. Only connect your own server, never share the MCP URL or auth key publicly, and test with read-only requests first.

## Step 1. Start cokacremote Desktop and copy the MCP URL

1. Launch **cokacremote Desktop** on the Windows PC.
2. Wait until the tunnel is connected.
3. Copy the **MCP URL**. It should end with `/mcp`, for example `https://your-tunnel.trycloudflare.com/mcp`.
4. Keep the **auth key** ready. You will enter it on the cokacremote approval page, not in Gemini chat.

## Step 2. Add it in Gemini Web

1. On a computer, open [gemini.google.com/customize/connectors](https://gemini.google.com/customize/connectors).
2. Click **+ Custom**. On some accounts the same entry is under **Settings > Connected Apps > Custom apps > Add a custom app**, or **Settings > Personal Intelligence > Connected Apps**.
3. Paste the cokacremote MCP URL into **MCP Server URL**.
4. Click **Next** or **Connect**.

<figure>
  <img src="/assets/img/cokacremote-gemini/connect-dialog.png" alt="Diagram of the Gemini custom MCP connector dialog with an MCP Server URL field, risk checkbox, and Connect button" width="1200" height="630" loading="lazy" style="width:100%;height:auto;">
  <figcaption>Figure 2. Diagram of the connect dialog. Exact menu names vary by account.</figcaption>
</figure>

## Step 3. Approve Google linking and cokacremote OAuth

1. Tick **I understand and accept the security and privacy risks** if Gemini shows that checkbox, then click **Connect**.
2. On Google's account-linking screen, review what is being linked and choose **Agree and continue** / **Accept and continue**.
3. The cokacremote approval page opens. Enter the **auth key** from cokacremote Desktop and approve. This is the step that proves the PC is yours.
4. If Gemini reopens the **Connect this MCP server** dialog after sign-in with the risk checkbox empty, tick it and click **Connect** a second time. This is a known quirk of the custom connector flow.

You do not need a client ID or client secret for cokacremote: it supports OAuth dynamic client registration, so Gemini registers itself automatically.

## Step 4. Verify with a read-only test

In a new Gemini chat, type **@** and select the cokacremote connector, then ask something harmless first:

```text
@cokacremote List the files in my Documents folder. Do not change anything.
```

```text
@cokacremote Show the current working directory and free disk space. Read-only only.
```

If Gemini returns real results from the PC, the connector works. Only then move on to tasks that write files or run commands, and review each approval prompt before accepting.

## How to use it day to day

- Mention the connector explicitly with **@** when you want Gemini to use the PC instead of answering from general knowledge.
- State the folder, the exact task, and what must not be changed. Example: `@cokacremote In C:\DEV\my-project, run the test suite and summarize failures. Do not edit files.`
- Keep cokacremote Desktop and the tunnel running. If requests suddenly fail, check the app first, then check whether the tunnel URL changed. A changed URL means removing the old custom connector in Gemini and adding the new URL again.
- Disconnect the connector in Gemini settings when you no longer need it, and rotate the auth key if it was ever shared.

## Gemini custom connector not working? (401, no + Custom)

- **No + Custom option:** custom apps are account-dependent. Try Gemini Web on a computer with a personal Google account, and check both **Customize > Connectors** and **Settings > Connected Apps**. If the option is absent, your account does not have the feature yet.
- **401 / unauthorized after connecting:** the OAuth approval did not finish. Reconnect and complete the cokacremote auth-key page; do not paste the auth key into chat.
- **Connector connects but tools fail:** the tunnel may have restarted with a new URL, or cokacremote Desktop may have closed. Restart the app, copy the current MCP URL, and re-add the connector if the URL changed.
- **Dialog loops back to the risk checkbox:** tick the checkbox and click **Connect** again; this second confirmation is sometimes required after sign-in.
