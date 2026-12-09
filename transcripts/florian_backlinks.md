# What is a good backlink?

- Source: https://x.com/floriandarroman/status/2096437550399574156 — "What is a good backlink?"
- Speaker: Florian Darroman (@floriandarroman)
- Series: Episode 2 — Backlinks 101 (parent: https://x.com/floriandarroman/status/2095845833648562572)
- Local video: `C:\Users\jpana\AppData\Local\Temp\florian_backlinks.mp4` (73.47s, 2560×1440)
- Local audio: `C:\Users\jpana\AppData\Local\Temp\florian_backlinks.wav` (73.47s, pcm_s16le 16 kHz mono)
- ASR: faster-whisper `small`, device=`cpu`, compute_type=`int8`, language=`en` (prob=1.000), vad_filter=true, beam_size=5
- Transcribed: 2026-09-05
- Evidence rule: transcript body is ASR-only. No wording was invented or "cleaned." Burned-in captions and the whiteboard are used in LEARN only, to resolve ASR collisions. They do not rewrite the body.

## Transcript

[0.4s] So to sum up, it should be a do follow backlink.
[6.4s] It should be topically relevant to your website.
[10.4s] It should be not far from the home page.
[14.4s] Then one thing that is not important is actually DR.
[18.4s] I will tell you why because it's way more powerful to get a backlink from a website that is 10 DR,
[23.4s] but topically relevant to yours than having a backlink from a DR-60
[28.4s] that is a generalist website with a lot of different topics on the website
[33.4s] because you need to think as a backlink profile on your website
[36.4s] is backlink that are topically relevant and powerful
[40.4s] which means everything that I talked about today
[43.4s] and the second thing is authority backlink
[46.4s] which are IDR like backlink from FORCE, backlink from FOREARMS
[50.4s] that will bring you actually authority to your website
[52.4s] because they will bring you IDR.
[54.4s] So you need IDR backlink and powerful backlink.
[57.4s] You can rank in a competitive market only with powerful backlink
[61.4s] but the IDR-1, the one from FORCE, the one from big website
[66.4s] or big authority on internet will bring trust to your website in the eyes of Google.

## LEARN

Florian summed a good backlink in three yes-tests, then crossed DR off the list. A backlink profile, as he split it, has two jobs: **powerful** links (the three yes-tests) rank you; **authority / high-DR** links (Forbes, forums, big sites) bring trust. He said you can rank a competitive market with powerful links only. He did not name DA, UR, traffic, anchor-text recipes, guest-post prices, or PBNs. Do not invent those.

Whiteboard (on-screen, not ASR): **Backlink 101** → `Dofollow` · `Topical` · `Not far` · `DR` with an X through it.

ASR collisions (do not treat as extra metrics):

- `[0.4s] do follow` = **dofollow** (whiteboard: "Dofollow").
- `[10.4s] not far from the home page` = the linking **page** is close to the linking site's homepage (whiteboard: "Not far"). Caption at that beat: "the homepage."
- `[46.4s] IDR` / `[52.4s] IDR` / `[54.4s] IDR backlink` / `[61.4s] IDR-1` = **high DR**. Captions: "will bring you high DR" · "so you need high DR backlinks" · "but the high DR one." Word-level ASR p(IDR) was 0.70–0.97; the caption is the decoder.
- `[46.4s] FORCE` / `[61.4s] FORCE` = **Forbes**. Caption: "like backlink from Forbes." Second ASR pass recovered `Forbes` at 64.9s (p=0.972); first pass wrote FORCE. Word `Forrest` at 49.0s was p=0.246.
- `[46.4s] FOREARMS` = **forums**. Caption: "backlink from forums." Second pass: `Forums` p=0.642.

### Exact criteria (as spoken + caption-resolved)

**A good ("powerful") backlink — three yes-tests**

| # | Spoken | Whiteboard | What it means | Fail = |
|---|---|---|---|---|
| 1 | "it should be a do follow backlink" | Dofollow | The `<a>` has no `rel="nofollow"` / `sponsored` / `ugc` that strips follow. Default links are dofollow. | Reddit comments, most directories, social bios, sponsored slots marked nofollow. |
| 2 | "topically relevant to your website" | Topical | The linking **site** is about the same topic as yours, not a generalist with "a lot of different topics." | A DR-60 "100 free tools" dump that also lists a BMI calc and a mortgage calc. |
| 3 | "not far from the home page" | Not far | The linking **page** sits near that site's homepage (homepage itself, /resources, /tools, a category hub) — not an archive post four clicks down. | A 2019 blog post at `/blog/2019/08/best-free-tools`. |

**The thing that is not a test**

| Spoken | Whiteboard | What he actually said |
|---|---|---|
| "one thing that is not important is actually DR" | DR, X'd | Domain Rating is not the filter. **"it's way more powerful to get a backlink from a website that is 10 DR, but topically relevant to yours than having a backlink from a DR-60 that is a generalist website."** Numbers he gave: **DR 10 topical > DR 60 generalist.** He did not give a minimum DR. |

**Two buckets in the backlink profile**

| Bucket | Spoken job | Made of | What it does |
|---|---|---|---|
| **Powerful** | "backlink that are topically relevant and powerful which means everything that I talked about today" | Dofollow + topical + not-far-from-homepage | **"You can rank in a competitive market only with powerful backlink."** |
| **Authority / high-DR** | "the second thing is authority backlink" | High-DR sources: **Forbes**, **forums**, "big website or big authority on internet" | **"will bring you actually authority"** because **"they will bring you high DR"**; **"will bring trust to your website in the eyes of Google."** |

**Hard rules he actually stated**

- You **need both**: "So you need high DR backlink and powerful backlink."
- Ranking in a competitive market = powerful only is enough for rank. High-DR is the trust layer, not the rank layer.
- DR of the linking domain is not how you pick a link. Topic + dofollow + crawl-depth beat a high DR on a generalist.
- Named high-DR examples: **Forbes**, **forums**, unspecified "big website" / "big authority on internet." He did not name Wikipedia, .gov, .edu, or any other brand.

**Numbers he did not give** (do not fill in)

- Minimum DR, DA, UR, traffic, or referring-domain count
- Anchor-text mix
- How many links, how fast, what they cost
- Whether forum links are dofollow (he used forums as the *authority* example, not as a dofollow how-to)
- Anything about directories (that's a different clip in the same Backlinks 101 episode: "Why directories are bullshit")

### How each criterion maps to the calculator network

Live properties: `jpanasuk-netizen.github.io/generatorsizer/` · `.../solarsizer/` · `.../weldingcalc/`. Sister-site nav/footer links between those three (and battery-bank-sizer) are **internal / same-owner**. They are not backlinks. Florian's test is other domains pointing in. Do not log a GeneratorSizer→WeldingCalc footer as a "powerful backlink."

House ops already named the cheap plays in `40-Content/NICHE_SITES_OPS.md` (tool-roundup submissions, Reddit-adjacent replies, hridoyreh Google Doc). Run each play through Florian's three yes-tests before counting it.

#### 1. Dofollow → inspect `rel` before we call it a win

| Site | Passes (follow, if they link) | Fails (nofollow / ugc / sponsored by default) |
|---|---|---|
| **generatorsizer** | A generator-dealer blog resource page, a prepper-site /tools list, an electrician-blog article that cites the wattage math, a print-trade "free calculators" roundup that does not mark sponsored. | r/preppers · r/OffGrid · r/Generator comments (`rel="ugc nofollow"`). Twitter/X bio. Most Facebook groups. Paid "sponsored tool" slots. |
| **solarsizer** | Off-grid cabin blog, solar-installer resource list, DIY-solar site /tools, a "how many panels to charge a battery" explainer that cites the calculator. | r/solar · r/SolarDIY · r/OffGridCabins comments. Pinterest. Most affiliate-disclosure footers that nofollow outbound. |
| **weldingcalc** | Trade-school resource page, fab-shop blog, welding-supply education article, "TIG amps by thickness" chart roundup. | r/Welding comments. Instagram welds. Amazon Associates site-stripe (not a backlink to us anyway). |

The hridoyreh public Google Doc (`NICHE_SITES_OPS.md`) is a **google.com** link. That is the authority/high-DR bucket, not the powerful bucket, and only if the Doc actually dofollows (Google Docs usually do). One doc per site max, already the house rule.

#### 2. Topically relevant → one niche site, not a generalist dump

Florian's DR-10-topical > DR-60-generalist example is the kill-filter for "100 free online calculators" lists. A page that also links a BMI calc, a mortgage calc, and a password generator is the generalist he told you not to chase — even if its DR is 60.

| Our site | Topical neighborhood (powerful, even at DR ~10) | Generalist to skip (even at DR ~60) |
|---|---|---|
| **generatorsizer** (hub: running vs starting watts, fridge/freezer, well-pump watts, portable-generator picks, commercial-generator-service checklist) | Generator dealer blogs, home-backup / standby sites, well-pump and rural-water blogs, prepper/off-grid sites whose whole site is power, electrician continuing-ed pages, generator-forum resource indexes. A DR-10 well-pump blog linking `well-pump-watts.html` beats a DR-60 "best free tools 2026" list. | Product Hunt / "AI tools" roundups, generic "free calculator" directories, news sites dumping a link in a gadget roundup with no wattage context. |
| **solarsizer** (hub: off-grid system size, cabin solar, panels-to-charge-a-battery) | Off-grid cabin blogs, solar-installer resource pages, DIY solar sites, homestead sites whose topic *is* solar/battery. A DR-10 cabin-build blog linking `off-grid-cabin-solar.html` beats a DR-60 lifestyle mag. | Same generic tool dumps. Finance/FIRE blogs that mention solar once. EV-charger roundups that are not solar-sizing. |
| **weldingcalc** (hub: TIG/MIG/stick/duty-cycle; 1/4" steel, sheet-metal MIG vs TIG, beginner welder, TIG-amps, MIG wire-speed) | WeldingWeb-class forums' resource pages, fab-shop blogs, trade-school / CTE resource lists, welding-supply education posts, auto-body/sheet-metal blogs citing `mig-or-tig-sheet-metal.html`. A DR-10 TIG blog linking `tig-amps-thickness.html` beats a DR-60 "shop tools" gift guide. | Generic "maker tools" lists, Amazon-roundup blogs, home-improvement sites that never weld. |

Pitch the **matching URL**, not the network homepage: well-pump article → `generatorsizer/well-pump-watts.html`; cabin solar → `solarsizer/off-grid-cabin-solar.html`; 1/4" steel → `weldingcalc/quarter-inch-steel.html`. A topical page linking a topical page is the test. A welding blog linking the generator hub is off-topic unless the article is actually about running a welder off a generator (that article already exists on weldingcalc and points at generatorsizer — that is *our* contextual link, still not a backlink).

#### 3. Not far from the homepage → ask for /resources, /tools, or the hub — not the archive

On **their** site: prefer homepage, a persistent `/resources` or `/tools` page, a category hub. A contextual paragraph inside a current topical article is acceptable if that article is linked from the site's nav or homepage. A 2019 archive post is "far."

On **ours** (not a backlink, but the same crawl-depth idea): every BOFU article is already one click from the calculator homepage (nav + cards). Keep it that way. Do not bury a new spoke four clicks down and then ask other sites to link it.

| Our site | Linking-page placements worth asking for | Too far |
|---|---|---|
| **generatorsizer** | Dealer `/resources`, prepper-site "power tools" hub, electrician-blog current article that is in the nav, forum "sticky / useful links." | `/blog/2018/generator-buying-guide` with no nav path. |
| **solarsizer** | Installer `/tools`, cabin-blog current build log linked from home, solar-forum sticky. | Seasonal "Earth Day tools" post that ages off the home. |
| **weldingcalc** | Trade-school student-resources page (usually 1 click from .edu home), shop `/resources`, welding-forum sticky "charts." | A guest post on page 7 of `/blog`. |

#### 4. DR is not the filter → stop scoring prospects by Ahrefs DR

Do not rank a hit list as "email the DR-40+ first." Rank it as: topical? dofollow? near their homepage? A DR-10 generator forum resource page is the powerful link. A DR-60 generalist is the one he told you is weaker.

House implication: the INTEL note's "real traffic" guess is **not in this clip**. Traffic was not a criterion he named. Do not add it back as if he said it. (Referral traffic can still be a *business* reason to want a link. It is not Florian's SEO test.)

#### 5. Powerful vs authority — two separate hunts, both required

He said you need **both**. Powerful ranks the calculator queries. High-DR / Forbes / forums / big-authority brings trust (and DR to *our* domain).

**Powerful hunt (rank the niche queries)** — this is the work that matches "you can rank in a competitive market only with powerful backlink":

| Site | Who would actually cite the tool (topical, likely dofollow if editorial) |
|---|---|
| **generatorsizer** | Generator-dealer blogs; rural well-pump / homestead sites; standby-power contractors' resource pages; prepper sites with a real /tools page; "what size generator for a fridge" explainers citing `refrigerator-freezer.html`. |
| **solarsizer** | Solar-installer resource lists; off-grid cabin builders; DIY-solar blogs doing panel-count math; "how many panels to charge a 200 Ah battery" posts citing `panels-to-charge-battery.html`. |
| **weldingcalc** | Trade-school resource pages; fab-shop blogs; welding-supply education; "amps for 1/4 inch steel" posts citing `quarter-inch-steel.html`; sheet-metal / auto-body blogs citing `mig-or-tig-sheet-metal.html`. |

**Authority / high-DR hunt (trust layer)** — he named **Forbes**, **forums**, and "big website or big authority on internet." He did not name a calculator-niche equivalent of Forbes. Map the *class*, do not pretend he said these brands:

| Site | Forum class (he named forums) | "Big website / big authority" class (Forbes-shaped, not claimed) |
|---|---|---|
| **generatorsizer** | Dedicated generator forums; off-grid power forums. Reddit is a high-DR *domain* but comments fail dofollow — treat Reddit as distribution (NICHE_SITES_OPS 2-engine), not as this bucket unless a dofollow wiki/sidebar exists. | National home-backup / consumer-power publishers. Do not cold-pitch Forbes. Do not log a miss as a failed Florian test. |
| **solarsizer** | DIY solar forums; off-grid cabin forums. Same Reddit caveat. | Established solar-industry publishers. Same: class, not a promised placement. |
| **weldingcalc** | WeldingWeb-class forums; hobby-welder forums; trade-school link lists (often .edu, high-trust). | Established fab/welding publishers. Same caveat. |

Forum links only count as Florian's **authority** example if they actually pass equity. Many forums nofollow user posts. A dofollow resource/sticky/wiki page on a high-DR forum is the intersection of his two buckets (forum = authority example, resource page = not-far + maybe topical). User-post signatures usually fail dofollow.

#### 6. What the house already does — keep, kill, or recast

| Existing play | Florian bucket | Verdict |
|---|---|---|
| Sister-site footer / nav (generatorsizer ↔ solarsizer ↔ weldingcalc ↔ battery-bank-sizer) | Neither (not a backlink) | Keep for users and crawl. Do not count toward this test. |
| Contextual sister links (weldingcalc "running a welder off a generator" → generatorsizer; solarsizer winter-sun → generatorsizer backup) | Neither | Keep — topical *internal* links. Still not backlinks. |
| Tool-roundup submissions (`INTEL_FLORIAN_BACKLINKS.md`) | Powerful **only if** the roundup is a welding/solar/generator tools page, dofollow, near their home. Else generalist DR-60. | Filter with the three yes-tests. Skip "100 free calculators." |
| Reddit/forum useful replies (`NICHE_SITES_OPS.md` Stage 3) | Authority *intent* (he named forums); usually **fail dofollow** on Reddit. | Keep as the 2-engine distribution loop (referral + copy intel). Do not file them as powerful backlinks. |
| hridoyreh public Google Doc | Authority / high-DR (google.com), not topical-site. | Keep as the already-limited house tactic (one doc/site, launch-day juice). Not a substitute for a DR-10 topical dealer blog. |
| Directory submissions | Not in this clip (parent episode lists "Why directories are bullshit") | Do not start a directory campaign off this transcript. |

#### Practical insert (network, this week)

1. Build three hit lists — one per live site — of **topical** sites whose /resources or current article could cite the matching calculator URL. Sort by topic fit, not DR.
2. Before outreach, open the candidate page: dofollow? in the nav / near home? about generators / solar / welding (not "tools")?
3. Ask for the specific URL (well-pump, cabin solar, 1/4" steel), not the github.io root.
4. Run a separate, smaller authority list: dofollow forum resource/sticky pages + any real editorial on a big topical publisher. Do not spend the week pitching Forbes.
5. Keep Reddit replies as distribution. Stop calling them backlinks.
6. Leave sister-site links as they are. They fail Florian's test because they are us.

**What stays off this pipeline**

- Buying DR-60 generalist placements.
- Scoring prospects by Ahrefs DR as the primary sort.
- Counting github.io network links as backlinks.
- Treating nofollow Reddit comments as the "powerful" type.
- Inventing a Forbes pitch, a directory blast, or an anchor-text spreadsheet. He did not teach those here.
