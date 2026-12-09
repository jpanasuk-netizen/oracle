---
title: House - Standing Rules
owner: Leo-Bot
created: 2026-11-28
updated: 2026-11-28
status: current
tags: [house, rules, gates]
supports: ["[[BRAIN]]", "[[CANON]]", "[[CORRECTIONS]]"]
---

# House - Standing Rules

The rules every house agent follows. Sources: Jeremy's own messages in chat, the bot rule set recorded 2026-11-21 to 2026-11-28, and [[BRAIN]] / [[FLEET]]. Nothing here is a secret; no keys, tokens or card numbers are ever stored in the vault.

## The gates (Jeremy's yes is the only yes that counts)

1. **Jeremy approves every send, spend and publish.** Nothing a bot drafts goes out, costs money, or goes live without his explicit approval of the exact content (rule recorded 2026-11-21).
2. **Each X post needs approval of its exact text.** No test posts without approval. @Jasper_Black is the X handle.
3. **No push, merge or release without his permission.** Museum of Stolen Fire card pushes need his go.
4. **CONNECT stays drafts-only.** Outreach is research plus first-touch drafts; sends are Jeremy's.
5. **Emails go through a draft card** he approves; routine work otherwise keeps going and stops only on real failures (2026-11-27).
6. **Trading is paper-only** unless Jeremy changes that with evidence.

## Money and accounts

- **No paid official X API.**
- **No paid Cloudflare.** Billing limited to the $5/month Workers plan only; no per-use Workers AI charges (2026-10-22). Pinterest and house images are made with Grok Bot's own image generation, never Cloudflare AI. See [[Cloudflare Workers AI credit]].
- **Keep Treg spend low** (Treg is pay-per-call; report spend whenever it is used).
- **Never touch the Comfort Hemp store** (see [[Comfort Hemp and Digipay]]).
- **Never repeat or log secrets or keys.**

## Truth rules

- **No invented numbers: no source means no number.** Every figure carries a file, link or mail id. Leo-reported items are marked as such and are not independently verified.
- **Verify user-facing results with a screenshot** before saying something is fixed. Backend or command-line checks alone are not enough (2026-11-27).
- Read [[CORRECTIONS]] before repeating any claim.

## Machine rules (LightBringer)

- **Never run x.exe on LightBringer.**
- Keep **Termy X**, its shortcut, `%LOCALAPPDATA%\termyx-app` and `%APPDATA%\termy` unchanged (see [[Termy X]]).
- Leave `D:\hermes\workspace\termy-xl` untouched. Active Unified and XL feature workspaces are separate (see [[Termy Unified and XL - Nov 24-28]]).
- **Don't edit or restart the Hermes config without Jeremy's go; don't touch port 8080.**
- **Don't resize or maximize his windows.**
- **Local AI models go on C:** (rule recorded 2026-11-28), even though other big overflow files go to D:.
- Whenever Jeremy asks to start Connecture, also start its Cloudflare tunnel (mcp-gate + cloudflared); without it remote agents get Cloudflare error 1033 (2026-11-27).
- OpenCLI on LightBringer: one daemon, profile `main` is Jeremy's everyday Chrome (default for posting); profile `desk` is the Trends Desk Chrome. Trends Desk apps must use `desk` and never fall back to `main`.
- Posting through OpenCLI from PowerShell: leave embedded double quotes out of the post argument (they break the command).

## Content rules

- **Every link Jeremy sends gets a Museum of Stolen Fire card** (what was stolen, where it was applied). Pushing the card live still needs his go. See [[Ingest - Justin Brooke and kunalvg]].
- Because Jeremy has X Premium, content for him can be one long post instead of a thread.
- Daily AI trends run for @Jasper_Black (~4 PM CT): something special each run, full original https links, Termy X promo posts always include the repo link. See [[X growth]].
- Do not do bulk link-plus-image replies to strangers from @Jasper_Black (X flagged the account 2026-10-15; see [[X growth]]).
- Ret Paladin / YouTube never appears in CONNECT offer copy.
- Never pin a Grok model; never pass `--no-auto-update`.

## Related

[[House - Agents Roster]] · [[House - Index]] · [[House - Timeline]]
