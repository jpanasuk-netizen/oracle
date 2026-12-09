# Machine Room — Publish clockwork (Jeremy lock 2026-09-11)

## Operating model
- **MiMo renders all assets.**
- **Grok / Grok bot / MiMo publish** on schedule when they have the seat.
- **Fallback:** AutoSocial at `http://127.0.0.1:3006` stays logged in as The Machine Room (`@the_machine_room_now` / `@themachineroomtoday`) and thetubebot Hermes cron `machine-room-publish-watchdog` fires `run-once` if those seats miss the slot.
- Skill/memory: `machine-room-publish` · `00-Shared/MEMCORE.md`
- No MoneyPrinterTurbo / Batch2 renders from publish seats.

## Cadence
| Lane | When (CT) | Rule |
|---|---|---|
| YouTube longs | **6:00 PM** daily when an asset is ready | 48–72h spacing between Batch2 |
| Instagram | **11:00 AM** and **5:00 PM** | Drain `mr-*` pending only; GS parked |

## Ready now (MiMo)
| Asset | Path | Ship |
|---|---|---|
| V1 Archegos subbed | `V1_archegos_subbed.mp4` + `assets/thumbs/V1_thumb.png` | Next open 6pm CT if not already live with this file |
| V2/V3 thumbs | `assets/thumbs/V2_thumb.png`, `V3_thumb.png` | Apply in Studio ASAP |
| Batch2 thumbs | `B2_FTX`, `B2_HOLLY`, `B2_CC` | Hold until MiMo mp4s land |
| Batch2 scripts | `BATCH2/script1-3.md` | **Do not render** — wait MiMo |
| IG queue | pending=0 | Wait MiMo refill |

## Batch2 publish order (after MiMo drops mp4s)
1. How FTX's $8 Billion Hole Actually Worked
2. The $938 Million Movie That Lost $167 Million
3. How Credit Cards Actually Make Money When You Pay On Time

## Receipts
Every Done needs URL or Studio screenshot. No Done without evidence.
