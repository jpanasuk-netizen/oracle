#!/usr/bin/env python3
"""Return 11 OPEN swarm tasks to Leo. No send/spend/post."""
from __future__ import annotations

import sys
from pathlib import Path

BUS = Path(r"C:\Users\jpana\AppData\Local\hermes\shared\grokbot-continuity\bus")
sys.path.insert(0, str(BUS))
from swarm_bridge import complete  # noqa: E402

HERE = Path(__file__).resolve().parent
FLEET = (HERE / "FLEET_BLOCK.md").read_text(encoding="utf-8")
EV_DIR = str(HERE)

BRIEFS = {
    "02386be3": (
        """## Integrator brief — 02386be3 agency model (jeremy-yes)

Draft only. **Map existing 16 bots + Leo onto 5 desks. Do not clone agency-agents (273 personas).**
BkashJosi 2096903220186456285 + https://github.com/msitarzewski/agency-agents.
Leo stays dispatch. Security = GAP (hermes-bot hygiene, no new bot). `--fleet` blast is the anti-pattern.
Evidence: `10-Fleet/AGENCY_MODEL_DRAFT.md`, hermes-bot + bizdevideabot reports.
""",
        r"C:\Users\jpana\Documents\HermesVault\10-Fleet\AGENCY_MODEL_DRAFT.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07",
    ),
    "eabbba51": (
        """## Integrator brief — eabbba51 agency implement (jeremy-yes)

Same decision as 02386be3. **Not implemented.** PATCH PREVIEW only. Do not run `install.sh --tool hermes`.
""",
        r"C:\Users\jpana\Documents\HermesVault\10-Fleet\AGENCY_MODEL_DRAFT.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\hermes-bot.md",
    ),
    "399dd57c": (
        """## Integrator brief — 399dd57c startup-ideas-scaffold (jeremy-yes)

Fleshed: `generate.js` offline-first (no paid OpenAI). `node generate.js "welding"` exit 0, 5 stub ideas → `out/drafts/` + `out/ideas/`. X dry-run. Hermes drop packet tagged posted:false.
openai dep removed. Free path: stub default; optional xAI / OpenRouter :free.
""",
        r"C:\Users\jpana\Documents\HermesTools\startup-ideas-scaffold",
    ),
    "6002a606": (
        """## Integrator brief — 6002a606 parasite SEO audit (evidence)

Live SERP via web_search (not Google API). `{site}.jpanasuk.net` **DNS fail**; public twins github.io + CloudFront. **N-OWN gap on every primary.** Softest SERP = welding amperage. Real contact extracted: SteelSolver <email> — **do not send**. Full tables in SEO_PARASITE_AUDIT_DRAFT.md.
""",
        r"C:\Users\jpana\Documents\HermesVault\10-Fleet\SEO_PARASITE_AUDIT_DRAFT.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\seo-bot.md",
    ),
    "de7849e9": (
        """## Integrator brief — de7849e9 seed keywords (jeremy-yes)

Cynthia owns picks. seo-bot accepted with two comments: solar use **panel** not astronomy “solar system”; welding use **amperage/thickness** not generic “welding calculator.” Machine Room informational; Bloomer shops transactional local.
""",
        r"C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\cynthia.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\seo-bot.md",
    ),
    "7cfbda12": (
        """## Integrator brief — 7cfbda12 BTCC strategy card (jeremy-yes)

DRAFT prompt card + mermaid in `60-Trading/BTCC_STRATEGY_PROMPTS.md`. ADX>25 trend / ADX<20 range / Hurst H>0.5. Risk 0.2–0.5%. Paper-only. Scalping/arb/carry = research queue.
""",
        r"C:\Users\jpana\Documents\HermesVault\60-Trading\BTCC_STRATEGY_PROMPTS.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\btcc.md",
    ),
    "ed9d56b5": (
        """## Integrator brief — ed9d56b5 RitOnchain archive (evidence)

Full body fetched. Tweet 2094705814317752701: 18 replies / 24 RT / 188 likes / ~242K views. Already in RITONCHAIN_REGIME_ADAPTIVE.md; 2026-09-07 stamp appended. Pointer in BTCC_STRATEGY_PROMPTS.md. Not duplicated.
""",
        r"C:\Users\jpana\Documents\HermesVault\60-Trading\RITONCHAIN_REGIME_ADAPTIVE.md",
    ),
    "8e7ec6df": (
        """## Integrator brief — 8e7ec6df leopardracer + gaps (jeremy-yes)

Article extracted. Author $100K / €75k/mo = **illustrative, not ours**. Draft 5-tweet thread + lead-magnet outline — **not posted**. Termsheetinator: 10 license-walled markets; we do not quote. Lino: 4th-slide CTA; 10X is author claim. Archive: BIZDEV_SWARM_2026-09-07.md.
""",
        r"C:\Users\jpana\Documents\HermesVault\10-Fleet\BIZDEV_SWARM_2026-09-07.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\bizdevideabot.md",
    ),
    "a004e18b": (
        """## Integrator brief — a004e18b YouTube CMS transcribe (evidence)

File on disk 33,070,758 B / 503s. CPU whisper timed out 120s. RTX 4070 present; CUDA smoke only. **Queued, not transcribed.** Overnight GPU/chunk plan in thetubebot + annie + taproot. No invented transcript.
""",
        r"C:\Users\jpana\Documents\HermesVault\transcripts\blakefakhoury_youtube_cms.mp4; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\thetubebot.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\annie.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\taproot.md",
    ),
    "ce73d0f1": (
        """## Integrator brief — ce73d0f1 free LLM (jeremy-yes)

Picks: **Kilo Gateway kilo-auto/free** (no signup, 200 req/hr/IP) + **Gemini Flash** (no card). Drop OpenRouter unless Jeremy spends $10. No keys in results. Default Hermes kimi-k3 unchanged. Doc: FREEMODELS_LANE_DRAFT.md.
""",
        r"C:\Users\jpana\Documents\HermesVault\10-Fleet\FREEMODELS_LANE_DRAFT.md; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\freemodelsbot.md",
    ),
    "f2fc0c53": (
        """## Integrator brief — f2fc0c53 Machine Room Shorts (jeremy-yes)

Verified public on @3jsa7: uI2XCo5HXQI (V2 hook, 26 views) + o4af4agw6RU (V2 payoff, 37 views). Remaining queued, **not uploaded:** V2_short_2_meat + V3 1/2/3. Retry after midnight PT / Jeremy Studio. No API insert this cycle.
""",
        r"C:\Users\jpana\Documents\HermesVideosPull\machine-room-renders\shorts; C:\Users\jpana\Documents\HermesVault\00-Inbox\swarm-2026-09-07\thetubebot.md",
    ),
}


def main() -> int:
    for mid, (brief, evidence) in BRIEFS.items():
        result = brief.rstrip() + "\n\n" + FLEET
        complete(mid, result, evidence, "leo")
        print("completed", mid)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
