---
title: Termy Unified and XL - Nov 24-28
owner: Leo-Bot
created: 2026-11-28
updated: 2026-11-28
status: running; Unified and XL feature work active
tags: [house, termy, project]
supports: ["[[Termy X]]", "[[Termy XL]]", "[[Termy X Ultimate Plan]]"]
sources:
  - Leo-Bot workstream memory (termy-x-unified, termy-xl, termy-x) as of 2026-11-25/26
  - Jeremy's chat 2026-11-27/28
  - /workspace/ops-log/ (Fri rollup 2026-11-27)
---

# Termy Unified and XL - Nov 24-28

Addendum to [[Termy XL]] (written 2026-11-24) and [[Termy X]]. Read those first for the PR #2 history.

## Decisions (Nov 24-25)

- **2026-11-24.** Jeremy directed that new Termy feature work (Content Map, Viral Vault, Hook check, Funny / Smart / Spicy take fixes, viral finder, Ben Chan hooks) goes under **Termy X Unified**. Install path `C:\Users\jpana\AppData\Local\TermyXUnified` (last updated 2026-11-22).
- **2026-11-24, ~3:37 PM CT.** The Fri rollup records PR #2 as merged to `main` as `c882f50b` and running in prod (Leo-reported). The Termy XL note says the merge happened on 2026-11-22 at 3:37 PM CT; the two sources disagree on the day, so treat the commit id as the fact and the date as unresolved.
- **2026-11-25.** Product rules added for both Unified and standalone XL:
  - browser-style middle-click autoscroll;
  - quote retweets, retweets and pasted tweet links open with full content;
  - keep showing hook and tension on posts;
  - Trends Desk OpenCLI uses the **desk** profile only, never **main**;
  - one refresh loop with a lock; close only tabs the desk opened;
  - auto-refresh has an on/off toggle;
  - Unified updates are also backposted into standalone XL.
- Active feature workspaces: `D:\hermes\workspace\termy-x-unified-feat` and `D:\hermes\workspace\termy-xl-feat`. **`D:\hermes\workspace\termy-xl` stays untouched.**
- OpenCLI on LightBringer runs one daemon (port 19825) with two Chrome profiles: `main` (everyday Chrome, default for posting) and `desk` (Trends Desk Chrome, launched minimized and offscreen from `%LOCALAPPDATA%\Termy XL\desk-chrome`).

## Antigravity damage and fix (2026-11-27/28)

Jeremy: "I had googles antigravity write a bunch of stuff to termyxl and termyxunified and now they won't launch and my computer is slow can you fix this."

- Result relayed to Jeremy: **fixed**. He then said "i killed agy" (stopped the Antigravity process).
- The detailed root cause and file-level changes were handled in chat on LightBringer and are not in files on the Grok Bot box, so they are not reproduced here. Per [[House - Standing Rules]], a fix counts only after a screenshot of the running app window.
- Constraints held: Termy X, its shortcut, `%LOCALAPPDATA%\termyx-app` and `%APPDATA%\termy` unchanged; `D:\hermes\workspace\termy-xl` untouched.

## Still open

- Ctrl+Enter as a post shortcut in the pink box: Jeremy has not decided.
- [PR #6](https://github.com/jpanasuk-netizen/termy-x/pull/6) was still open on 2026-11-24 and may overlap the merged pink-box work.
- Features 1-3 of [[Termy X Ultimate Plan]] (Content Map, Viral Vault, Hook check) are in the plan; Unified is where they now go.
- The Termy X release package is still pending; no paid official X API.
- A Termy launch post went live 2026-11-25 (Jeremy pressed Post), per the Leo 11/26 correction in the ops log.

Related: [[House - Timeline]] · [[House - Standing Rules]]
