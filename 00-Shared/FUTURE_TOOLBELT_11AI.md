# Future-Needs Toolbelt — 11 AI tools (TechElyra tweet 2097253448077181056)
Curated 2026-09-08 by Leo. Sorted by relevance to our lanes, with the house take (own-stack-first rule).

| Tool | What it does | Our relevance | House take |
|---|---|---|---|
| **HeyGen.com** | Video avatars for brands | Machine Room faceless content; loyalty-packet video intros; client demo videos for localbiz service | **WATCH — highest value.** But we already do edge-TTS + rendered video free. Only pay if retention data (TIERLIST_AUDIT trigger) demands it |
| **Podcastle.ai** | Podcast editing suite | If we add audio podcast lane to Machine Room | SKIP for now — no podcast lane active |
| **Looka.com** | Auto logo generator | Free alternatives exist (we build our own); client onboarding for localbiz service needs logos | **USE FREE PATH** — own design or open-source; do not pay |
| **LightPDF.com/chatdoc** | Talk to your files (RAG chat) | DeerFlow/Utopia/AnythingLLM already do this locally | **COVERED** by own stack (tabby-tavern AnythingLLM, Qdrant, Chroma) |
| **ClipDrop.co** | Remove backgrounds, relight, product photos | Packet home photos; product shots for any shop lane | FREE ALT: rembg (local), or GIMP — keep $0 |
| **Stylized.ai** | Product photo enhancement | Same as ClipDrop — e-comm lane if Frame offers need product shots | FREE ALT exists locally; WATCH only |
| **Polycam.io** | Real-world 3D scanning | wow-addon work? Machine Room b-roll? | SKIP — no lane |
| **Kinetix.tech** | 3D avatars | Potential Machine Room avatar | WATCH —HeyGen covers this better |
| **Scenario.com** | Game asset generation | WoW addon textures (electric-power, molten-lava addons) | **NICHE FIT** — but own GPU + Fooocus/ComfyUI free path preferred |
| **Quickreply.ai** | Auto DM replies | **DO NOT USE** — auto-DM automation violates charter rule 3 (no engagement farms) | ❌ BLOCKED by charter |

## Pattern in this list
Most are paid SaaS wrappers around capabilities we already self-host:
- File chat → AnythingLLM/Qdrant (have it)
- Image gen → own RTX 4070 (have it)
- Transcription → faster-whisper (have it)
- Automation → n8n (have it)
- Video avatars → edge-TTS + render pipeline (have it, worse polish)

**The only genuinely new capabilities**: HeyGen-grade avatar polish, DoNotPay legal templates, Scenario game assets — all with free alternatives or a wait-for-evidence gate.

**Standing rule applied**: own-stack first, free-tier second, pay only when retention/revenue evidence demands it.
