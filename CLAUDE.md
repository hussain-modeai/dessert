# Project memory: dessert

Faceless dessert content accounts on 5 platforms (TikTok, YouTube, Instagram, Facebook, X), building toward a paid recipe book. Research prepared by modeai, data collected 2026-11-22 to 2026-11-25.

## History
- Research was first done in another session in the `theaamaltair/AamAltair` repo (`faceless-dessert-research/`), but pushes there failed (no Claude GitHub access). The user created this repo (`hussain-modeai/dessert`) and uploaded the deliverables here.
- Still NOT in this repo (only in the old session's container, never pushed): `report.md`, `buyer-audience-report.md`, `one-page-summary.md`, `00_tooling_check.md`, data files (`breakouts_10x.csv`, `small_account_early_hits.csv`, `video_content_analysis.csv`, `youtube_full_listing.csv`, `other_platform_accounts_raw.csv`, `findings.json`, `content_findings.json`, `channel_labels.json`, raw snapshot), 10 charts, scripts (`calendar_data.py` is the calendar source; `build_trackers.py` generates both xlsx trackers from it), `sources/web_research_log.md`. Ask the user to upload if needed.
- The `.md` reports reference each other by those file names; some referenced files are missing as noted above.

## Files here (`faceless-dessert-research/`)
- `report.pdf`: full research (15 pages). `one-page-summary.pdf`: 10 decisions. `buyer-audience-report.pdf`: personas, geography, competitors.
- `plan.md` + `plan.xlsx`: 30 day master plan and tracker (start date in Settings tab, default Mon 2026-11-30).
- `plan-with-product-funnel.md` + `.xlsx`: same calendar with buyer fit purpose, lead capture, email sequence; tabs incl. Funnel, Content mix.
- `product-launch-plan.md`: book concept, pricing, store, launch from day 31.
- `data/accounts.csv` (237 accounts), `data/videos.csv` (6,873 videos).
- `channel-concepts.md`: 20 channel concepts ranked by evidence (added 2026-11-30), plus a live recheck of the niche.

## Live recheck 2026-11-30 (browser: YouTube, TikTok, Instagram, vidIQ, Social Blade)
Done for `channel-concepts.md`. Three findings contradict `plan.md`:
- F1 glass AI ASMR is dead: best upload in 30 days across all YouTube search = 6,726 views (was 273K-1.3M in the sample). Remove its daily slot.
- F2 "which would you choose" is cold on YouTube (45K down to 120 views); alive on TikTok only in personalised form (birth month, zodiac).
- Long form (4-30 min) tops every "last 30 days by views" dessert query, not Shorts. Promote L1/L2 to the main slot.
Growth counter-evidence to report finding 3 (survivors, found by view-sorted search, so ceiling not expectation): Blätterteig Meisterwerke (puff pastry only, joined 2025-10-09) +11,600 subs in 28 days from 5 uploads; Nancy's Kitchen Table (joined 2026-09-21) 10.6k subs in 68 days at 11.2 subs per 1k views; Dessertkünstler +11,000; Rosario Cooking +10,000; Sweet Country Cooking +9,000.
New title grammar on top of search: prohibition or confession, then obstacle removed, then withheld result ("NEVER throw this away...", "I wish I knew this sooner...", "Brilliant puff pastry trick!").
Recommendation made: keep the No Oven Club brand, rebuild the engine on weekly long form + voice. Second account only if wanted: Gulf Sweets Table for Ramadan 2027 (~8 Feb).
Handles free on YouTube and Instagram: nooventclub, oldtrickkitchen, twoingredientclub, oneboxbakery, dessertcupsdaily, gulfsweetstable, spoonfullab. TikTok/Facebook/X not verified (TikTok check unreliable).
Useful method: YouTube innertube search API from the page (`/youtubei/v1/search`, params `CAMSBAgEEAE%3D` = last 30 days sorted by views); vidIQ and Social Blade pages parse via same-origin fetch; Instagram handle check = no meta description means free.

## Key findings (measured unless noted)
- Sample: 237 accounts, 6,873 videos, 112 top videos analysed frame by frame. YouTube (105 core channels) measured via vidIQ; TikTok/Instagram/Facebook/X partial (search snippets).
- 14.2% of uploads beat 3x the channel's normal views; 3.6% beat 10x.
- Channels under 10k subs: median ~2,329 views per upload; only 1.6% reach 100k.
- 10k subs needs ~4.2M views at the typical rate. None of 18 channels under 2 years old gained 10k subs in a month (best: 6,030 from 838K views). One AI channel: 5.3M views in a month, only 1,930 subs.
- AI breaks out more (17.7% vs 13.1% at 3x) but real recipes convert better (2.92 vs 1.96 subs per 1k views, ~1.5x).
- Winners: open on the finished dessert; payoff at 50-75% of the video; "No oven, 3 ingredients" titles; AI "Which would you choose?" (21.7% at 3x) and country series (24.4%). Hashtag-stuffed titles hurt (10.6% vs 15.4%).
- Best buyer fit by comments per 1k: Dubai/Middle Eastern sweets 0.89, no bake cups 0.74, cheesecake 0.71. Arabic dessert channels get the biggest typical views.
- The 10k followers / 100k avg views in 30 days targets are a stretch (est. 1-20% odds per platform). Realistic day 30: TikTok 1k-8k, YouTube 300-1.5k, Instagram 500-4k, Facebook 300-3k, X 50-500.
- Gaps: comment text, saves, shares unavailable (YouTube bot check not bypassed); user declined YouTube API key; Gumroad/Payhip/Stan payouts to UAE/Saudi/India not confirmed.

## Plan decisions
- Formats: F1 AI glass ASMR, F2 AI "which would you choose", F3 AI country series, F4 real no oven/3 ingredient, F5 real ASMR texture, F6 "AI made it, I baked it", F7 real trend/holiday; L1 weekly AI compilation, L2 weekly long real recipe (YouTube).
- Weeks 1-2 test, weeks 3-4 scale. Scale at 3x (5 variations in 72h); 10x adds part 2 + compilation. Cut a format after 3 posts under 0.5x on 2+ platforms.
- Content mix: ~61% reach, 27% trust, 9% capture, 2% warm up. No selling days 1-30.
- Always label AI content. Never sell AI desserts as recipes; book photos are real only.
- Lead magnet: free "5 No Oven Desserts I Tested Twice" PDF, live day 8; Kit landing page; ManyChat "RECIPE" keyword (IG/FB comment, TikTok DM); 8-email sequence; list target 300-1,500 by day 30 (assumption).
- Book: "No Oven Desserts: 40 Easy Sweets I Tested Twice", 5 chapters x 8 recipes, PDF, grams + cups. $19 launch week (days 45-51), $24 regular, $29 bundle, 40% regional coupon. Sell on Gumroad (merchant of record); Salla for a later Arabic edition.
- Tax, refunds, health claims and brand names in titles need professional checks.

## Current task (open): 20 dessert channel concepts
User's brief (2026-11-28): using all the research above, propose 20 conceptual dessert channels / accounts for YouTube, Instagram, TikTok, Facebook and X. Result oriented: maximum views, comments, shares, followers / subscribers per video. Research deeply (credits are not a concern) and be very specific about what you search; plan from what is proven, no guarantees. The user has not read the research yet, so ground each concept in its evidence.
- After the user picks 2 of the 20: generate the videos in Google Flow through Claude in Chrome (user approves each), and any voiceover in ElevenLabs through Claude in Chrome.
- Chrome, Flow and ElevenLabs only work from a Claude Code session on the user's Mac (`claude --chrome`), not from a cloud session.
- Questions asked but not yet answered (confirm before starting; proposed defaults in brackets): footage AI only or AI + real hands-only filming [mix]; pure engagement or also the recipe book [engagement first, book as tiebreaker]; language [English + some Arabic/Gulf]; live research on YouTube / TikTok / vidIQ / Social Blade via Chrome [yes, on the Mac session].

## Second project in this repo: ModeAI social strategy (`modeai-social-strategy/`, 2026-12-15)
- ModeAI LLP (founder Hassan, mode-ai.co) is the user's software agency: custom software, CRMs, ERPs, n8n/Make/Zapier automation, AI agents incl. voice receptionists, Bubble apps, websites. User asked for research on what social content sells such services, ~100 accounts like Post Protocol, the best market, and 20 concepts with long term potential; motion graphics by Claude, Google Flow and free AI tools.
- Delivered: `strategy.md`, page published as artifact "ModeAI social strategy" (https://claude.ai/artifact/EJe4XV2FJSf27Dvsd9hGD9), evidence in `evidence/`. Concepts live in `scripts/concepts.py`; run `scripts/build.py` after edits.
- Recommendation: primary market AI receptionist / missed call systems for US home services (HVAC, plumbing, roofing, electrical), then US med spas (TX, FL), then property managers (FL); Gulf ERP e-invoicing only time boxed Jan to Jun 2027. Position on "receipts, not tutorials"; avoid the audience trap (AI agency YouTubers mostly sell courses). Post Protocol = @thepostprotocol, a small hook pack store (~35K IG).
- Open decisions asked of the user: market approval, Hassan's voice/face, team size (Remotion free up to 3 employees), pilot pricing, Gulf yes/no, which clients can be filmed, whether site testimonials (Nexus Labs, Fynlo, Orion SaaS, Helion Tech, Metrify; not found online) are real.
- Creative direction added 2026-12-15 (`creative-direction.md`, data `scripts/creative.py`, page sections "Look and feel" and "Sets and references"): mode "a calm night shift operator who shows receipts"; six signatures (receipt end card, two rings, AI as waveform never a face, timestamp, cobalt answered / orange missed, closing line "That's the receipt"); five sets (the Bench = Hassan's real desk, Night Desk drawn in code, client's floor filmed by clients, Screen world, the walk); never fake a US location or client. Open questions: Hassan on camera at the Bench, real receipt printer, closing line, pilot clients filming. Next: 15 second motion test of the look.
- Gaps: 71 of 111 accounts unconfirmed; page fetches blocked in cloud sessions; marketing connectors (Ahrefs, Similarweb) failed to connect. Next after decisions: 90 day calendar, scripts, demo lines, first motion graphics.

## Working notes
- Writing style used for the user's docs: plain sentences, no hyphenated compounds where avoidable, label every number as measured / reported / assumption.
- Commit directly to `main`; pushes to this repo work.
