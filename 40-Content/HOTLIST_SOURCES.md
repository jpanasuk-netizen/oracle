
# Hot-list & exploding-post sources — posting + tubebot topic engines (2026-09-05)

Jeremy supplied 4 sources. Triage:

## 1. sopilot.net/zh/hot-tweets — exploding-post monitor
Finds X posts heating up fast (2h golden window, engagement velocity signals). RSS: https://sopilot.net/rss/hottweets
- **USE: the RSS feed + manual review.** Early quality replies on rising posts = free reach for @Jasper_Black (cold-start tactic, legit — reply with substance, not automation spam).
- **REJECT: their auto-comment bot mode.** Automated reply posting = charter rule 3 violation (reply-for-DM/engagement-farm family). We reply manually with real takes.
- House workflow: tubebot checks the RSS each morning → picks 2-3 posts where our finance/AI-operator angle adds something → drafts replies into the daily X queue (8:30a/12:30p/7:30p slots, Jeremy fires).

## 2. tophub.today — aggregated hot lists (all platforms)
Chinese aggregator covering Baidu/Bilibili/CLS (financial newswire)/tech. Useful CLS feed = China-market finance signals.
- **USE: CLS (财联社) finance headlines** for Machine Room topic radar (China angle on gold movement, DeepSeek/华为 chips, AI power buildout = money-mechanics stories with fresh angles). Also media-industry trends via Bilibili hot search.
- Note: mostly Chinese-language; scout/translate what's worth it.

## 3. newsnow.busiyi.world — real-time multi-source hot list (open source, github.com/ourongxing/newsnow)
Best of the three: 60+ sources, real-time, has English sources, self-hostable.
- **USE: candidate for self-hosting in WSL docker** (we have Docker 29.7.2) — one dashboard for all hot lists. Park until needed; the website works as-is.
- Today's grab-worthy signals from it: DeepSeek buying 160K Huawei chips (AI infrastructure economics = Machine Room lane), "大模型厂商纷纷卖Token" (LLM vendors selling token subscriptions on Tmall = the agent-economy story), NVIDIA acquiring Hugging Face, GPT-6 Astra security findings.

## 4. sopilot.net/zh — main product
Chrome extension suite for X engagement. Only the free RSS matters to us (see #1).

## Standing integration
- Tubebot morning routine adds: scan sopilot RSS → 2-3 reply drafts → daily X queue.
- Topic radar addition: CLS/newsnow finance headlines weekly (Monday intel scan already exists — extend it).


## INTEGRATION (Leo, live)
- Daily X queue (thetubebot 7am): add sopilot RSS check → 2-3 reply drafts marked as REPLIES (not top posts).
- Monday 9am intel scan: extend with CLS/newsnow finance headlines for Machine Room topic radar.
- Standing flag: NO auto-comment bots ever (charter rule 3). The sopilot auto-engagement mode is banned in this house; only the RSS + human-drafted replies.
