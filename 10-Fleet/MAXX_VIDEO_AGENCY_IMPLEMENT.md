# MAXX Video Agency — Implementation (BIZDEV build)

**Source:** MAX (@maxxmalist) tweet 2097352345273139604 (content-automation lane) + quoted article 2095229312278413312 (AI video agency pipeline). Full article text in hand.
**Status:** DRAFT-ONLY. No sends, no spend, no posts without Jeremy yes. No Whop purchase/engagement with author's `ai-ads-mastery`.
**House mapping:** Claude-Code steps → Hermes/hermes-bot implement (Grok dead till 9/11). Video/clipping execution → thetubebot. Offers → Q Streaming + Whop lanes. Email → Shields pilot gates only. Skills available: `faceless-video-engine`, `ad-creative-pipeline`.
**Evidence rule:** income / blue-ocean claims UNVERIFIED. Everything below is drafts + specs until pilot data exists.

---

## 1) CONTENT-AUTOMATION LANE (from tweet 2097352345273139604)

MAX's core loop: manual workflow-with-links doc → implementation agent (Claude Code + browser control) → per-style workflows → watch-first-then-background → MCP/templates → gpt-image-2 first-frames → self-check scenes → omni-refusal script fix → cut+stitch.

### 1A. Workflow-doc template (the input artifact)

Each style gets ONE `WORKFLOW_<style>.md`. This is what the build agent consumes. Template:

```md
# WORKFLOW_<style> — v1
## 1. Reference links (3-8)
- <url> — what to copy: pacing / captions / transitions / sound
## 2. Style spec
- aspect, duration, hook window (s), caption style, b-roll ratio, music energy
## 3. Step-by-step build (numbered, tool-agnostic)
1. ...
## 4. First-frame rule (gpt-image-2 prompt pattern + seed policy)
## 5. Scene self-check (what "good" looks like per scene)
## 6. Refusal / fail policy (what to do when model refuses or output is off-spec)
## 7. Cut + stitch (assembly order, caption burn-in, loudness, export)
## 8. Watch-first checklist result (signed: watched full refs Y/N, notes)
```

Rule: no WORKFLOW doc → no build. Build agent may not invent style; it implements the doc.

### 1B. Per-style workflows (starter set — one doc each)

| Style | Hook pattern | Production note |
|---|---|---|
| Talking-head UGC | 0-2s problem callout, captions word-pop | gpt-image-2 first frame = face/product match; self-check lip-sync drift |
| Product demo / SaaS screen | 0-2s outcome number, zoom cuts every 2-3s | Browser-record real UI via Hermes browser lane; no fake UI |
| DTC unboxing / before-after | 0-1s transformation tease, ASMR-ish cuts | First-frame = hero product still; stitch 3-5 micro-scenes |
| Testimonial / review stitch | 0-2s star-rating overlay + quote | Cut+stitch only; never fabricate reviewer |
| Faceless explain / B-roll + VO | 0-3s question hook, kinetic captions | `faceless-video-engine` skill owns assembly |

Each style doc fills §2–§7 differently; §1 and §8 are mandatory for all.

### 1C. Watch-first checklist (mandatory, per MAX)

Before any background/batch run:

- [ ] Watched 3-8 reference links end-to-end (not skimmed)
- [ ] Noted: hook second, caption cadence, cut frequency, CTA placement
- [ ] Wrote style spec §2 FROM those notes (no generic filler)
- [ ] Ran 1 manual video end-to-end, logged deviations
- [ ] Only then: authorized background/batch runs of that style

Sign-off line in doc: `Watched-by: ___ Date: ___ Deviations logged: Y/N`.

### 1D. Hermes mapping (Claude Code + browser control → Hermes)

| MAX step | Hermes equivalent | Owner |
|---|---|---|
| Manual workflow + links | WORKFLOW_<style>.md (template above) | Jeremy + hermes-bot draft |
| Claude Code + browser control | `hermes-bot` implement + browser lane (`browser_exec`) | hermes-bot |
| Per-style workflows | One WORKFLOW doc per style, versioned v1/v2 | thetubebot executes |
| Watch-first-then-background | Checklist 1C, signed before batch | Jeremy signs |
| MCP / templates | MCP servers + `ad-creative-pipeline` / `faceless-video-engine` templates; HyperFrames for frame-gen pipeline | hermes-bot wires |
| gpt-image-2 first frames | Image-gen step = first-frame stills; seed + prompt logged per scene | thetubebot |
| Self-check scenes | Scene QA prompt: composition, brand match, text legibility, fail → regenerate (max 3) | thetubebot |
| Omni-refusal script fix | Refusal handler: rephrase prompt (remove celebrity/brand/likeness triggers), swap to allowed phrasing, log refusal + fix; never jailbreak | hermes-bot |
| Cut + stitch | `faceless-video-engine` assembly: scenes → captions → music → loudness → export | thetubebot |

