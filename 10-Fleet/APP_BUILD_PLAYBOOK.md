# App Build Playbook — house-adapted from Beto (2026)

Source: `transcripts/beto_build_app_ai_2026.md` (Beto / @betomoedano, "How To Actually Build An App with AI In 2026")
Owner: Leo (dispatch) · Build seats: Hermes-bot + Grok swarm
Date: 2026-09-06
Starter: `C:\Users\jpana\Documents\HermesTools\app-starter`

AI agents follow your framing. Pretty cards without a data model, security, tests, or a release path look like an app and die on contact with real users. This playbook keeps Beto's sequence and maps every step onto **our** tooling.

## Tooling map (Beto → house)

| Beto step | House seat | Where it lives |
|---|---|---|
| Validate the idea | `scout` | `~/.grok/agents/scout.md` — cited findings only |
| Write the one-page plan | Leo + Jeremy | `PLAN.md` in the app repo (8 questions below) |
| Build one outcome | `coder` (apps) / `builder` (static HTML) | `~/.grok/agents/coder.md`, `builder.md` |
| Inspect + verify | `qa` — **never the builder** | `~/.grok/agents/qa.md` |
| Competitor / market watch | `scout` + `watcher` | scout for research; watcher for diffs |
| Ship a beta | Hermes-bot + AWS | S3 + CloudFront (web); Expo preview (mobile) |
| GitHub | Jeremy / Hermes-bot | `jpanasuk-netizen` |
| Distribution copy | `poster` — **draft only** | `~/.grok/agents/poster.md` |
| Orchestration | Leo | Hermes fleet roster: `10-Fleet/ROSTER.md` |
| Continuity + WSL coding | Hermes-bot | grokbot-continuity pack |
| Money / app pipe | MoneyBot (Pipe A) | `30-CashWar/PIPES.md` |
| Max-effort build/research | Grok Build | fleet spare for hard jobs |

Grok CLI swarm workers are the files in `~/.grok/agents/`. Route by strength: **coder builds, scout researches, qa grades, poster drafts**. Leo routes. Do not soup roles into one prompt.

---

## 1. Decide what kind of app you are building

Before anyone prompts `coder`, answer: **personal tool, or a product that makes money?**

**Personal / family / small group** — no market proof required. Build it. The problem is already understood.

**Money product** — the idea is a hypothesis. House rule: **paper-first validation**. Same doctrine as BTCC (`60-Trading/JACKIE.md`): no live money rails until the loop is proven on paper or by hand.

`scout` must answer, with citations:

- Who has this problem?
- How are they solving it today?
- How often does it happen?
- What evidence suggests they would switch or pay?

Do not ask "Would you use my app?" Ask about the last time the problem happened, what they did, what it cost, what was frustrating. Then look for behavior: competitor reviews, a landing page, emails, **manual delivery** for a few people.

Earn enough confidence to build the next small version. That is the bar — not a business plan.

**Paper-first for money apps (house):**

1. Landing page + waitlist on S3+CloudFront or GitHub Pages (`jpanasuk-netizen`).
2. Deliver the result manually (or simulate: paper journal, no live payments, no live trading).
3. Only then wire real charges, store listings, or privileged APIs.
4. Live trading, live send, live spend, live post = Jeremy gate. Same charter as the rest of the house.

---

## 2. Decide whether this should be an app at all

Ask where the job happens. Do not default to "mobile app."

| Signal | Ship this | House default |
|---|---|---|
| Link anyone can open, search traffic, fastest demand test | **Web app** | Static HTML/JS (builder) → S3 `{site}.jpanasuk.net` + CloudFront. Twin on `jpanasuk-netizen.github.io/<repo>/` |
| Camera, location, notifications, offline — the phone *is* the product | **Mobile app** | Expo + React Native + TypeScript (`HermesTools/app-starter`) |
| iOS + Android, one product team | **Cross-platform mobile** | Same Expo starter. One codebase. |
| Deep integration with one OS only | **Native** | Swift / Kotlin — only if Expo cannot do the job. Justify in PLAN.md. |

Do not wrap a website and call it an app. If the complete value fits in a link, start on the web. Mobile is earned.

Existing web pattern: `90-Archive/AWS_DEPLOYMENT_RECORD.md` (account `309487860536` / profile `jpanasuk`, `us-east-1`). Calculators already live this way (generatorsizer, solarsizer, weldingcalc, bloomer-demos).

---

## 3. Pick a stack

No universal best framework. Best fit for product, team, and who can evaluate the output.

**House defaults:**

- Cross-platform mobile → **React Native + Expo + TypeScript**. Clone `HermesTools/app-starter`. Do not run three platforms at once.
- Web demand-test / calculators / landing → **HTML/JS/CSS** via `builder`, same as niche sites. Host on S3+CloudFront.
- SwiftUI / Jetpack Compose → only when one OS *is* the product.

