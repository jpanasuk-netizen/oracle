# Machine Room — 14-day IG content calendar
Generated: 2026-09-10 night (Jeremy sleeping) · AutoSocial `the-machine-room` → @the_machine_room_now

## Cadence
- **2 posts/day** — cron `0 16,22 * * *` UTC (11:00 & 17:00 CT)
- POST_DELAY_MS=45000 · hold 30s between publish steps
- Queue is FIFO (RANDOM_QUEUE_ORDER=false)

## Already live (night of Sep 10)
1. mr-credit-cards
2. mr-ftx-hole
3. mr-hollywood

## Queued (19) — next ~10 days at 2/day
| Order | Asset | Theme |
|---|---|---|
| 1 | mr-rewards-tax | 2% cash back = tax rebate |
| 2 | mr-late-fees | profit pool / revolvers |
| 3 | mr-harness | model vs harness |
| 4 | mr-distribution-fee | studio invoices itself |
| 5 | mr-negative-balance | who can go negative |
| 6 | mr-three-pipes | focus doctrine |
| 7 | mr-spread-machine | bank spread |
| 8 | mr-interchange | swipe toll |
| 9 | mr-archegos-week | $10B week |
| 10 | mr-folklore | wrong-game stats |
| 11 | mr-break-even | faceless math |
| 12 | mr-deposit-prize | sticky deposits |
| 13 | mr-rent-specialist | local vs frontier |
| 14 | mr-sham-account | labels ≠ controls |
| 15 | mr-save-this | 3 questions save |
| 16 | mr-net-points | net residuals |
| 17 | mr-kill-side-quests | depth vs novelty |
| 18 | mr-audit-trail | no log = no agent |
| 19 | mr-honest-numbers | source lines |

## Days 11–14 buffer
Queue will run dry around day 10–11. When Jeremy wakes:
- Re-run `scripts/gen_mr_batch2.py` patterns for batch 4 (s25+)
- Or cut top 3 YouTube videos into 60s Reels and queue those
- Or true multi-image carousels (PNG packs still in HermesVault ig-slides)

## Source assets
- Slides: `HermesVault/50-YouTube/machine-room/work/ig-slides/s03…s24/`
- Skill: `HermesVault/40-Content/SLIDESHOW_PATTERN_MINE.md`
- Evidence: `work/IG_PUBLISH_EVIDENCE_2026-09-10.md` + AutoSocial posted/ folder

## Ops notes for morning
1. Open IG app → confirm 3 night posts look right on grid
2. Check `queue/the-machine-room/instagram/posted` vs failed
3. Dashboard: http://127.0.0.1:3006 (account The Machine Room)
4. If account was private, flip public for reach
5. Bio/link: point to youtube.com/@themachineroomtoday
6. After ~500 views: kill <3k formats, spin winners (Pattern Mine thresholds)

## Keep-posting pipeline (when queue thins)
```
python scripts/gen_mr_batch2.py   # templates
# or add packs to gen_mr_batch3.py and re-run
# drop new .mp4+.description into:
#   queue/the-machine-room/instagram/pending
```
Daemon stays on; it will pick up new files on next cron tick.
