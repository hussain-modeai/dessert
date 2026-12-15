# In-house dataset evidence: which dessert formats, niches, titles, lengths and AI vs real approaches win on full engagement

How to read this file
- "Measured" = computed by me (fresh pandas run, December 2026) from the in-house dataset collected 2026-11-22 to 2026-11-25: [videos.csv](../../faceless-dessert-research/data/videos.csv) (6,873 rows) and [accounts.csv](../../faceless-dessert-research/data/accounts.csv) (237 rows). Labelled "measured, in-house dataset".
- "Report" = a number quoted from [report.pdf](../../faceless-dessert-research/report.pdf) or [buyer-audience-report.pdf](../../faceless-dessert-research/buyer-audience-report.pdf). Where my recomputation differs from a report figure, both are shown.
- Base for almost every table: the 105 "core" faceless dessert YouTube channels (`in_core_sample = True`), recent uploads only (`in_recent_uploads = True`, 4,851 uploads). Breakout 3x / 10x = `outlier_score_recent` >= 3 / >= 10 (views divided by the channel's median recent views). Likes per 1k, comments per 1k and engagement rate (ER) exist only for the 1,431 recent core uploads that had a vidIQ video page; medians are pooled across uploads unless stated.
- "Subs per 1k (28d)" = `subs_gained_28d / (views_per_day_28d x 28) x 1000` from accounts.csv. This is one 28 day window and differs from the report's figure, which used multi month history (`monthly_history`, not in this repo). Both are shown where relevant.
- Format groups map accounts.csv `format type` (core: 35 real hands only recipe, 19 real hands + on screen text, 11 real ASMR baking, 11 real cake / satisfying compilation, 4 real process / miniature, 7 AI glass / ASMR cutting, 5 AI choice question, 7 AI country / character, 6 AI fantasy / machines).
- Scripts and intermediate tables: /tmp/claude-0/-home-user-dessert/9bdf7b52-9994-59f3-a0f7-acbe5d45758b/scratchpad (prep.py, a2.py to a9.py, channel_composite.csv, title_patterns.csv, niches.csv). The scratchpad is temporary.

## Q1. Top 25 channels by a composite of engagement (not raw views)

### Takeaway
On a composite of likes per 1k, comments per 1k, subs per 1k (28d) and 3x breakout rate, 20 of the top 25 core channels are real footage (9 real hands only recipe), 5 are AI, and Arabic is the second most common language (5 of 25) after English (10). The top AI channels are tiny (1,650 to 23,400 subs). Most of the big view channels (Hebbar's Kitchen, NefisYemekTarifleri, NOvenCakeCookies, yummy2555) land in the bottom 10.

### Cited Findings
Method (measured, in-house dataset): each core channel gets a percentile rank on 4 metrics: median likes per 1k, median comments per 1k (only if the channel has 5+ uploads with engagement data), subs per 1k (28d), and share of recent uploads at 3x. Composite = mean of the available ranks; channels need 3 of 4 metrics (95 of 105 qualify; 44 core channels lack 28 day subscriber data, so many large channels are ranked on 3 metrics). — [videos.csv](../../faceless-dessert-research/data/videos.csv), [accounts.csv](../../faceless-dessert-research/data/accounts.csv)

| # | Channel | AI/real | Format group | Language / region | Subs | Median views (recent) | Likes /1k | Comments /1k | Subs /1k (28d) | % at 3x | % at 10x | Shorts share | Composite |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | @MysticASMRLab21 | AI | AI fantasy / machines | en/ja / Japan | 3,990 | 2,106 | 23.2 | 1.43 | 2.38 | 20.8% | 6.2% | 27% | 0.818 |
| 2 | @with.bushra | real | Real hands only recipe | ar / Gulf | 69,300 | 1,277 | 22.5 | 2.11 | 2.05 | 18.8% | 2.1% | 23% | 0.796 |
| 3 | @juhsimplicia | real | Real hands only recipe | pt / Brazil | 1,520,000 | 49,656 | 37.9 | 0.97 | 3.39 | 14.6% | 4.2% | 27% | 0.794 |
| 4 | @Baking_Room | real | Real hands only recipe | en / UK | 38,000 | 3,061 | 31.9 | 1.54 | 1.23 | 25.0% | 8.3% | 6% | 0.791 |
| 5 | @Om_hazem | real | Real hands only recipe | ar / Egypt | 342,000 | 11,161 | 24.3 | 1.70 | 2.33 | 16.7% | 2.1% | 0% | 0.788 |
| 6 | @cxgx_cooking | real | Real hands + on screen text | ja / Japan | 311,000 | 42,615 | 22.6 | 0.60 | 8.48 | 20.8% | 8.3% | 6% | 0.786 |
| 7 | @cakelegend | real | Real cake / satisfying compilation | en / Canada | 93,400 | 1,980 | 34.2 | 1.18 | n/a | 14.6% | 4.2% | 62% | 0.784 |
| 8 | @mooniebakie | real | Real ASMR baking | en / unknown | 22,900 | 6,114 | 39.7 | 0.62 | 4.05 | 14.6% | 2.1% | 69% | 0.766 |
| 9 | @KeepitEasyAndTastywithElena | real | Real hands only recipe | en / unknown | 94,600 | 16,922 | 13.3 | 0.88 | 2.76 | 20.8% | 6.2% | 0% | 0.727 |
| 10 | @athanaufal | real | Real hands only recipe | id / Indonesia | 3,360,000 | 33,270 | 20.9 | 1.26 | n/a | 14.6% | 2.1% | 2% | 0.721 |
| 11 | @MinteaCakes | real | Real cake / satisfying compilation | en / UK | 261,000 | 134,945 | 37.9 | 0.28 | 4.63 | 16.7% | 6.2% | 60% | 0.715 |
| 12 | @lbtisamkitchen5218 | real | Real hands only recipe | ar / Arab | 315,000 | 37,845 | 20.0 | 0.96 | 2.64 | 14.6% | 2.1% | 0% | 0.714 |
| 13 | @emojoie | real | Real ASMR baking | ja/en / Japan | 2,440,000 | 323,939 | 25.1 | 0.36 | n/a | 22.9% | 8.3% | 0% | 0.702 |
| 14 | @lolysasmr1 | AI | AI country / character | en / US | 1,650 | 848 | 12.7 | 1.13 | 1.51 | 22.9% | 6.2% | 0% | 0.682 |
| 15 | @HappycakesBakery | real | Real cake / satisfying compilation | en / Canada | 42,900 | 15,672 | 22.8 | 0.81 | 1.85 | 14.6% | 4.2% | 21% | 0.680 |
| 16 | @TastyPlus | real | Real cake / satisfying compilation | en / US | 5,320,000 | 10,785 | 20.5 | 1.77 | 10.16 | 0.0% | 0.0% | 0% | 0.677 |
| 17 | @sarainthekitchen | real | Real hands only recipe | ar/en / Lebanon | 1,730,000 | 9,977 | 29.0 | 1.34 | n/a | 6.2% | 0.0% | 56% | 0.674 |
| 18 | @Cooking_tree | real | Real ASMR baking | ko / South Korea | 5,200,000 | 20,996 | 15.5 | 0.67 | n/a | 18.8% | 0.0% | 48% | 0.669 |
| 19 | @Mydeliciousrecipesss | real | Real hands + on screen text | en / India | 172,000 | 24,077 | 13.5 | 1.11 | 1.36 | 22.9% | 8.3% | 0% | 0.668 |
| 20 | @BakingCherry | real | Real hands + on screen text | en / US | 335,000 | 17,451 | 25.7 | 0.79 | 1.49 | 14.6% | 2.1% | 0% | 0.659 |
| 21 | @fantasy_asmr_lab | AI | AI fantasy / machines | none / unknown | 23,400 | 19,684 | 18.5 | 0.51 | n/a | 16.7% | 4.2% | 6% | 0.630 |
| 22 | @CloudNineASMR-adnb | AI | AI glass / ASMR cutting | none / Philippines | 2,070 | 3,674 | 14.8 | 1.24 | 2.67 | 6.2% | 0.0% | 85% | 0.622 |
| 23 | @Shaimarecipes | real | Real hands only recipe | ar / Jordan | 349,000 | 133,390 | 32.7 | 0.67 | 1.71 | 8.3% | 0.0% | 100% | 0.616 |
| 24 | @nahelworld1932 | real | Real hands + on screen text | ar / Gulf | 35,300 | 3,356 | 21.4 | 0.59 | 2.48 | 10.4% | 0.0% | 96% | 0.614 |
| 25 | @DreamMelts_ASMR | AI | AI glass / ASMR cutting | none / South Korea | 7,700 | 3,093 | 12.7 | 0.40 | 1.74 | 22.9% | 6.2% | 50% | 0.612 |

- Top 25 mix (measured, in-house dataset): real hands only recipe 9, real hands + on screen text 4, real cake / satisfying compilation 4, real ASMR baking 3, AI fantasy / machines 2, AI glass / ASMR cutting 2, AI country / character 1, AI choice question 0. Languages: en 10, ar 5 (plus ar/en 1), none (no words) 3, ja 2, pt 1, id 1, ko 1. — [accounts.csv](../../faceless-dessert-research/data/accounts.csv)
- Bottom of the composite (measured, in-house dataset): @EasyCakesDecoratingIdeas (1.74M subs, 4.4 likes per 1k, 0.10 comments per 1k, 0% at 3x), @tugcekitchen, @CreativeASMRAi (1.8 likes per 1k, 0.08 comments per 1k), @FruitSlashASMR, @yummy2555 (3.28M subs, 6.7 likes per 1k), @AuryxAsmr, @NefisYemekTarifleri (6.56M subs, 0.19 subs per 1k), @NOvenCakeCookies (2.82M subs, 5.4 likes per 1k), @dishedit, @hebbars.kitchen (8.04M subs, 5.5 likes per 1k). — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Highest subs per 1k (28d) among core channels (measured): @TastyPlus 10.16, @cxgx_cooking 8.48 (Japanese real recipe with on screen text), @MinteaCakes 4.63, @KurisamiASMR 4.59 (young real ASMR channel, 347 days old), @mooniebakie 4.05, @juhsimplicia 3.39. — [accounts.csv](../../faceless-dessert-research/data/accounts.csv)

### Inferences
- The channels that combine high likes per view with high comments per view are mostly mid sized real recipe channels in Arabic, Portuguese, English (UK) and Japanese, not the largest channels. Engagement per view falls as channels get very large or very generic.
- The AI channels that rank well do so on comments per 1k and breakout rate (MysticASMRLab21 1.43, lolysasmr1 1.13, CloudNine 1.24 comments per 1k), not on views; they are all under 25k subs.

### Gaps
- Subs per 1k (28d) is missing for 44 of 105 core channels; those are ranked on 3 metrics. One 28 day window is noisy.
- Likes and comments come from the subset of uploads with vidIQ video pages (typically 10 to 23 per channel), so channel medians rest on small n.
- Shares and saves are unavailable for YouTube, so the composite has no share component.

## Q2. Format performance: views, likes, comments, breakouts, Shorts vs long

### Takeaway
AI formats break out more often (17.7% at 3x vs 13.1% for real) but get about a quarter of the typical views and about 60% of the likes per view of real footage. Among AI formats the long form "country / character" and "which would you choose" compilations are the strongest (23.5% to 25.3% at 3x as long form); AI Shorts almost never reach 10x (0.7%). Real hands only recipe long form is the best all round real format (25.7k median views, 0.75 comments per 1k, 15.8% at 3x, 4.4% at 10x). Real ASMR baking and cake Shorts lead on likes per 1k (31 to 41).

### Cited Findings
Format groups, core YouTube recent uploads (measured, in-house dataset; matches report.pdf p.4 table) — [videos.csv](../../faceless-dessert-research/data/videos.csv), [report.pdf](../../faceless-dessert-research/report.pdf)

| Format group | Uploads | Channels | Median views | Likes /1k | Comments /1k | ER % | % at 3x | % at 10x | Shorts share |
|---|---|---|---|---|---|---|---|---|---|
| AI country / character | 309 | 7 | 6,556 | 7.5 | 0.47 | 0.81 | 22.7% | 6.8% | 20% |
| Real process / miniature | 192 | 4 | 25,038 | 8.3 | 0.13 | 0.84 | 19.8% | 6.3% | 49% |
| AI choice question | 240 | 5 | 9,313 | 8.7 | 0.71 | 0.94 | 19.6% | 3.3% | 50% |
| AI fantasy / machines | 284 | 6 | 2,148 | 20.5 | 0.42 | 2.16 | 17.6% | 4.9% | 43% |
| Real hands only recipe | 1,644 | 35 | 21,192 | 14.9 | 0.57 | 1.58 | 14.8% | 3.7% | 40% |
| AI glass / ASMR cutting | 334 | 7 | 3,059 | 8.5 | 0.27 | 0.88 | 12.0% | 3.6% | 33% |
| Real hands + on screen text | 834 | 19 | 12,026 | 13.9 | 0.45 | 1.48 | 11.9% | 2.4% | 32% |
| Real ASMR baking | 524 | 11 | 29,149 | 22.7 | 0.42 | 2.33 | 10.7% | 3.2% | 61% |
| Real cake / satisfying compilation | 490 | 11 | 13,896 | 17.8 | 0.50 | 1.89 | 9.4% | 2.0% | 17% |
| All AI | 1,167 | 25 | 4,166 | 9.6 | 0.44 | 1.02 | 17.7% | 4.7% | 36% |
| All real | 3,684 | 80 | 18,586 | 15.5 | 0.46 | 1.62 | 13.1% | 3.3% | 39% |

Shorts vs long by format (measured, in-house dataset) — [videos.csv](../../faceless-dessert-research/data/videos.csv)

| Format group | Length | Uploads | Median views | Likes /1k | Comments /1k | % at 3x | % at 10x |
|---|---|---|---|---|---|---|---|
| AI choice question | Long | 119 | 9,521 | 7.7 | 0.74 | 23.5% | 5.9% |
| AI choice question | Short | 121 | 7,850 | 11.1 | 0.64 | 15.7% | 0.8% |
| AI country / character | Long | 246 | 8,932 | 7.4 | 0.45 | 25.2% | 8.1% |
| AI country / character | Short | 63 | 773 | 10.7 | 0.70 | 12.7% | 1.6% |
| AI fantasy / machines | Long | 162 | 4,545 | 20.5 | 0.85 | 25.3% | 8.6% |
| AI fantasy / machines | Short | 122 | 1,035 | 18.8 | 0.07 | 7.4% | 0.0% |
| AI glass / ASMR cutting | Long | 225 | 3,253 | 7.6 | 0.26 | 14.2% | 4.9% |
| AI glass / ASMR cutting | Short | 109 | 2,805 | 11.8 | 0.28 | 7.3% | 0.9% |
| Real hands only recipe | Long | 982 | 25,697 | 15.1 | 0.75 | 15.8% | 4.4% |
| Real hands only recipe | Short | 662 | 16,095 | 14.2 | 0.23 | 13.4% | 2.7% |
| Real hands + on screen text | Long | 566 | 25,360 | 13.5 | 0.54 | 12.9% | 3.0% |
| Real hands + on screen text | Short | 268 | 3,397 | 16.5 | 0.27 | 9.7% | 1.1% |
| Real ASMR baking | Long | 206 | 68,339 | 19.1 | 0.47 | 12.6% | 3.4% |
| Real ASMR baking | Short | 318 | 22,861 | 31.0 | 0.38 | 9.4% | 3.1% |
| Real cake / satisfying compilation | Long | 408 | 14,731 | 15.5 | 0.50 | 9.1% | 2.0% |
| Real cake / satisfying compilation | Short | 82 | 5,277 | 40.7 | 0.43 | 11.0% | 2.4% |
| Real process / miniature | Long | 98 | 49,874 | 6.4 | 0.15 | 24.5% | 7.1% |
| Real process / miniature | Short | 94 | 8,136 | 20.5 | 0.12 | 14.9% | 5.3% |
| All AI | Long | 752 | 5,712 | 8.5 | 0.45 | 21.7% | 6.9% |
| All AI | Short | 415 | 2,421 | 12.1 | 0.33 | 10.6% | 0.7% |
| All real | Long | 2,260 | 23,132 | 14.2 | 0.60 | 13.9% | 3.6% |
| All real | Short | 1,424 | 11,919 | 17.7 | 0.25 | 11.8% | 2.7% |

- Pattern across all formats (measured): Shorts earn more likes per 1k than long form (real 17.7 vs 14.2; AI 12.1 vs 8.5) but fewer comments per 1k (real 0.25 vs 0.60). Long form is where comments and 10x breakouts happen. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Report figures for all YouTube recent uploads (report): Shorts median 8,242 views, 11.5% at 3x, 2.2% at 10x, ER 1.58%, 0.26 comments per 1k; long form 17,054 views, 15.9%, 4.5%, 1.33%, 0.56. — [report.pdf](../../faceless-dessert-research/report.pdf) p.3
- Subscriber conversion, report (multi month history, median per channel month): real hands only recipe 2.92 subs per 1k views (IQR 1.43 to 4.91, 33 channels), real ASMR baking 2.75 (9 ch), real hands + on screen text 2.39 (17 ch), AI 1.96 (IQR 1.37 to 3.16, 23 ch), real process / miniature 0.99 (4 ch), real cake / satisfying compilation 0.00 (IQR 0 to 5.23, 10 ch). — [report.pdf](../../faceless-dessert-research/report.pdf) p.12; [buyer-audience-report.pdf](../../faceless-dessert-research/buyer-audience-report.pdf) p.5
- Subscriber conversion, my 28 day recomputation (measured, single window, small n): AI choice question 1.31 (5 ch), AI country / character 1.09 (6), AI glass / ASMR cutting 1.74 (7), AI fantasy / machines 4.14 (2), real hands only recipe 1.33 (21), real hands + on screen text 1.36 (11), real ASMR baking 3.53 (4), real cake / satisfying compilation 4.63 (3), real process / miniature 1.10 (2). All AI 1.40 (20 ch) vs all real 1.49 (41 ch). This conflicts with the report's ranking for cake compilations (0.00 in the report vs 4.63 here, n=3 driven by @TastyPlus 10.16 and @MinteaCakes 4.63); the report uses far more channel months and should be preferred. — [accounts.csv](../../faceless-dessert-research/data/accounts.csv); contradicted by [report.pdf](../../faceless-dessert-research/report.pdf) p.12
- Channel weighted medians (median of each channel's median; measured) keep the same order on comments: AI choice question 0.79 comments per 1k, real hands only recipe 0.61, AI country 0.54, real cake 0.48, real ASMR 0.44, real hands + text 0.37, AI fantasy 0.33, AI glass 0.25, process / miniature 0.11. Likes per 1k: real ASMR 25.1, real cake 21.7, AI fantasy 18.7, real hands only 15.7, real hands + text 13.5, AI choice 8.7, AI glass 8.2, process 7.7, AI country 6.5. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Report: "Almost all AI wins are long form compilations of many 5 to 10 s clips (21 of 22 top AI videos)"; AI Shorts reach 10x only 0.7% of the time vs 2.7% for real Shorts. One AI channel got 5.34M views in a month and only 1,930 subs. — [report.pdf](../../faceless-dessert-research/report.pdf) p.1, p.8

### Inferences
- For comments per view, the two winners are AI choice question (long and short) and real hands only recipe long form. For likes per view, real ASMR baking and real cake Shorts win. For reach spikes, long AI country / choice / fantasy compilations win.
- AI glass / ASMR cutting, the most copied AI format, is the weakest AI format on comments (0.27 per 1k) and breakouts (12.0% at 3x). It is a saturated "watch only" format.
- Process / miniature gets views and 10x spikes but the lowest comments (0.13) and conversion (0.99 report): spectacle without conversation.

### Gaps
- No share, save or watch time data for any format; "share proxies" cannot be measured directly from YouTube public data.
- Format groups are assigned per channel, not per video, so a recipe channel's occasional compilation counts as "recipe".
- AI format groups rest on 5 to 7 channels each; one channel can move a group's numbers.

## Q3. Title and hook patterns with the highest comment rate and share proxies

### Takeaway
Titles that name an obstacle removed or a count ("3 ingredients", "no oven", "without mixer / gelatin / eggs", "in 5 minutes") have the highest breakout rates for real recipes (18% to 29% at 3x vs 13% baseline) and, for "without X" and "no oven", the highest comment rates of any recipe pattern (0.94 and 0.75 per 1k vs 0.45). For AI, compilations / hours, country, numbered parts and "which would you choose" questions lead (22.7% to 41.7% at 3x). "POV" titles have by far the highest comment rate (3.07 per 1k) but come from only 5 AI channels. Hashtags and emoji go with lower breakout rates.

### Cited Findings
Title pattern vs outcome, core YouTube recent uploads, all formats (measured, in-house dataset; regex on title, multi language where practical; "with" vs "without" the pattern) — [videos.csv](../../faceless-dessert-research/data/videos.csv)

| Title pattern | Uploads (channels) | % at 3x with / without | % at 10x with / without | Comments /1k with / without | Likes /1k with / without |
|---|---|---|---|---|---|
| Ingredient count ("3 ingredients") | 51 (17) | 29.4% / 14.1% | 11.8% / 3.5% | 0.37 / 0.46 | 10.8 / 13.5 |
| Compilation / hours / "best of" | 171 (29) | 25.2% / 13.8% | 8.2% / 3.4% | 0.36 / 0.46 | 7.8 / 13.7 |
| "AI" in title | 603 (24) | 23.6% / 12.9% | 6.3% / 3.2% | 0.40 / 0.46 | 8.5 / 14.7 |
| Part / episode number | 128 (14) | 23.4% / 14.0% | 5.5% / 3.6% | 0.36 / 0.46 | 6.9 / 13.8 |
| Country / world / flag | 403 (48) | 22.8% / 13.4% | 7.0% / 3.3% | 0.35 / 0.47 | 7.0 / 14.5 |
| Which / choose / would you / pick | 396 (23) | 22.7% / 13.5% | 5.6% / 3.4% | 0.55 / 0.45 | 9.6 / 14.0 |
| Minutes ("in 5 minutes") | 166 (35) | 21.1% / 14.0% | 7.2% / 3.5% | 0.40 / 0.46 | 10.7 / 13.6 |
| Question mark (? ？ ؟) | 530 (51) | 20.2% / 13.5% | 5.7% / 3.4% | 0.45 / 0.46 | 10.7 / 14.1 |
| "Without / no" + mixer, gelatin, eggs, cream etc. | 61 (13) | 19.7% / 14.2% | 6.6% / 3.6% | 0.94 / 0.45 | 12.5 / 13.5 |
| No oven / no bake / without oven | 228 (30) | 18.0% / 14.0% | 7.5% / 3.4% | 0.75 / 0.44 | 14.0 / 13.4 |
| Any digit | 1,103 (95) | 17.9% / 13.2% | 5.0% / 3.2% | 0.37 / 0.49 | 9.6 / 15.0 |
| ASMR | 1,152 (36) | 17.7% / 13.1% | 4.5% / 3.3% | 0.41 / 0.46 | 10.0 / 15.0 |
| Recipe word (multi language) | 751 (61) | 15.3% / 14.0% | 4.5% / 3.4% | 0.52 / 0.45 | 11.9 / 14.0 |
| Easy / simple / quick | 696 (59) | 15.1% / 14.1% | 4.3% / 3.5% | 0.50 / 0.44 | 12.8 / 13.5 |
| Viral / trending / TikTok | 93 (25) | 15.1% / 14.2% | 1.1% / 3.7% | 0.64 / 0.45 | 19.3 / 13.3 |
| POV | 57 (5) | 14.0% / 14.2% | 3.5% / 3.6% | 3.07 / 0.45 | 17.1 / 13.4 |
| Emoji | 2,043 (79) | 13.8% / 14.6% | 3.3% / 3.9% | 0.42 / 0.48 | 12.5 / 13.9 |
| Glass / crystal | 346 (18) | 13.6% / 14.3% | 4.9% / 3.5% | 0.42 / 0.46 | 11.9 / 13.7 |
| Satisfying | 604 (33) | 12.9% / 14.4% | 2.7% / 3.7% | 0.34 / 0.46 | 9.5 / 14.1 |
| Christmas / holiday | 193 (40) | 12.4% / 14.3% | 0.5% / 3.7% | 0.78 / 0.45 | 21.0 / 13.1 |
| 3+ hashtags | 559 (42) | 10.7% / 14.7% | 2.0% / 3.8% | 0.42 / 0.46 | 19.1 / 12.9 |
| Any hashtag | 1,154 (70) | 10.6% / 15.4% | 2.0% / 4.1% | 0.32 / 0.49 | 15.1 / 12.9 |
| Healthy / protein / sugar free | 73 (15) | 9.6% / 14.3% | 4.1% / 3.6% | 0.69 / 0.45 | 11.2 / 13.5 |
| Ramadan / Eid | 20 (7) | 5.0% / 14.3% | 5.0% / 3.6% | 0.62 / 0.45 | 29.6 / 13.4 |

Within subsets (measured, in-house dataset):
- Real footage only: ingredient count 29.4% at 3x / 11.8% at 10x (51 uploads, 17 ch) vs 12.9% / 3.1% without; minutes 21.1% / 7.5%; "without X" 19.7% / 6.6% with 0.94 comments per 1k; no oven / no bake 18.0% / 7.5% with 0.75 comments per 1k (vs 0.44 without); question mark 16.1% but only 0.17 comments per 1k; 3+ hashtags 11.1% vs 13.4%; satisfying 11.8%; Christmas / holiday 9.1% at 3x, 0.0% at 10x, but 27.7 likes per 1k and 0.63 comments per 1k. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- AI only: compilation / hours 41.7% at 3x / 14.3% at 10x (84 uploads, 18 ch); country / world / flag 27.1% / 8.6% (244, 16 ch); part number 24.4% / 5.7%; "AI" in title 24.0% vs 11.3% without; which / choose 22.7% / 5.6% with 0.57 comments per 1k vs 0.38 without; question mark 21.4% with 0.52 comments per 1k vs 0.39; any hashtag 9.3% vs 20.5% without; satisfying 13.7% vs 19.6%; glass / crystal 14.9% vs 18.8%; Christmas AI titles 1.23 comments per 1k (61 uploads). — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Title length (measured): up to 30 characters 14.1% at 3x, 0.26 comments per 1k; 31 to 50 chars 11.5%, 0.42; 51 to 70 chars 14.3%, 0.52; 71 to 100 chars 15.8%, 0.47. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Report title findings: question titles 21.7% at 3x vs 13.3%; country / world series 24.4% vs 13.7%; ingredient count 18.2% vs 14.1%; minutes 20.2% vs 14.0%; hashtag stuffed 10.6% vs 15.4%; "POV" 3.07 comments per 1k vs 0.45 (n=57); "no oven / no bake" 0.68 vs 0.44; "viral / trending" 0.64 vs 0.45. Small differences from my table come from different regex lists. — [report.pdf](../../faceless-dessert-research/report.pdf) p.1, [buyer-audience-report.pdf](../../faceless-dessert-research/buyer-audience-report.pdf) p.6
- The two biggest breakouts in the sample are obstacle removal titles on ~12k sub channels: "No Cooking!No Baking! just mix and surprise your friends|Strawberry Dessert Recipe" (@saminasquickrecipes9186, 12,600 subs, 1,431,654 views, 1,455x channel median, 318 s) and "Just 3 ingredients easy dessert recipe in 10 minutes! No oven! No gelatin! No cornstarch!" (@RecipeRevamp, 11,600 subs, 1,520,204 views, 1,319x, 315 s). The same @saminasquickrecipes9186 formula repeated: "No Cooking!No Baking!Just mix..." mango 534,945 views (544x) and "No Cheese!No Cream! No Baking!" 327,557 (333x). — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Highest comment rate videos with 20k+ views (measured): AI "POV / which would you choose" titles from @BearASMRStudio (6,530 subs): "POV: Which Christmas Room Would You Choose?" 5.52 comments per 1k; "POV: Which Grandma's Food Would You Choose?" 4.41; "POV: You're a kid again. Pick your school lunch. Part 4" 3.11; "Which World's Christmas Sweets Would You Choose?" 2.66. Real: @ayahabib167 Arabic "childhood sweets, simplest old style sweets, ready in 10 minutes" 1.43M views, 4.54 comments per 1k; @Safert_Altabkh Arabic homemade ice cream 3.53; @Mydeliciousrecipesss "No oven, no scale! The best chocolate cake in the world you have to try!" 1.48M views, 2.36 per 1k; @cakelegend "Revealing The Secret To PERFECT Buttercream Every Time" 2.10. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- TikTok snippets (reported, partial): an AI "which is AI?" challenge clip had 4,104 likes and 1,457 comments (@aismr.cherry); Dubai chocolate recipe clips with the full recipe in the caption 91.5K likes / 1,041 comments (@themahimmakes); a review 471.5K likes / 6,847 comments (@jannanickofficial). — [videos.csv](../../faceless-dessert-research/data/videos.csv) TikTok rows; [report.pdf](../../faceless-dessert-research/report.pdf) p.5

### Inferences
- Comment drivers split into two kinds: (a) a choice or POV prompt that invites a one word answer (AI channels; high comment rate, low recipe intent per the buyer report), and (b) an obstacle removal promise ("no oven", "without gelatin") that invites questions and substitutions (real recipes; the comment pattern most likely to mean "recipe please").
- Breakout and comment rate do not always move together: ingredient count and compilation titles spike views but sit below average on comments per 1k; "without X" and "no oven" lift both.
- Share proxy: with shares unavailable, the closest available proxies are the 10x rate (spread beyond the subscriber base) and likes per 1k. On that basis the strongest real title elements are ingredient count (11.8% at 10x) and no oven (7.5%); for AI, compilation (14.3%) and country (8.6%).

### Gaps
- No comment text (YouTube bot check not bypassed), so "comments per 1k" cannot be split into recipe questions, AI accusations or answers to a choice prompt.
- Shares, saves and replays unavailable on YouTube; TikTok / Instagram share counts not captured.
- Several patterns have small n (ingredient count 51 uploads, "without X" 61, POV 57 from 5 channels, Ramadan 20), so the rates are directional.

## Q4. Duration buckets vs breakout rate and engagement

### Takeaway
On YouTube the best breakout buckets are 1.5 to 3 minutes (18.9% at 3x; Shorts of that length 21.3%) and 10 to 30 minutes (20.7% at 3x, 7.1% at 10x, highest median views 38.6k). Under 60 s, 16 to 30 s is the best bucket (13.2%). Comments per 1k rise with length up to 3 to 10 min (0.63) then fall. For AI, longer is clearly better: 10 to 30 min and 30 min+ AI uploads hit 30% to 32% at 3x and 11% to 12% at 10x, while AI under 60 s rarely reaches 10x.

### Cited Findings
Duration vs outcome, core YouTube recent uploads (measured, in-house dataset; matches report.pdf p.4 to 5) — [videos.csv](../../faceless-dessert-research/data/videos.csv)

| Length | Uploads | Median views | % at 3x | % at 10x | Likes /1k | Comments /1k | ER % |
|---|---|---|---|---|---|---|---|
| 0 to 15 s | 196 | 4,361 | 11.2% | 2.0% | 15.0 | 0.13 | 1.53 |
| 16 to 30 s | 410 | 7,466 | 13.2% | 2.0% | 11.9 | 0.26 | 1.27 |
| 31 to 45 s | 266 | 8,404 | 9.0% | 1.5% | 15.1 | 0.30 | 1.58 |
| 46 to 60 s | 318 | 9,288 | 10.4% | 2.5% | 21.2 | 0.31 | 2.18 |
| 61 to 90 s | 304 | 12,411 | 8.2% | 2.0% | 15.8 | 0.39 | 1.67 |
| 1.5 to 3 min | 673 | 13,616 | 18.9% | 4.6% | 15.1 | 0.40 | 1.57 |
| 3 to 10 min | 1,607 | 20,159 | 14.8% | 3.7% | 12.8 | 0.63 | 1.38 |
| 10 to 30 min | 382 | 38,600 | 20.7% | 7.1% | 15.8 | 0.57 | 1.68 |
| 30 min + | 480 | 14,470 | 15.0% | 4.0% | 9.5 | 0.34 | 0.99 |

- 1.5 to 3 min split (measured): Shorts of that length 235 uploads, median 53,191 views, 21.3% at 3x, 3.0% at 10x, 21.1 likes per 1k, ER 2.20%; long form of that length 438 uploads, 9,040 views, 17.6%, 5.5%, 10.2 likes per 1k. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- AI by length (measured): 0 to 15 s 10.7% at 3x / 0.0% at 10x; 16 to 30 s 12.6% / 0.6% (but 0.54 comments per 1k); 31 to 45 s 2.3% / 0%; 1.5 to 3 min 23.7% / 7.7%; 3 to 10 min 20.4% / 5.5%; 10 to 30 min 30.3% / 12.1% (33 uploads); 30 min+ 31.9% / 11.1% (72 uploads). — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Real by length (measured): 0 to 15 s 11.8% / 4.3%; 16 to 30 s 13.6% / 3.0%; 46 to 60 s 10.8% / 2.6% with 20.8 likes per 1k; 61 to 90 s 6.9% / 1.0% (weakest); 1.5 to 3 min 15.5% / 2.5% with 20.8 likes per 1k and ER 2.20%; 3 to 10 min 13.5% / 3.2% with 0.66 comments per 1k (highest); 10 to 30 min 19.8% / 6.6%, median 42,616 views, 0.59 comments per 1k; 30 min+ 12.0% / 2.7%. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Report recommendation: YouTube Shorts 16 to 30 s main, 1.5 to 3 min "mini recipe" Shorts second; long form 8 to 15 min compilation or full recipe, 3 to 6 min single recipe; TikTok 15 to 30 s (reported), Instagram Reels 15 to 30 s (reported), Facebook Reels 20 to 45 s (reported, thin). — [report.pdf](../../faceless-dessert-research/report.pdf) p.7 to 8

### Inferences
- 61 to 90 s is a dead zone for real footage on YouTube (6.9% at 3x): either keep Shorts tight (16 to 30 s) or go to a full 1.5 to 3 min mini recipe.
- For AI, single clips under a minute convert poorly into breakouts; the evidence favours stitching AI clips into 10 min+ compilations for YouTube and using short AI clips as Shorts / Reels teasers.

### Gaps
- No retention or average view duration data, so length effects cannot be separated from topic and channel effects.
- Duration buckets for TikTok, Instagram, Facebook and X are not measured in this dataset (reported guidance only).

## Q5. Sub-niches ranked by engagement and by competition

### Takeaway
By comments per 1k, the conversation niches are Dubai chocolate / pistachio / kunafa (0.89 to 0.94), Middle Eastern sweets (0.75 to 0.89), Christmas / holiday baking (0.79), cupcakes (0.77), no bake / dessert cups (0.71 to 0.74) and cheesecake (0.71). By likes per 1k, tiramisu (33.2) and cupcakes (25.3) lead. Glass / crystal is the most AI dominated niche (86% AI uploads) with middling engagement (0.42 comments per 1k, 11.9 likes per 1k). No bake / dessert cups combines high comments with a high 10x rate (6.3%) and zero AI competition in the sample.

### Cited Findings
Sub-niches by title keyword (multi language), core YouTube recent uploads (measured, in-house dataset; my keyword lists, so counts differ slightly from the report). "Channels >= 20%" = channels where the niche is at least 20% of recent uploads (a competition proxy). — [videos.csv](../../faceless-dessert-research/data/videos.csv)

| Sub-niche | Uploads | Channels with any | Channels >= 20% | AI share of uploads | Median x channel normal | % at 3x | % at 10x | Median views | Likes /1k | Comments /1k | ER % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dubai chocolate / pistachio / kunafa | 48 | 21 | 0 | 6% | 1.00 | 16.7% | 8.3% | 17,574 | 23.2 | 0.94 | 2.45 |
| Christmas / holiday baking | 177 | 40 | 6 | 32% | 0.92 | 13.6% | 1.1% | 11,790 | 21.3 | 0.79 | 2.30 |
| Cupcakes | 44 | 22 | 0 | 11% | 0.87 | 13.6% | 2.3% | 10,911 | 25.3 | 0.77 | 2.61 |
| Middle Eastern sweets | 56 | 15 | 2 | 0% | 1.00 | 10.7% | 0.0% | 3,773 | 25.1 | 0.75 | 2.76 |
| No bake / dessert cups | 224 | 32 | 6 | 0% | 0.96 | 16.5% | 6.3% | 13,492 | 14.4 | 0.71 | 1.45 |
| Cheesecake | 164 | 28 | 4 | 0% | 1.00 | 12.2% | 3.1% | 21,131 | 21.7 | 0.71 | 2.29 |
| Healthy / protein | 83 | 20 | 3 | 5% | 0.75 | 9.6% | 3.6% | 9,919 | 11.2 | 0.69 | 1.17 |
| Cookies / brownies | 212 | 44 | 7 | 6% | 1.03 | 16.0% | 4.3% | 23,340 | 20.8 | 0.61 | 2.17 |
| Chocolate (general) | 511 | 62 | 15 | 1% | 1.04 | 12.1% | 2.0% | 19,729 | 17.4 | 0.55 | 1.80 |
| Caramel | 42 | 25 | 0 | 0% | 0.97 | 11.9% | 7.1% | 19,131 | 18.7 | 0.54 | 1.92 |
| Cake decorating | 363 | 21 | 10 | 1% | 1.04 | 12.1% | 2.8% | 14,836 | 15.0 | 0.47 | 1.51 |
| Jelly / pudding / panna cotta | 127 | 45 | 2 | 6% | 1.08 | 15.0% | 4.7% | 11,308 | 20.3 | 0.46 | 2.06 |
| Tiramisu | 53 | 20 | 2 | 0% | 1.05 | 13.2% | 3.8% | 11,668 | 33.2 | 0.44 | 3.48 |
| Glass / crystal | 354 | 23 | 10 | 86% | 1.00 | 13.8% | 4.8% | 4,241 | 11.9 | 0.44 | 1.27 |
| Macaron / meringue | 65 | 11 | 1 | 9% | 1.07 | 12.3% | 1.5% | 7,960 | 18.1 | 0.39 | 1.82 |
| Mug / microwave | 20 | 8 | 0 | 0% | 1.15 | 15.0% | 5.0% | 149,198 | 8.7 | 0.39 | 0.92 |
| Strawberry | 70 | 29 | 0 | 19% | 1.07 | 11.4% | 2.9% | 9,781 | 14.9 | 0.35 | 1.52 |
| Candy / gummy | 44 | 14 | 1 | 27% | 1.00 | 22.7% | 4.5% | 8,729 | 7.4 | 0.32 | 0.76 |
| Mochi / daifuku / rice cake | 42 | 14 | 1 | 17% | 0.98 | 14.3% | 0.0% | 61,425 | 9.4 | 0.28 | 1.01 |
| Ice cream / frozen | 113 | 34 | 1 | 20% | 1.00 | 12.4% | 3.5% | 24,000 | 8.0 | 0.28 | 0.82 |
| Donut | 23 | 18 | 0 | 9% | 0.95 | 17.4% | 13.0% | 43,488 | 16.2 | 0.28 | 1.64 |
| Indian sweets | 33 | 8 | 1 | 0% | 0.83 | 3.0% | 0.0% | 49,899 | 4.8 | 0.27 | 0.55 |
| Fruit cutting / fruit dessert | 268 | 49 | 7 | 60% | 1.03 | 16.0% | 4.1% | 4,285 | 11.8 | 0.27 | 1.27 |
| Matcha | 21 | 14 | 0 | 10% | 0.87 | 0.0% | 0.0% | 29,631 | 20.3 | 0.95 | 2.04 |

- Report sub-niche figures (median views vs channel normal, n uploads / channels): tiramisu 1.15x (50, 18 ch), cake decorating 1.04x (351, 17), chocolate 1.03x (493, 58), cookies / brownies 1.02x (199, 43), cheesecake 1.00x (160, 27), mochi 1.00x (21, 9), ice cream 1.00x (107, 30), Middle Eastern sweets 1.00x (87, 13), no bake / dessert cups 0.99x (187, 38; 18.7% at 3x, highest), jelly / pudding 0.98x (76, 33), glass / crystal 0.98x (346, 18), Dubai chocolate / pistachio / kunafa 0.91x (54, 20), Indian sweets 0.83x (35, 7). — [report.pdf](../../faceless-dessert-research/report.pdf) p.13 to 14
- Report comments per 1k by topic: Dubai chocolate / pistachio / kunafa 0.89, Middle Eastern sweets 0.89, no bake / dessert cups 0.74, cheesecake 0.71, cookies / brownies 0.61, chocolate 0.55, tiramisu 0.50, glass / crystal 0.42, ice cream / Indian sweets 0.27. — [buyer-audience-report.pdf](../../faceless-dessert-research/buyer-audience-report.pdf) p.6
- Proof of ceiling per niche, biggest videos in the core sample (measured): ice cream "Ice Cream Without A Machine" @table_diary 209.9M views; jelly "Perfect Pudding" @table_diary 65.7M and "Amazing Rainbow Jelly" miniature @MiniatureCookingIdeas 59.4M (158x lifetime average); tiramisu @table_diary 58.9M, "6-ingredients Tiramisu Recipe Anyone Can Make" @dishedit 4.05M (101.5x lifetime average on a 112k channel); cheesecake Japanese 3 ingredient / no cream cheesecakes @syuncooking 5.71M and @bakubacook 5.79M; no bake "9 Quick and Easy NO BAKE Fruit Dessert Cups" @eazyandyummy 7.19M (31x); Dubai / pistachio "3-Ingredient Pistachio Ice Cream" @TheCookingFoodie 2.61M, "Making the Dubai Kunafa Chocolate Bar from SCRATCH" @indiciouskitchen 1.48M (42x on a 36.6k channel); Middle Eastern Arabic "3 ingredients only" sweet @Nadiaelsayed 10.1M; mug / microwave Japanese "3 ingredients, microwave raw chocolate cake" @syuncooking 3.99M; mochi @Lynkam 4.8M; cake decorating miniature watermelon cake @MiniatureCookingIdeas 113.8M. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Report: "Do not bet the account on Dubai chocolate alone: sub niche median 0.91x; FIX says interest peaked Jan 2026". — [report.pdf](../../faceless-dessert-research/report.pdf) p.10
- Seasonality (report): December top Shorts were cookies, gingerbread, hot chocolate; Ramadan 2027 expected around 8 Feb 2027; Arabic "حلويات رمضان" titles. — [report.pdf](../../faceless-dessert-research/report.pdf) p.13

### Inferences
- Best balance of engagement and low competition in this sample: no bake / dessert cups (high comments, 6.3% at 10x, no AI uploads, only 6 channels make it a focus), cheesecake (0.71 comments, 21k median views, 4 focus channels), Middle Eastern sweets (high likes and comments, only 2 focus channels, but low median views outside the two huge Arabic channels).
- Tiramisu earns the most likes per view and the report's best reach (1.15x) but only average comments: a reach niche more than a conversation niche.
- Glass / crystal and fruit cutting are crowded with AI (86% and 60% of uploads) and are below average on comments; a new AI glass channel would be competing in the most saturated lane.
- Matcha, cupcakes, caramel and donut have high per view engagement or 10x rates but small n (20 to 44 uploads), so they are leads, not conclusions.

### Gaps
- Competition here is measured only inside the 105 channel sample; it is not a platform wide count of channels per niche.
- Keyword matching misses untitled or vague titles and some languages (for example Thai, Vietnamese).
- No search volume data in the dataset (only the report's reported FIX note on Dubai chocolate).

## Q6. Language and region effects

### Takeaway
Arabic language real recipe channels have the highest engagement per view of any large language group (22.7 likes per 1k, 0.72 comments per 1k, ER 2.40%, 28.7k median views) and include the two biggest typical upload channels among dessert recipe channels (@Nadiaelsayed 660,861 and @ayahabib167 655,185 median views). Japanese and Korean real channels get the biggest typical views (85k and 50k) with average engagement and low comments (Korean 0.26 per 1k). English AI channels have the highest breakout rate (19.8% at 3x) but the lowest engagement (9.2 likes per 1k, ER 0.95%).

### Cited Findings
By first listed account language, core YouTube recent uploads (measured, in-house dataset) — [videos.csv](../../faceless-dessert-research/data/videos.csv), [accounts.csv](../../faceless-dessert-research/data/accounts.csv)

| Language (AI / real) | Uploads | Channels | Median views | % at 3x | % at 10x | Likes /1k | Comments /1k | ER % |
|---|---|---|---|---|---|---|---|---|
| English, real | 1,604 | 35 | 10,938 | 12.2% | 3.3% | 16.1 | 0.53 | 1.70 |
| English, AI | 785 | 17 | 4,336 | 19.8% | 5.2% | 9.2 | 0.43 | 0.95 |
| Arabic, real | 535 | 12 | 28,720 | 12.2% | 1.7% | 22.7 | 0.72 | 2.40 |
| No words (AI) | 334 | 7 | 4,241 | 12.9% | 3.6% | 10.5 | 0.37 | 1.10 |
| Japanese, real | 380 | 8 | 100,330 | 12.6% | 3.4% | 17.0 | 0.38 | 1.75 |
| Korean, real | 336 | 7 | 49,880 | 17.0% | 4.8% | 13.6 | 0.26 | 1.40 |
| Indonesian, real | 240 | 5 | 38,257 | 16.3% | 2.5% | 13.0 | 0.60 | 1.32 |
| Turkish, real | 96 | 2 | 31,498 | 7.3% | 2.1% | 7.9 | 0.12 | 0.80 |
| Italian, real | 96 | 2 | 34,221 | 11.5% | 1.0% | 14.2 | 0.32 | 1.45 |
| Portuguese, real | 48 | 1 | 49,657 | 14.6% | 4.2% | 37.9 | 0.97 | 3.87 |
| Urdu, real | 48 | 1 | 16,225 | 37.5% | 18.8% | 7.0 | 0.26 | 0.73 |

- By region (measured): UK 3 channels, 31,778 median views, 20.1% at 3x, 6.9% at 10x, 29.4 likes per 1k, 0.81 comments per 1k, ER 3.12% (best engagement of any region with 3+ channels); Canada 6 ch, 22.9 likes per 1k, 0.72 comments, ER 2.38%; Egypt 3 ch, 131,136 median views, 20.8 likes, 0.72 comments; Gulf 3 ch, 19.4% at 3x, 20.0 likes, 0.54 comments; US 17 ch, 11,212 views, 7.4 likes per 1k, 0.37 comments, ER 0.80% (lowest of the large regions); South Korea 10 ch, 37,686 views, 17.8% at 3x, 0.27 comments; Japan 10 ch, 67,809 views, 0.47 comments; Turkey 3 ch, 4.9% at 3x, 0.09 comments. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Subs per 1k (28d) by language (measured, small n): Arabic 1.71 (9 ch), English 1.37 (32), no words 1.92 (7), Japanese 1.40 (4), Indonesian 2.08 (2), Turkish 0.30 (2), Korean 0.45 (1). — [accounts.csv](../../faceless-dessert-research/data/accounts.csv)
- Report: "Arabic dessert channels have the biggest typical views in our sample (661K and 655K per upload)"; Gulf buyers are a target (25% of followers recommended), but Saudi buyers mostly pay with mada (~93% of Saudi card payments, reported), which global ebook platforms may not support. — [buyer-audience-report.pdf](../../faceless-dessert-research/buyer-audience-report.pdf) p.1 to 2
- Note: two face on creator / non dessert channels have higher typical views (@FunxRinCooking 2.4M, @msshiandmrhe 1.13M) but are excluded from the core sample. — [accounts.csv](../../faceless-dessert-research/data/accounts.csv)

### Inferences
- An Arabic (or bilingual Arabic / English) real recipe channel is the strongest engagement play in this dataset, and Arabic appears 6 times in the top 25 composite.
- US English real channels in this sample have low likes per view; the UK and Canada channels sampled engage far better, which suggests the US numbers are dragged down by a few large generic channels (@yummy2555, @EasyCakesDecoratingIdeas) rather than a US audience effect.
- Language free AI ("none") travels across regions but engages below English AI on comments.

### Gaps
- Account language is labelled per channel, not per video; bilingual channels are assigned their first language.
- Audience geography (where viewers are) is unavailable; region is the channel's location.
- Arabic, Japanese, Korean have 7 to 12 channels each; Portuguese and Urdu are single channels.

## Q7. Small account breakouts: 20 strongest examples and what they share

### Takeaway
In the sample, 19 of the 20 strongest breakouts on channels under 10k subs are AI (the exception is a Turkish recipe Short). The 20 strongest under 10k examples are almost all long form AI "which would you choose" / country / glass compilations (2 to 66 min) or 24 to 57 s AI choice Shorts, mostly from channels 280 to 525 days old, and over half are not dessert themed (beds, sinks, toast, food machines). They spike views (155k to 5.6M) but with low likes (2 to 16 per 1k) and very low follower conversion. The strongest real recipe breakouts on small channels sit just above 10k subs and are all obstacle removal titles ("No Cooking! No Baking!", "Just 3 ingredients ... No oven!").

### Cited Findings
Under 10k subscriber channels in the YouTube sample (measured, in-house dataset): 21 dessert or food channels, 938 recent uploads; 16.0% at 3x, 5.0% at 10x, but only 1.6% reached 100k views. Breakout uploads (3x+) on these channels: 20% Shorts vs 42% of all their uploads; median duration 161 s vs 101 s. 3x rate by format on small channels: process / miniature 26.0%, AI choice 20.8%, AI fantasy 18.1%, AI country 17.0%, real ASMR 14.6%, AI glass 10.4%, real hands + on screen text 5.5%. — [videos.csv](../../faceless-dessert-research/data/videos.csv), [accounts.csv](../../faceless-dessert-research/data/accounts.csv)

20 strongest under 10k examples (ranked by views among uploads at 3x+; max 3 per channel; "multiple" = recent outlier score where available, else multiple of the channel's lifetime average; subscriber counts are as of collection, not at posting) — [videos.csv](../../faceless-dessert-research/data/videos.csv)

| # | Channel (subs, age) | Format group | Title (shortened) | Length | Views | Multiple | Dessert title? |
|---|---|---|---|---|---|---|---|
| 1 | @AnnaAIASMR (3,860; 425 d) | AI choice question | "Which Makeup Bed Would You Choose?" | 26 s Short | 5,637,541 | 185x lifetime avg | No |
| 2 | @AI_Verse_ASMR (2,110; 424 d) | AI choice question | Japanese: "free food machine ... which rice bowl will you eat?" | 24 s Short | 1,886,353 | 91x lifetime avg | No (food) |
| 3 | @AuryxAsmr (3,280; 2,306 d) | AI glass / ASMR cutting | "2 MINUTES OF GLASS FRUIT CUTTING ASMR COMPILATION" | 129 s | 1,319,774 | 106x lifetime avg | Yes |
| 4 | @CreativeASMRAi (8,790; 520 d) | AI glass / ASMR cutting | "Which Sink Would You Wash Your Hands In? (chocolate, honey, orange)" | 280 s | 957,882 | 69x lifetime avg | No |
| 5 | @Fruitfulaii (7,700; 488 d) | AI choice question | "Which Sink Would You Wash Your Hands In?" | 143 s | 842,206 | 32.1x recent | No |
| 6 | @Top_Notch_ASMR (7,580; 483 d) | AI country / character | "Over 100 Country Flags Spread On Toast And Squeezed As Your Toothpaste" | 18 min | 755,691 | 15.7x lifetime avg | No |
| 7 | @CreativeASMRAi | AI glass / ASMR cutting | "Satisfying Toast Spread Compilation in 8K" | 486 s | 714,624 | 51.7x lifetime avg | No |
| 8 | @CreativeASMRAi | AI glass / ASMR cutting | "Crushing 50+ Tiny Things on Toast" | 485 s | 589,917 | 42.7x lifetime avg | No |
| 9 | @SensoryOddities (2,730; 525 d) | AI choice question | "Which bed will you sleep in tonight?" | 57 s Short | 385,259 | 30.2x lifetime avg | No |
| 10 | @Fruitfulaii | AI choice question | "Choose One Dessert Drawer" | 486 s | 346,989 | 13.2x recent | Yes |
| 11 | @Fruitfulaii | AI choice question | "Choose one food drawer" | 18 min | 346,173 | 13.2x recent | No |
| 12 | @Top_Notch_ASMR | AI country / character | "100+ Country Flags Spread On Toast..." | 18 min | 320,144 | 6.7x lifetime avg | No |
| 13 | @AI_Verse_ASMR | AI choice question | Japanese: "bread championship ... which one are you?" | 24 s Short | 313,323 | 15.1x lifetime avg | No |
| 14 | @AnnaAIASMR | AI choice question | "12 Tapping On Wet & Dry Fruit Beds" | 101 s | 309,430 | 10.2x lifetime avg | No |
| 15 | @DreamMelts_ASMR (7,700; 498 d) | AI glass / ASMR cutting | "All Glass Food ASMR Compilation (1 Hour)" | 65 min | 276,511 | 83.0x recent | No |
| 16 | @CloudNineASMR-adnb (2,070; 517 d) | AI glass / ASMR cutting | "1 HOUR SATISFYING CUTTING GLASS FRUITS ASMR" | 67 min | 273,351 | 24.1x lifetime avg | Yes |
| 17 | @BearASMRStudio (6,530; 3,160 d) | AI country / character | "POV: Which World Street Food Would You Pick?" | 129 s | 229,014 | 25.7x recent | No |
| 18 | @tugcekitchen (4,400; 2,298 d) | Real hands + on screen text (Turkish) | "Deep freezer recipes series Part-18 (apple cookie)" | 12 s Short | 181,817 | 80.1x lifetime avg | Yes |
| 19 | @lolysasmr1 (1,650; 2,091 d) | AI country / character | "Which Food Dispenser Would You Choose? AI ASMR Food Compilation" | 505 s | 167,251 | 20.8x lifetime avg | No |
| 20 | @DreamKitchenLab (1,150; 280 d) | AI fantasy / machines | "Making Korean Hwachae with GLASS Fruits" | 338 s | 155,264 | 217.5x recent | No |

Left out to keep one row per idea: @tugcekitchen baby food Short 252,076 views (not dessert), further @AI_Verse_ASMR, @BearASMRStudio, @DreamMelts_ASMR rows.

Real recipe breakouts on channels just above 10k (10k to 100k subs; measured) — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- @saminasquickrecipes9186 (12,600): "No Cooking!No Baking! just mix and surprise your friends | Strawberry Dessert Recipe", 318 s, 1,431,654 views, 1,455x recent median; also mango version 534,945 (544x) and custard jelly "No Cheese!No Cream! No Baking!" 327,557 (333x).
- @RecipeRevamp (11,600): "Just 3 ingredients easy dessert recipe in 10 minutes! No oven! No gelatin! No cornstarch!", 315 s, 1,520,204 views, 1,319x.
- @KeepitEasyAndTastywithElena (94,600): "Just Mix & Chill! Easy No-Bake Dessert With Chocolate" 526,423 (30.4x); "Quick No-Bake Mini Desserts - No Eggs, No Gelatin!" 486,658 (28.3x); "Just Mix, Chill & Enjoy! 2 Easy No-Bake Desserts in 10 Minutes" 477,870 (27.7x).
- @indiciouskitchen (36,600): "Making the Dubai Kunafa Chocolate Bar from SCRATCH" 1,482,102 (42.2x lifetime avg); "Quick & Easy Arabian Bread Pudding" Short 1,547,641 (44.1x).
- @with.bushra (69,300, Arabic): "حلا سهل ولذيذ جدا" (very easy, tasty sweet) 1,482,237 (70.5x lifetime avg); "4 easy sweet recipes" 41,652 (33x recent).
- @fofzkitchen8687 (17,100, Arabic): "Ramadan sweets | semolina triangles" Short 11 s, 2,002,627 (163.8x lifetime avg).
- @nahelworld1932 (35,300, Arabic): iced coffee Short 2,170,759 (71.9x).
- @Baking_Room (38,000): "Ultimate Pistachio Cake Recipe" 965 s, 88,197 (28.8x recent).
- @cakelegend (93,400): "Decorating 9 Cakes in LESS than an HOUR! | Unedited" 52 min, 6,533,680 (122.8x lifetime avg).
- @KurisamiASMR (10,900; 347 days; real ASMR with AI theme): "ASMR Cooking With AI: Making Full Crystal Veggie Ramen Bowl" 2,469,430 (72.6x lifetime avg); 4.59 subs per 1k (28d), the best young channel conversion in the sample.

Young channels (under 2 years, measured from accounts.csv 28 day window): best 28 day gains were @DreamDivePOV 2,000 subs (63,600 views per day), @FruitSlashASMR 800, @KurisamiASMR 700 (the only real footage young channel), @sz-asmr-lab 600, @Fruitfulaii 420; 17 of 18 young channels are AI. Report (multi month history): none of 18 young channels gained 10k in any month; best month 6,030 subs from 0.84M views (@fantasy_asmr_lab); @AnnaAIASMR 1,930 subs from 5.34M views. — [accounts.csv](../../faceless-dessert-research/data/accounts.csv), [report.pdf](../../faceless-dessert-research/report.pdf) p.11

What they have in common (measured patterns from the lists above):
- AI, long form compilations (2 to 67 min) or 24 to 57 s choice Shorts; titles built as a question or choice ("Which ... would you choose / pick", "Choose one ...", Japanese "どれ / あなたはどれ"), "100+ country flags", or "1 HOUR glass".
- Mostly young channels: 9 of the 13 channels in the table with a join date are 280 to 525 days old; 4 are older (@lolysasmr1 2,091 d, @tugcekitchen 2,298 d, @AuryxAsmr 2,306 d, @BearASMRStudio 3,160 d). Each hit sits far above a tiny channel median (median recent views 109 to 26,213).
- Low engagement per view on the hits: likes 0.9 to 15.2 per 1k, comments 0.05 to 1.37 per 1k.
- Many hits are not dessert at all (beds, sinks, makeup, toast spreads), so the breakout came from the AI choice / ASMR mechanic, not the dessert topic.
- Real recipe small channel hits share one title formula: an exclamation list of removed obstacles ("No Cooking! No Baking!", "No oven! No gelatin!", "Just Mix & Chill") plus a count or time ("3 ingredients", "10 minutes"), at 4 to 6 minutes long.

### Inferences
- Under 10k, an AI choice / country compilation channel is the format most likely to produce a 100k to 1M+ view spike in the first months, but the dataset shows those spikes convert to few subscribers (AnnaAIASMR: 5.34M views for 1,930 subs in a month, report).
- A real "no oven / no bake / just mix" channel showed the largest multiples in the whole dataset (1,319x, 1,455x) on ~12k sub channels, and that format also has above average comments, so it is the strongest evidence based route to breakouts that also build an audience.
- A hybrid "AI theme, real hands" approach (@KurisamiASMR) had the best young channel conversion (4.59 subs per 1k, 28d), but it is a single channel.

### Gaps
- Subscriber counts are current, not at the time of the hit; age is from join date.
- The sample has no real recipe YouTube channel under 10k subs in the core set except @tugcekitchen (Turkish) and @taybatworld4167 (Arabic, 2,240 subs, best: "Betty Crocker cake" 91,000 views, 28.4x), so "real under 10k" evidence is thin.
- The report's `small_account_early_hits.csv` and `breakouts_10x.csv` are not in this repo; my list is rebuilt from videos.csv.

## Q8. Data caveats

### Takeaway
The dataset is a YouTube dataset with a few snippets for other platforms. Shares and saves are missing everywhere; likes and comments exist for 2,586 of 6,873 rows. Conclusions for TikTok, Instagram, Facebook and X are reported, not measured.

### Cited Findings
- Platform coverage (measured): videos.csv has 6,854 YouTube rows, 14 TikTok rows and 5 Facebook rows; 0 Instagram and 0 X video rows. TikTok rows have likes and comments but no views (search snippet); Facebook rows have views or likes only. accounts.csv has 129 YouTube, 37 TikTok, 28 Instagram, 22 Facebook, 21 X accounts; non YouTube follower counts are graded "estimated / partial" (reported snapshots, some stale or ambiguous). — [videos.csv](../../faceless-dessert-research/data/videos.csv), [accounts.csv](../../faceless-dessert-research/data/accounts.csv)
- Shares: all 6,854 YouTube rows are "unavailable (YouTube does not show shares publicly)"; saves "unavailable (not public on YouTube)". — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Engagement coverage (measured): likes present for 2,586 rows, comments 2,577, engagement rate 2,570 ("measured (vidIQ)"); 4,287 rows have engagement "unavailable". Views are "measured (vidIQ exact)" for 6,336 rows and "YouTube display, rounded" for 518. — [videos.csv](../../faceless-dessert-research/data/videos.csv)
- Report limits: YouTube single video pages were blocked by a bot check, so comment text, exact upload times and video downloads were unavailable; pacing was judged from 4 sampled frames per video; TikTok / Instagram / Facebook / X were not directly accessible (blocked or behind logins); outlier score is only for recent uploads (uploads under 7 days old excluded from the median); dessert matching uses title keywords in 14 languages, so a few non dessert titles slipped in; vidIQ subscriber counts are rounded. — [report.pdf](../../faceless-dessert-research/report.pdf) p.3
- 10x flag: `is_breakout_10x` is True for 221 rows (180 rows on 75 channels after excluding face on, aggregator and non dessert channels); the report counts 103 dessert videos at 10x over 55 channels. — [videos.csv](../../faceless-dessert-research/data/videos.csv); [report.pdf](../../faceless-dessert-research/report.pdf) p.1
- Subscriber conversion: the report's 2.92 / 1.96 subs per 1k (real vs AI) uses `monthly_history` (not in this repo); the 28 day figure in accounts.csv gives 1.49 vs 1.40 (41 vs 20 channels) and is missing for 44 of 105 core channels. — [report.pdf](../../faceless-dessert-research/report.pdf) p.12; [accounts.csv](../../faceless-dessert-research/data/accounts.csv)
- Missing source files referenced by the reports (not in this repo): breakouts_10x.csv, small_account_early_hits.csv, video_content_analysis.csv, youtube_full_listing.csv, findings.json, content_findings.json, channel_labels.json, sources/web_research_log.md, charts. — [CLAUDE.md](../../CLAUDE.md)

### Inferences
- Any claim about "shares" in channel concepts must be labelled an assumption or rest on reported platform guidance; the nearest measured proxies are the 10x breakout rate and likes per 1k.
- Engagement medians lean toward uploads that had vidIQ pages (recent uploads plus each channel's all time top 10), which may inflate them slightly versus a random upload.

### Gaps
- No measured data at all for Instagram or X videos; Facebook and TikTok are a handful of snippets.
- No retention, watch time, saves, shares, traffic source or audience geography for any platform.
- Comment text unavailable, so comment intent (recipe question vs AI debate vs choice answer) is unknown.
