# Oracle — Open AI Agent House Brain

![Oracle — an oracle statue whose head dissolves into a constellation of light](assets/oracle-hero.jpg)

> **Open this folder directly in [Obsidian](https://obsidian.md)** (`Open folder as vault → oracle`).
>
> Public, sanitized mirror of Jeremy Panasuk's (`@Jasper_Black`) local-first multi-agent operating brain — stripped of all API keys, OAuth secrets, browser profiles, lead lists, captured page dumps, private financial ledgers, and personal PII so anyone can study and fork the system.

**Release:** 2026-12-08 · 1,281 files · one clean commit, no earlier history.  
Privacy rebuild: personal identity data and third-party contact lists removed.

## Start Here (Read Order)
1. [[00-Shared/BRAIN/BRAIN]] — Gates, read order, and where house truth lives
2. [[00-Shared/BRAIN/CANON]] — Architecture, doctrine, local RTX 4070 lab, public channels
3. [[00-Shared/BRAIN/FLEET]] — One-job agent roster (`Owns` / `Never` boundaries)
4. [[00-Shared/BRAIN/SPECIALISTS]] — The 24 specialist briefs and which of them map to a live seat
5. [[00-Shared/BRAIN/CORRECTIONS]] — Kill-list of dead/false claims (prevents agents repeating hallucinations)
6. [[00-Shared/BRAIN/MOTION_WITH_RECEIPTS]] — Bounded experimentation + red/amber/green gates
7. [[00-Shared/BRAIN/RUNBOOK]] — Append-only bot bus + vault-loop review workflow
8. [[00-Shared/BRAIN/HEALTH]] — Generated status page: what is real, stale, or broken
9. [[00-Shared/MEMCORE]] — Append-only shared fact ledger
10. [[00-Shared/SHORTHAND_PROTOCOL_PUBLIC]] — 24-hour bookmark-to-system filter

## Playbooks, Indexes & Logs
- [[INDEX]] — Vault map
- [[Leo-Bot Updates/House - Index]] — House changelog, standing rules, timeline, and agent roster
- [[KARPATHY-FLOW/README]] — Second-brain capture/distill/publish memory pipeline (`raw → wiki → ctx → mem → output`)
- [[10-Fleet/LESSON_LOOP]] — Two-loop self-improvement protocol (`lessons/`)
- [[40-Content/20-rules-playbook/POST_COPY]] — 20 AI Agent House Rules playbook & carousel slides
- [[10-Fleet/BrandVoice]] — Evidence-first writing style guide

## What Runs Out Of The Box
These are plain scripts, no service credentials needed:

- `90-Archive/nightly_reason.py` — the nightly insight pass. Tries the primary model, then a local one-shot, and **fails closed**: it exits 2 and writes a record under `_failed` rather than inventing a digest.
- `10-Fleet/health/brain_health.py` — regenerates `00-Shared/BRAIN/HEALTH.md` from the files that actually exist.
- `10-Fleet/vault-loop/lint-corrections.py` — stamps correction notes onto docs whose claims are on the kill-list. Dry-run by default; `--apply` writes.

## What Was Stripped From Public Release
- All API keys, OAuth secrets, Gmail/SMTP passwords, `.env` files, Obsidian Local REST API keys/private keys, and Chrome cookie/login profiles
- Captured third-party page dumps that carry session tokens (`40-Content/THEECOMDADDY_GOOGLE_COMMERCE`), and `40-Content/send_gfm_oauth.py`, which had a client secret hardcoded
- Raw session transcripts (`_digest_scratch`), failed nightly records (`VAULT_INSIGHTS_FAILED`), job-hunt files (`20-Hunt`), personal finance ledgers (`70-Finance`), and third-party outreach contact/lead lists (`40-Content/gfm-outreach`, `40-Lab/lead-engine`, local business demos)
- Personal identifiers (DOB, personal phone number, family/private emails, account numbers, health notes)
- **Third-party contact data: every lead list, BCC wave, pitch queue and cold-outreach target file.** These are deleted from the tree, not redacted
- Addresses, home town, health and hardship lines, and any name attached to them

The privacy pass is a scan, not a promise. It looks for phone numbers, dates of birth,
personal and family emails, home town, health and money-hardship lines, and other
people's contact data. A file that exists only to hold those (a lead CSV, a BCC wave,
a pitch queue) is removed. A file that needs to stay is scrubbed, and the scrub leaves
visible placeholders so a reader can see what was taken out.
- Heavy local binaries, cloned external repos (`codebase-memory-mcp`, `OpenMontage`, `agency-agents`, `Agent-Reach`, `last30days-skill`, `DarkForest-Hunter-*`), and `.mp4` video renders

The sweep that produced this release is a secret-pattern scan (private keys, provider key shapes, JWTs, bearer tokens, assigned password/secret pairs) plus a filename check; both were clean on the tree shipped here.

## Fork It
Everything is Markdown, Python and static assets. Clone, open in Obsidian, read `BRAIN.md` first. The fleet roster names jobs and boundaries, not people; adapt the seats to your own house.