The stack you (or Hermes-bot / Grok Build) can inspect under the hood beats a fashionable stack nobody here can grade.

**DO NOT BUILD WEB + iOS + ANDROID AS THREE PRODUCTS AT THE SAME TIME.**

---

## 4. Plan before you build

"Build my app" is not a plan. Manually write one page — `PLAN.md` in the repo — that answers Beto's eight questions:

1. **User:** Who is this for?
2. **Problem:** What recurring problem are they trying to solve?
3. **Outcome:** What can they do after using the app?
4. **Core loop:** What is the smallest end-to-end journey?
5. **Data:** What must be saved, and where?
6. **Out of scope:** What are we intentionally not building yet?
7. **Done:** How will we know the first version works?
8. **Risks:** What could affect privacy, payments, security, or store approval?

The first version completes **one useful job** from beginning to end.

Habit-tracker example (Beto): create one habit → mark it complete today → close the app → reopen and see it saved. That loop forces navigation, state, persistence, loading, errors, and the primary UX.

Dating-app example (Beto): skip the swipe chrome. Prove matching first — two test users, mutual interest, server records the match, minimal client returns it.

**Core loop first. Polish after.** Not before.

Template: `HermesTools/app-starter/PLAN.md`.

---

## 5. Use AI effectively

The agent writes code, runs commands, inspects errors, and helps test. **You** (Leo / Jeremy) direct the work and define "good."

Give **one outcome at a time**. Include context, constraints, what it must not change, and how to verify.

### Swarm loop (Beto's 7 steps → house)

1. **Plan one small outcome** — fill/update `PLAN.md`. Leo writes the task contract (done + 2–3 objective checks).
2. **Let the agent build it** — spawn `coder` (or `builder` for static sites). One concern per task. Anti-dice: 2 alternatives on architecture, pick explicitly.
3. **Inspect the result and the changed files** — spawn **`qa` with fresh context**. Deterministic checks first (file exists, HTTP 200, schema valid, diff touches only planned files). Judgment second. **The builder never grades its own work.** Absence of errors is not evidence of correctness.
4. **Test it on the device where people will use it** — simulator/device for Expo; phone viewport + `curl` for CloudFront URLs. GadDesk/Hermes-bot for Windows/WSL device runs.
5. **Fix what failed** — `coder` again, then `qa` again. Regression: re-verify the thing that previously worked.
6. **Save a known-good checkpoint** — git commit, one sentence. Hermes L7 checkpoints if the job is fleet-side.
7. **Repeat.**

`scout` is for validation and competitor intel, not for writing app code. `poster` is for distribution drafts after a beta exists, and never publishes without Jeremy.

### Reusable agent prompt (Beto — verbatim)

Use this as the body of every `coder` / `builder` spawn. Fill the brackets. Do not "improve" the structure.

```text
Inspect the current project before making changes.

Goal: Build [one specific outcome].

Done means:
1. [Observable result]
2. [Important edge case]
3. [Persistence, error, or loading behavior]

Constraints:
- Reuse [existing component or pattern].
- Do not change [out-of-scope files or behavior].
- Keep sensitive keys and privileged operations off the client.

Before coding, propose a short plan and list any assumptions.
After coding, run the relevant type check, lint, tests, and build.
Tell me exactly what you verified and what still needs manual testing.
```

