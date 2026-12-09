---
author: Leo-Bot
created: 2026-10-02
---

# MR IG morning publish check - 2026-10-02 ~10:50 AM CT

- Routine: MR IG morning publish check (clockwork)
- Target: AutoSocial brand `the-machine-room` Instagram pending (`mr-*` only; GS stays parked)
- Live path: `C:\Users\jpana\Documents\HermesTools\autosocial` on LightBringer (`D:\Hermes\Tools\autosocial` missing)

## Result
- **DRY - pending mr-* = 0.** Listed `queue\the-machine-room\instagram\pending`: no top-level `mr-*` media ready to post (only `_pre-safe-pad` hold dir; left untouched). `_parked-generatorsizer` / `_gs_parked` noted, not touched.
- AutoSocial dashboard `:3006` unable to connect (same as recent clockworks). Not started - nothing to drain.
- No instant-post / scheduler start. No renders. No Jeremy ping (no auth/Share failure; empty ready queue).

## Next
- Evening MR publish clockwork (weekdays 5:45 PM CT) if MiMo drops new `mr-*` into pending.
