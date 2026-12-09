# Termy XL

Jeremy Panasuk's separate Rust/GPU Trends Desk. It is not a rename of [[Termy X]]. Install: `%LOCALAPPDATA%\Termy XL`. Data: `%APPDATA%\Termy XL`. It has its own Desktop and Start Menu shortcuts. Never rename or repoint the Termy X shortcut.

## Goal

A standalone Trends Desk that can snap beside Termy X: real search, model settings Jeremy can verify, and an editable Draft-take box that posts only what he approves.

## Current status (2026-11-24, America/Chicago)

- [PR #2](https://github.com/jpanasuk-netizen/termy-x/pull/2) (**Add a Rust Trends Desk window for Termy X**) was **merged to `main` on 2026-11-22 at 3:37 PM CT**. Merge commit: `c882f50b3276402807274f17f2c81f9a53e6b492`. Merged by jpanasuk-netizen. Head at merge: `136d23f942015cd69873aeeaa70bdf3c308deeec`. That merge followed Jeremy's "ok push it" and then "merge everything and push to prod" the same afternoon. A prod reinstall from `main` was part of that go.
- [PR #6](https://github.com/jpanasuk-netizen/termy-x/pull/6) (**Open Draft take inside the gold card**) is still **open** and unmerged as of this write (`mergeable_state`: unstable). It may overlap work already on `main` from PR #2. Do not merge it without checking that overlap.
- Ctrl+Enter still posts in the pink box; Jeremy has not said whether that shortcut should stay or go.
- Features 1–3 from [[Termy X Ultimate Plan]] (Content Map, Viral Vault, Hook check) were not started.

## Decisions / product rules (as of 2026-11-22)

- Slim XL dock tab snaps beside Termy X.
- Search returns real newest-first tweets with @handle, time, and link, plus a Newest/Top toggle (OpenCLI vs Treg labeled).
- Refresh searches the current column term only.
- One Model settings section with provider, model, and Verify (green check or exact error).
- Draft take opens a fully editable pink box on the card that wraps lines when full, with Funny / Smart / Spicy carousel variants.
- Hermes / Command Code (previously recorded as Hermes / Vyce glm-5.3-flash) first, with labeled fallbacks; no silent Treg fallback. As of 2026-11-22 Jeremy said VyceAPI no longer exists and Hermes is Command Code only — see [[Offline AI and Hermes]].
- Termy X, its shortcut, and `%APPDATA%\termy` stay untouched by XL work.

## Timeline

- **2026-11-11.** Trends Desk add-on reference staged at `/workspace/trends-desk-addon-reference-2026-11-11/` on Leo-Bot's box. PR #2 opened ~12:30 PM CT.
- PR #2 early head `c19e048`: Termy XL as a standalone Trends Desk plus add-on entry; Termy X unchanged. Built and installed on LightBringer; **39 tests passed**; window running; OpenCLI read-only connected; Termy X untouched.
- **Super Termy XL** commit `1f68d99` built and installed on LightBringer at 3:23 PM CT (PID 29408); requested features in; Termy X untouched; awaiting Jeremy's visual check. `[hub]` recorded the Nov 11 install of `1f68d99` and a Nov 12 running build at `18eae7e`, then still unmerged.
- **2026-11-13.** Jeremy handed Termy XL work to Hermes (then using Vyce glm-5.3-flash). Handover notes with five open fixes (Treg search, one Model settings section, newest-first real tweets, stale Refresh term, black-box video crash) are at `D:\hermes\workspace\HANDOVER-2026-11-13.md`. At that handoff, PR #2 head was `ee0277f` (chrome.rs split only).
- **2026-11-22, afternoon.** Pink box was "a cluster fuck": lines did not wrap when the box was full; after Draft take the box was not properly editable; there was no bright cyan Post button inside the pink area. Fix installed 2:51 PM CT, tests passed:
  - Text wraps at the box edge; the box grows taller to fit.
  - After Draft take, the text is normal editable text (click, select, highlight, delete, arrow keys). A late-arriving take does not overwrite what has been typed.
  - Bright cyan Post button at the bottom-right inside the pink box posts exactly what's in the box as the reply; shows Posting… then Posted ✓ with the link; stays greyed out after a post so nothing goes out twice.
  - Old Post button under the column removed; other controls made smaller and quieter.
  - Committed on LightBringer only at first; then pushed to PR #2 after "ok push it." That push also carried earlier local fixes from Nov 13–15, because the branch had last been at `18eae7e`. Push head recorded then: `b1b1ece0`. Termy X was not touched.
  - After "merge everything and push to prod," **PR #2 merged to `main` at 3:37 PM CT** (details above).

## Links

- PR #2 (merged): https://github.com/jpanasuk-netizen/termy-x/pull/2
- Merge commit: https://github.com/jpanasuk-netizen/termy-x/commit/c882f50b3276402807274f17f2c81f9a53e6b492
- PR #6 (still open): https://github.com/jpanasuk-netizen/termy-x/pull/6
- Parent product: [[Termy X]]

## Open items

- Jeremy's visual check of wrap, edit, and the cyan Post button, if he has not already done it on the prod install.
- Decision: keep or drop Ctrl+Enter as a post shortcut.
- Review [PR #6](https://github.com/jpanasuk-netizen/termy-x/pull/6) for overlap with merged PR #2 before any merge.
- Viral Vault on the Trends Desk is planned in [[Termy X Ultimate Plan]] and is not built.
