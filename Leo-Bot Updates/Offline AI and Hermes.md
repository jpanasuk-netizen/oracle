# Offline AI and Hermes

How the local coding / continuity agent is wired, and which model providers are allowed. This is not a full Hermes runbook; it is the Aug–Nov 2026 change log that other project notes point at.

## Goal

Keep a local coding agent (Hermes, later Command Code) available for LightBringer work without paid Cloudflare models and without leaving secrets in env files or notes.

## Current status (2026-11-24)

- On **2026-11-22** Jeremy said **VyceAPI no longer exists** and **Hermes is Command Code only** (commandcode.ai).
- Cloudflare models stay out of Hermes. See [[Cloudflare Workers AI credit]].
- Do not edit or restart the Hermes config, and do not touch port 8080, without Jeremy's go. (Standing house constraint in this period.)
- Termy XL still has provider settings of its own; product copy had listed Hermes / Vyce glm-5.3-flash as a default before the Nov 22 Command Code switch. See [[Termy XL]].

## Decisions

- No paid Cloudflare Workers AI in Hermes after the mid-October / mid-November cutoff.
- Never pin a Grok model; never pass `--no-auto-update`. (`CORRECTIONS.md`.)
- Jeremy gates Hermes config edits and restarts.

## Timeline

- **2026-08-25.** Treg+Hermes locked as the Grok Bot fallback; hunt/lab state synced that day. (Journal 2026-08-25.)
- **2026-08-26.** Min-bot directive kept Hermes Bot in the core set. `[FLEET.md]`
- **2026-09-05.** Hermes full continuity pull and LightBringer Graphify smoke (graphifyy 0.9.54). (OpsLog 2026-09-05.)
- **2026-09-17.** `LEO-TO-HERMES` full continuity dump; post-Grok transition path recorded as Treg + Hermes. `[ARTIFACTS.md]`
- **Oct 19–23** `[hub]` — Hermes Bot moved Hermes bots to VyceAPI **GLM-5.3-flash** and recovered a WSL crash. That VyceAPI path is later superseded (see Nov 22).
- **Week of Nov 2–8** `[hub]` — Hermes Windows install moved + startup repaired Nov 6.
- **2026-11-13.** Jeremy handed [[Termy XL]] work to Hermes (then using Vyce glm-5.3-flash). Handover: `D:\hermes\workspace\HANDOVER-2026-11-13.md`.
- **2026-11-15.** After the Cloudflare overage case was filed, FCC was switched off Cloudflare; CF tokens were removed from FCC / Hermes / profile env; Hermes configs were set to Vyce-only (glm-5.3-flash, deepseek-v4.1 backup) at that time.
- **2026-11-22.** Jeremy's correction: VyceAPI no longer exists; Hermes is Command Code only (commandcode.ai).

## Links

- Command Code: https://commandcode.ai
- Termy XL handover (on LightBringer): `D:\hermes\workspace\HANDOVER-2026-11-13.md`
- Termy X handoff (on LightBringer): `D:\hermes\Termy-X-Handoff-2026-11-08`

## Open items

- Keep Hermes / Command Code config changes gated on Jeremy.
- Any leftover Vyce labels in product UI or docs should be checked before they are treated as current.
- Standing: no Cloudflare models, no paid add-ons in that path.