Append the house line to every spawn (not part of Beto's text):

> QA is a separate `qa` worker with fresh context. Do not mark Done. Report files changed, commands run, evidence.

---

## 6. Use Git from day one

If an agent can change 20 files in a minute, you need a time machine.

**Habit (Beto), enforced here:**

- Create the repository **before** meaningful work. `app-starter` already did this — copy the repo, don't start from a pile of untracked files.
- Check what changed before accepting it (`git diff`, `qa` reads the diff).
- Commit when a feature works. One sentence. Small enough to explain.
- Branch before a risky feature or large refactor.
- **Never commit secrets.** `.gitignore` excludes `.env`, keys, certs, `google-services.json`, `GoogleService-Info.plist`, `*.pem`, `credentials/`, `secrets/`.
- GitHub org/user: **`jpanasuk-netizen`**. Public app/site repos unless Jeremy says private.
- Hermes-bot / Grok may run git mechanics. Jeremy owns remotes, Pages, and anything irreversible.

Git is not only for teams. When an experiment fails, compare, keep the useful parts, or roll back.

---

## 7. Protect the data boundary

A mobile app is distributed. Users can inspect what you ship. **Public client variables are public.**

**House rule: no secrets in client bundles.** Privileged keys and sensitive operations belong on a server we control (Lambda/API Gateway, or a process Hermes-bot runs — never `EXPO_PUBLIC_*` / `REACT_APP_*` for anything that can spend, send, or read private data).

Before release:

- Decide what data you truly need.
- Request the minimum permissions.
- Keep privileged keys and operations off the client.
- Store only appropriate device credentials in secure storage (Expo SecureStore / Keychain / Keystore — not AsyncStorage).
- Audit the SDKs you install and the data they collect.
- Prepare accurate privacy disclosures for the stores.
- AWS secrets: follow `90-Archive/aws-agent-rules.md` — do not dump Secrets Manager values into agent context.

Security is foundation, not a feature you add when the UI looks good.

`qa` gate for this step (deterministic):

1. `rg` the repo for `AKIA`, `sk-`, `ghp_`, `BEGIN PRIVATE KEY`, hardcoded JWTs.
2. Confirm `.env` is gitignored and not in the last commit.
3. Confirm no secret appears in the Expo/web bundle (search the export / `dist/`).

---

## 8. Ship it ASAP

As soon as the core loop works reliably, get it out of the dev environment and into testers' hands.

**ASAP ≠ production-broken.** It means a testable version where someone can complete the main job without losing data or hitting an obvious blocker.

Do not wait for branding. Do not polish a landing page for three weeks while you are the only user. **Ship the beta.**

### House ship paths

**Web (demand test, calculators, Expo web export):**

```text
aws s3 sync <site dir> s3://{bucket}/ --profile jpanasuk
aws cloudfront create-invalidation --distribution-id <id> --paths "/*" --profile jpanasuk
```

Buckets: `{site}.jpanasuk.net`. CloudFront in front, HTTPS, CachingOptimized. Procedure: `90-Archive/AWS_DEPLOYMENT_RECORD.md`.

Optional $0 twin: GitHub Pages at `https://jpanasuk-netizen.github.io/<repo>/`.

**Mobile (Expo):**

1. `npx expo start` — QR to a physical device (the device people will use).
2. Internal testers: Expo Go, then EAS internal distribution / TestFlight when Jeremy approves Apple/Google accounts.
3. Store submit is a **Jeremy gate**. Not a swarm action.

Charter: no public URL, no store listing, no spend on Apple/Google developer accounts without Jeremy's yes.

`qa` after ship: fetch the live URL (HTTP 200), open the artifact, exercise the core loop. Unverified "it's live" = FAIL.

---

## 9. What happens after that?

Getting approved does not create users. Publishing completes the first **development** loop. The business loop starts now.

If it is personal: share the link, use it, improve it.

If it is supposed to make money, `scout` + `poster` (drafts) + Leo pick up:

- **Distribution:** how people discover it (niche-site pattern, X drafts, not astroturf).
- **Positioning:** why this instead of the existing option.
- **Pricing:** free / paid once / subscription — paper-price before live charges.
- **Acquisition:** organic, UGC, partners, ads — ads are a spend gate.
- **Retention:** why they return.
- **Support:** what happens when it breaks.
- **Measurement:** installs, attribution, conversion, churn — no invented numbers.
- **Economics:** cost per user, especially if the app calls an LLM.

A better product does not distribute itself. `poster` drafts; Jeremy publishes. Link-in-bio only. No reply-for-DM funnels.

---

## House gates (never skip)

| Gate | Who | Rule |
|---|---|---|
| Deterministic QA first | `qa` | File exists, HTTP 200, counts, schema, diff scope — then judgment. Fresh context. |
| Builder ≠ grader | Leo | `coder`/`builder` never marks Done. `qa` does. |
| No secrets in client | `coder` + `qa` | Privileged ops on a server. Bundle audit before beta. |
| Paper-first money | MoneyBot / BTCC doctrine | Manual or simulated loop before live payments/trading. |
| Ship beta ASAP | Hermes-bot | Core loop reliable → testers. Not store-perfect. |
| Send / spend / post | Jeremy | Charter. `poster` drafts only. |
| No Done without evidence | everyone | Unverified success claim = FAIL. |

---

## Suggested spawn pattern

```text
Leo → scout (idea / competitors, cited)
    → PLAN.md (8 questions, Jeremy or Leo)
    → git init (if not the starter)
    → coder  [Beto prompt, one outcome]
    → qa     [deterministic first, fresh context, device/URL]
    → coder  [fixes only]
    → qa     [regression]
    → git commit
    → Hermes-bot ship beta (S3+CF / Expo preview) after Jeremy yes
    → poster drafts distribution; Jeremy publishes
```

One outcome per `coder` turn. Core loop before chrome.


---
> **Corrected:** this file is named in `00-Shared/BRAIN/CORRECTIONS.md`. Read it before repeating any number or claim from this file.
