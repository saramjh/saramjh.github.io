---
title: "Share MEMO via URL easily"
description: "A browser-based memo tool that puts Base64-encoded notes into shareable URLs. Base64 encoding does not protect sensitive information."
date: 2024-09-03
tags: ["Memo", "Note", "Share", "Util", "via URL"]
permalink: /memo-via-url/
layout: default
lang: en
image: /memo-via-url/memoViaURL.JPG
legacy_asset_url: /posts/memo-via-url/
---

This browser-based memo editor puts text into a shareable URL using Base64. Base64 is encoding, not encryption or password protection. Anyone with the link can decode the memo.

### Share MEMO via URL easily

<img src="memoViaURL.JPG" alt="MEMO via URL">

#### Needs

- Who wants to share an ordinary memo through a link.
- Who wants to read the same non-confidential note from another browser.
- Who understands that the link contains the memo text in a reversible encoding.

#### Usage

1. type text in Memo field.
2. push a button for share left side one on the bottom.
3. You can paste the memo Link onto anywhere by **Window** <kbd>Ctrl</kbd> + <kbd>V</kbd> / **Mac** <kbd>Cmd</kbd> + <kbd>V</kbd>

#### Known sharing-link issue (checked December 3, 2026)

The published URLmemo app can fail to open a shared link when the Base64 value in `data=` contains a literal `+`. The current URL reader changes `+` to a space, so it cannot decode the memo. To open an affected link, replace each `+` **within the `data=` value** with `%2B` and open the link again. For example, `?data=6rC+` becomes `?data=6rC%2B`. The app fix passed local tests but has not been deployed.

#### Features

- Create and save notes
- Base64-encode notes and embed them in URLs
- Copy a shareable URL
- Decode notes from a URL or a previously saved local browser copy
- Provide user feedback via a modal window

#### Privacy and storage

Do not put passwords or sensitive personal information in these links. The published app code saves a Base64-encoded copy in the browser's `localStorage` as you type. The Share button copies a URL containing the encoded text in its `data=` query parameter. Anyone who receives that URL can reverse the encoding; the link may also be retained in browser history or other systems that handle full URLs. Do not assume the URL is private or confidential.

Reset clears the local browser copy, but it cannot revoke links already shared.

#### Technology Stack

- HTML
- CSS
- JavaScript

#### Links

- [Share MEMO via URL](https://saramjh.github.io/URLmemo)
- [Github Repository: Share MEMO via URL](https://github.com/saramjh/URLmemo)
