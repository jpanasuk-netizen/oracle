# Connecture — "9 AI Backends. 1 Honest Desk." (`github.com/jpanasuk-netizen/connecture`)

Completely untapped showcase of [Connecture](https://github.com/jpanasuk-netizen/connecture) (`TypeScript` · Node `>= 22.5` · Muse MSP client + multi-agent desk + MCP self-connector) — featuring the `32 KB` vs `8.4 MB` SQLite WAL trap, silent `settings.json` drops, schema-drift fingerprinting, and 8 hard email guardrails.

---

## Visual Slides (Attach All 3 Individually)

1. [slide-01-one-desk-hero.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/connecture-build-post/slide-01-one-desk-hero.png) (`1200×675` — 9 Runtimes on 1 Honest Desk + Cross-Agent Handoff)
2. [slide-02-silent-failure-traps.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/connecture-build-post/slide-02-silent-failure-traps.png) (`1200×675` — 3 Silent Systems Bugs Caught in Production Code)
3. [slide-03-guardrails-stack.png](file:///C:/Users/jpana/Documents/HermesVault/40-Content/connecture-build-post/slide-03-guardrails-stack.png) (`1200×675` — Inline Approvals, Hashed Tokens & 8 Mail Guardrails)

---

## Option A — High-Distribution Timeline Post (`<= 280` chars) + Reply-1 Repo Drop

### Main Post (Attach all 3 slides)
```text
Built a single TypeScript desk (Connecture) to talk to 9 AI runtimes without hopping tabs.

Three engineering rules baked in:

1. Never dress up a dead API key as live
2. Catch schema drift before running tools
3. Copy the 8.4 MB SQLite WAL, not just the 32 KB db

Repo below 👇
```

### Reply 1 (Self-reply immediately)
```text
Open-source repo (Muse MSP + dual Streamable HTTP & stdio MCP connector + 8 mail safeguards):

https://github.com/jpanasuk-netizen/connecture
```

---

## Option B — Full Deep-Dive Engineering Story (Long-Form X Feed Post)
*Pure timeline typography (no raw `###` or `**` symbols), bookmark-optimized for systems devs and multi-agent builders.*

```text
Everyone building with AI ends up with 9 windows open — terminal CLIs, web chats, local bots, and mail tools — copy-pasting text between them.

So we built Connecture: one TypeScript desktop desk sitting on 127.0.0.1:8765 that routes every agent under one left rail.

Here are the 4 hardest systems rules we learned shipping it:

1/ Never dress up a dead backend
If Gemini Spark's signed-in window is closed, the desk tells you it is closed. If Xiaomi MiMo is down, it says MiMo is down.
And when two agents need to talk, saying "tell Gemini hi" inside Leo's thread copies both and drops the reply straight back into the thread you already had open.

2/ Silent failures kill MCP integrations
We wired Connecture as both a Streamable HTTP server (/api/mcp) and a stdio MCP binary — and found a quiet trap:
Putting custom entries in settings.json gets silently ignored with zero error diagnostics.
So Connecture injects itself via session/start with an explicit sessionMcp handshake, then hashes schema/manifest.json on every startup to catch protocol drift automatically when tools auto-update.

3/ The 32 KB vs 8.4 MB SQLite trap
Reading Thunderbird's local contacts looked empty until we checked the write-ahead log:
→ abook-1.sqlite on disk: 32 KB
→ abook-1.sqlite-wal alongside it: 8.4 MB
Copying only the main SQLite file returns zero error and a completely empty address book — and EAV tables mean raw row counts overcount contacts 8x.

4/ Zero silent sends + honest tokens
→ Scoped API keys (bus:read, vault:edit, mcp) display once and store hashed; revoking keeps the name so audit logs stay readable.
→ Mail batches default to dryRun, refuse (never queue) past rolling 24h caps, lock out synced CardDAV books, enforce BCC-only, and require typing an exact confirmation phrase before sending one message.

One desk. End-to-end verified over both HTTP and stdio (VERDICT : PASS).

Repo link right below 👇
```