**HyperFrames note:** HyperFrames = frame-generation pipeline stage (first-frames + keyframes). Wire as MCP/production step inside `ad-creative-pipeline`; thetubebot owns render, hermes-bot owns wiring. No new spend without Jeremy yes.
**crafftai note:** MAX names crafftai (+ MCP) as his production renderer. House default is `faceless-video-engine` + `ad-creative-pipeline` + thetubebot. crafftai = UNVERIFIED external tool — do NOT adopt, pay, or connect until Jeremy explicitly approves after pilot review. If adopted later, it slots into the "Production render" row only, behind the same WORKFLOW doc + QA gates.

### 1E. Refusal-fix script (implement as prompt wrapper, not bypass)

```
On refusal OR off-spec scene:
1. Log: prompt hash + refusal text + scene ID.
2. Rewrite: strip proper-noun likeness / trademark trigger; replace with generic descriptor.
3. Retry (max 2 rewrites). Still refused → flag scene NEEDS-HUMAN, continue other scenes.
4. Never attempt policy bypass. Record fix in WORKFLOW doc §6 log.
```

---

## 2) AGENCY PIPELINE (from article 2095229312278413312)

Adapted to house gates. All outreach = drafts until Shields pilot + Jeremy yes.

### 2A. Sourcing spec (funded-company filter)

**Filter (verbatim from source):** raised **$2–30M in last 30 days**; verticals B2B / SaaS / DTC; geos US / UK / CA; headcount 5–100; contact = founder/CMO/marketing head.
**Sources:** free/manual first ($0 start — Crunchbase free tier, LinkedIn, YC directory, Product Hunt, funding news). Apollo / Hunter = OPTIONAL paid, HOLD until Jeremy approves spend.
**Manual alt (per source):** engage their FB/IG ads (like/comment/share) as warm-up — DRAFT as task list, no execution without yes.
**Self-ads ($10–20/day):** = SPEND → HOLD. Spec only, never launch without explicit yes.

**Sourcing agent CLAUDE.md (draft spec):**
```
You fill leads.csv. Rules: only funded-filter matches; one row per company;
NULL when unknown — NEVER guess emails/names/funding. Evidence column = source URL.
Stop at 10 rows per batch (/loop fill-10). Output to HUMAN CHECKPOINT to-review/.
```

**leads.csv schema:**
```csv
company,website,funding_amount,funding_date,vertical,geo,headcount,contact_name,contact_title,contact_email,email_source,evidence_url,status,notes
```
**Null-rule:** unknown = empty field + `notes=UNVERIFIED`. Guessed emails = batch fail, reject row. `status ∈ {to-review,approved,rejected}`.

### 2B. Research brief template (Opus-depth, per company)

```md
# RESEARCH_<company> — date
## 1. Homepage (offer, CTA, hero claim)
## 2. Competitors (3 + their ad angles)
## 3. Reviews (G2/Trustpilot/App-store: top 3 complaints + top 3 praises, with links)
## 4. GAP (what competitors claim that this company doesn't say well)
## 5. Angle (1 sentence: the ad thesis for the 30s script)
## Evidence: <urls> | Gaps marked NULL where not found
```

Depth target = article's "Opus research" step; implementer = Hermes (Opus unavailable → best Hermes model + web lane). No invented reviews.

### 2C. HUMAN CHECKPOINT folder protocol

```
CHECKPOINT/
  to-review/   ← sourcing + research + scripts + pitch drafts land here
  approved/    ← only Jeremy moves files here (or explicit "approve X" in chat)
  rejected/    ← with reason file REJECT_<name>.md
```

**Rejection-to-rule loop (from source):** every rejection gets a reason note; reason → new rule appended to the relevant spec (sourcing filter, brief template, or script rules). Rules accumulate; batches improve.
**60-min/day approve:** Jeremy's only recurring job = clear `to-review/` (approve/reject). Nothing downstream runs from `to-review/`.

### 2D. 30s script rules (70–85 words)

- Length: 70–85 words ≈ 30s VO. Count enforced; over/under = rewrite.
- Hook: first 3 seconds = problem or outcome, no branding, no "hi I'm X".
- Body: 1 GAP-derived claim + 1 proof point (review/funding/customer) with evidence link in brief.
- CTA: single action (link or one-question reply — NOT both).
- Production line at foot: `First-frame prompt: ... | Scenes: 3-5 | Skill: faceless-video-engine | Render: thetubebot`.
- Refusal-prone phrasing pre-screened per §1E.

```md
# SCRIPT_<company>_<angle#> — NN words
HOOK (0-3s): ...
BODY (4-25s): ...
CTA (25-30s): ...
Word count: __  | Brief link: RESEARCH_<company> | Status: to-review
```

### 2E. Pitch sequence rules (3-email, pre-made ad link)

- Email 1: subject = company + angle (no "quick question" spam patterns); body ≤90 words; link to **pre-made ad** (unlisted URL or attachment ref); one-question close (e.g. "Worth a 15-min look?").
- Email 2 (bump, +3d): 2 sentences max, same link, no new claims.
- Email 3 (breakup, +7d): 1-2 sentences, permission to close file.
- All 3 drafted per approved lead BEFORE any send. Sends ONLY via Shields pilot + Jeremy per-batch yes.
- Review-first-batch rule: first 10 pitches stay in `to-review/` until Jeremy line-by-line approves; corrections → sequence rules updated (rejection-to-rule loop).

---

## 3) AUTOPILOT (routines as cron specs DRAFT + /loop as delegate batches)

MAX's `/loop` + `/routine` → Hermes equivalents. All cron specs are DRAFT — not installed.

### 3A. Cronjob specs (DRAFT — do not install without yes)

```yaml
# DRAFT cron: sourcing — daily 08:00 local
name: maxx-sourcing-8am
schedule: "0 8 * * *"
task: fill leads.csv to 10 rows (funded filter §2A) → CHECKPOINT/to-review/
gate: no auto-advance; notify Jeremy "to-review has N items"

# DRAFT cron: follow-ups — Monday 09:00 local
name: maxx-followup-monday
schedule: "0 9 * * MON"
task: draft Email-2/Email-3 for approved threads due per sequence §2E → to-review/
gate: drafts only; sends need per-batch yes + Shields pilot
```

### 3B. /loop equivalent = delegate batches (no live loop until pilot passes)

| MAX command | Hermes equivalent |
|---|---|
| `/loop fill-10` | One delegate batch: sourcing agent fills 10 rows → stops → notifies. Next batch only after Jeremy clears to-review. |
| `/routine 8am sourcing` | Cron DRAFT above (install = Jeremy yes). |
| `/routine Monday followups` | Cron DRAFT above (install = Jeremy yes). |

Batch cap: max 1 sourcing batch + 1 research batch + 1 script batch outstanding at any time. No chaining batches past a HUMAN CHECKPOINT.

---

## 4) GATED PILOT

**$0 start:** no paid tools (Apollo/Hunter HOLD), no ad spend (self-ads HOLD), no sends. Labor = drafts + 1 test render max (existing stack only).

**10-company test batch:**
1. Source 10 funded-filter companies → `leads.csv` (null-rule enforced) → `to-review/`.
2. Jeremy approves/rejects (reasons → rules).
3. Research briefs for approved only (≤10).
4. One 30s script per approved company (70–85w counted).
5. Render **1 pre-made ad for 1 company only** (the­tubebot, cheapest style) as the sequence-link proof.
6. Draft 3-email sequences for approved leads. STOP. No sends.

**Review-first-batch rule:** nothing in batch 2 starts until Jeremy reviews batch 1 end-to-end and signs: `PILOT-BATCH-1 reviewed: <date> <go/no-go>`.

**Kill metrics (any one kills or pauses):**
- <30% of sourced rows pass null-rule audit (guessed data) → kill sourcing, rewrite CLAUDE.md.
- 0/10 briefs yield a GAP-backed angle (no evidence) → kill vertical, pick new one.
- Test render fails QA 3× (refusal or off-spec unfixable per §1E) → kill style, pick simpler style.
- Jeremy review time >60 min/day sustained → cut batch to 5.
- Any send/spend/post attempted without yes → full stop + incident note.

**Go criteria (all required):** 10 clean rows, ≥5 approved briefs with evidence, 1 QA-passed render, sequences drafted, Jeremy `go`.

---

## File map (to create when pilot runs)

```
HermesVault/10-Fleet/MAXX_VIDEO_AGENCY/
  WORKFLOW_<style>.md × N (template §1A)
  CHECKPOINT/{to-review,approved,rejected}/
  leads.csv (§2A schema)
  RESEARCH_<company>.md (§2B) / SCRIPT_<company>_<angle#>.md (§2D)
  PITCH_<company>_E{1,2,3}.md (§2E drafts)
```

*Doc created 2026-09-08. Next action: Jeremy yes/no on 10-company $0 pilot.*
