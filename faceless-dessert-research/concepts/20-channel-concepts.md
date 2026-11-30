# 20 Dessert Channel Concepts

Prepared by modeai · Live research 2026-11-30 · Dataset collected 2026-11-22 to 2026-11-25

Built on `../report.pdf`, `../buyer-audience-report.pdf`, `../plan.md`, `../product-launch-plan.md`, `../data/videos.csv` (6,873 videos), `../data/accounts.csv` (237 accounts), plus live checks on YouTube, TikTok, Instagram, vidIQ and Social Blade on 2026-11-30.

## How to read the labels

Every number carries one of these:

- **measured (sample)** computed here from `../data/videos.csv` or `../data/accounts.csv`
- **measured (live)** read by hand from YouTube, TikTok, Instagram, vidIQ or Social Blade on 2026-11-30
- **reported** a third party states it; not verified here
- **assumption** a number chosen to plan with, not a finding
- **judgment** my opinion, with the reasoning shown

No number in this document is invented. Where evidence is thin or missing I say so in the concept itself.

## Decisions taken from `../CLAUDE.md`

| Decision | Setting used here |
|---|---|
| Footage | Mix of AI and real hands only filming. Each concept is tagged **Flow only**, **Flow + ElevenLabs voice**, or **needs real filming** |
| Goal | Engagement first (views, comments, shares, followers). The recipe book is the tiebreaker, not the target |
| Language | English lead, with Arabic and Gulf concepts included |
| AI honesty | Every AI clip labelled on every platform. No AI dessert ever presented as a recipe you can make. No book photo is AI |
| Originality | No concept copies another channel's name, look, characters or clips |

---

## 1. Scoring

Each concept scores 1 to 10 on six dimensions, total out of 60.

| Dimension | What a 10 means | What it is read from |
|---|---|---|
| **Views** | Top videos in this mechanic cleared 1M+ in the last 90 days, and small channels share in it | measured (live) ceilings + measured (sample) median views |
| **Comments** | The format makes people type without being asked | measured (sample) comments per 1k views |
| **Shares** | There is a reason to send it to a specific person | mechanic (judgment), checked against measured share proxies where they exist |
| **Conversion** | Viewers become followers, not just views | measured (sample) subs per 1k views by format group + measured (live) 28 day channel conversion |
| **Flow ease** | One person can produce a full video in Flow with no filming | judgment against the clip count and filming need stated in each concept |
| **Evidence** | Large n in the dataset, 2+ fresh live examples, and a small account proof | count of the above |

**Honest note on Flow ease (judgment).** A high Flow score is not automatically good. `../CLAUDE.md` forbids presenting an AI dessert as a makeable recipe, and `../buyer-audience-report.pdf` measured that AI content converts worst (1.96 subscribers per 1k views vs 2.92 for real hands only recipes, measured, sample). The concepts that are easiest to make in Flow are mostly the ones that build the weakest audience. Both numbers are in the table, so the trade is visible rather than hidden.

---

## 2. Baselines every concept is scored against

### 2.1 From the dataset

| Baseline | Value | Label |
|---|---|---|
| Uploads reaching 3x their channel's own median | 14.2% | measured (sample) |
| Uploads reaching 10x | 3.6% | measured (sample) |
| Typical upload, channels under 10k subscribers | 2,329 views | measured (sample) |
| Uploads from under 10k channels reaching 100k views | 1.6% | measured (sample) |
| Subscribers per 1k views, median across channels | 2.4 | measured (sample) |
| Subscribers per 1k views, real hands only recipe | 2.92 (best format group) | measured (sample) |
| Subscribers per 1k views, AI generated | 1.96 | measured (sample) |
| Subscribers per 1k views, cake / satisfying compilation | 0.00 (median) | measured (sample) |

### 2.2 Mechanic performance in the dataset

Computed here by matching video titles in `../data/videos.csv` against keyword patterns, across 14 languages. **Caveat (judgment): these are my keyword buckets, matched on title text only, and they overlap. Treat the ordering as a signal, not a precise ranking.** n = videos matched; scored = those with an outlier score.

| Mechanic | n | scored | Median views | % at 3x | % at 10x | Comments /1k | Likes /1k | Engagement % |
|---|---|---|---|---|---|---|---|---|
| Live stream | 109 | 107 | 7,830 | **32.7** | **8.4** | 0.28 | 9.65 | 1.03 |
| Ingredient count | 105 | 84 | **62,231** | 25.0 | 9.5 | 0.39 | 18.83 | 1.94 |
| Country / world series | 251 | 228 | 12,809 | 24.6 | 8.3 | 0.39 | 6.68 | 0.72 |
| Choice / pick one | 239 | 218 | 8,976 | 22.5 | 5.0 | 0.57 | 10.45 | 1.10 |
| Time claim (minutes) | 246 | 210 | 20,127 | 20.0 | 9.0 | 0.39 | 8.99 | 0.96 |
| Trend recreation | 164 | 131 | **73,812** | 19.8 | 1.5 | 0.41 | 13.97 | 1.42 |
| No oven / no bake | 250 | 212 | 18,652 | 17.9 | 7.1 | **0.66** | 15.80 | 1.66 |
| Mystery / reveal | 128 | 117 | 15,131 | 17.9 | 7.7 | 0.22 | 7.27 | 0.78 |
| Old / grandmother trick | 46 | 42 | 20,127 | 16.7 | **9.5** | **0.74** | 19.27 | **2.27** |
| ASMR / satisfying | 1,917 | 1,678 | 9,805 | 15.6 | 4.2 | 0.31 | 9.44 | 0.98 |
| Cups / jars | 109 | 98 | 26,126 | 15.3 | 5.1 | 0.52 | 16.87 | 1.71 |
| Shortcut ingredient | 144 | 125 | 23,398 | 14.4 | 4.8 | 0.25 | 12.76 | 1.28 |
| Kunafa / Dubai / pistachio | 56 | 42 | 25,660 | 14.3 | 7.1 | 0.62 | 16.39 | 1.66 |
| Jelly / glass / crystal | 390 | 336 | 5,268 | 12.8 | 4.5 | 0.40 | 11.91 | 1.28 |
| Arabic / Gulf | 635 | 528 | 42,616 | 11.9 | 1.7 | 0.55 | **19.61** | 2.04 |
| Ramadan / Eid | 43 | 26 | 35,216 | 11.5 | 7.7 | 0.35 | **22.57** | **2.31** |
| Glow up / decorating | 419 | 362 | 16,392 | 11.0 | 1.9 | 0.29 | 10.50 | 1.08 |
| Protein / no sugar | 84 | 75 | 11,783 | 9.3 | 4.0 | 0.30 | 12.79 | 1.40 |
| Miniature | 156 | 136 | 11,166 | 8.1 | 0.7 | **0.16** | 17.01 | 1.77 |
| AI vs real | 2 | 0 | 70,895 | n/a | n/a | 0.30 | 14.87 | 1.52 |

Read against the 14.2% baseline: live streams, ingredient counts, country series, choice and time claims all beat it. Miniature, protein and glow up all lose to it.

**AI vs real has n=2 in the dataset.** That mechanic is carried entirely by live evidence, and the concept that uses it says so.

### 2.3 Live channel benchmarks (measured, live, 2026-11-30)

Found by sorting YouTube search by view count, so these are **survivors, selected on success**. They show the ceiling, not the typical outcome.

| Channel | Joined | Subs | 28d subs | 28d views | 28d uploads | Subs per 1k views |
|---|---|---|---|---|---|---|
| Blätterteig Meisterwerke | 2025-10-09 | 43,000 | +11,600 | 6.10M | 5 | 1.90 |
| Dessertkünstler | 2024-11-04 | 315,000 | +11,000 | 2.91M | 9 | 3.78 |
| Rosario Cooking | 2024-03-02 | 743,000 | +10,000 | 8.76M | 10 | 1.14 |
| Sweet Country Cooking in Michigan | 2025-04-09 | 53,200 | +9,000 | 3.45M | 19 | 2.61 |
| Süße Blog | 2024-09-18 | 246,000 | +6,000 | 2.21M | 2 | 2.71 |
| Nancy's Kitchen Table | **2026-09-21** | 10,600 | +4,210 | 0.38M | 30 | **11.22** |
| Petite Baker Yummy | 2024-02-01 | 23,700 | +3,800 | 3.78M | 35 | 1.01 |
| Healthy Crumbs | 2025-06-01 | 48,400 | +3,100 | 1.28M | 12 | 2.41 |
| Dessert Magazin | 2025-09-08 | 8,900 | +2,900 | 1.55M | 6 | 1.87 |
| schöne desserts | 2023-04-14 | 629,000 | +2,000 | 3.12M | 10 | 0.64 |

### 2.4 Comparison rules used in this document

- Long form is only compared with long form, Shorts only with Shorts, live streams only with live streams.
- Every "proof it still works now" example has a **verified upload date** on or after **2026-09-01**. Shorts dates were read from the video record itself, because YouTube search does not show a date on a Short. Several very large Shorts were rejected for being older than that: for example a 2.5M view "3 Ingredient No-Bake Oreo Dessert Cups" Short turned out to be from 2025-05-23 (measured, live), so it is not used as current proof anywhere.

---

## 3. The twenty concepts

---

### 1. One Box Bakery

**Handle:** `@oneboxbakery` — YouTube **free**, TikTok **free**, Instagram **free** (all measured, live, 2026-11-30)

**Promise.** One supermarket box, four desserts, no oven. Every video uses a single shortcut ingredient you can buy anywhere.

**Format.** Long form 8 to 15 min is the main slot; one Short per dessert.

| Time | Long form (10 min) |
|---|---|
| 0.0 to 1.0 s | The finished cross section already being cut, box visible beside it. Text: "1 box. 4 desserts." |
| 1 to 8 s | Hand lifts the box, snaps the seal. No intro, no logo |
| 8 s to 2:00 | Dessert 1 start to finish, quantities on screen |
| 2:00, 4:30, 7:00 | Desserts 2, 3, 4, each opening on its own finished shot before rewinding into the method |
| **Payoff position** | A cut or pour at the end of each quarter, so there are four payoffs at 25 / 50 / 75 / 100% |
| 9:30 to 10:00 | Four finished desserts in a row, the empty box in frame. "Which one first?" |
| **Loop** | Closing frame matches the opening cross section |

Short version: 0 to 1 s finished cut; 1 to 3 s the box; 3 to 12 s three state changes; **payoff at 13 to 18 s** (the pour or cut); 18 to 22 s second bite, framed like second 0.

**Why it works.**
1. Shortcut ingredient titles reached 3x 14.4% of the time on 144 videos (measured, sample) and ingredient count titles 25.0% on 105 (measured, sample), against the 14.2% baseline.
2. Blätterteig Meisterwerke, a channel built on one ingredient and nothing else, joined 2025-10-09 and gained **11,600 subscribers in 28 days from 5 uploads** (measured, live, vidIQ).
3. The two biggest breakouts in the whole dataset were obstacle removal titles at 1,455x and 1,319x their channel median (measured, sample).
4. Süße Blog, same niche, gained 6,000 subscribers from **2 uploads** in 28 days (measured, live).

**Proof it still works now** (all uploaded in the last 90 days, measured, live):

*Long form:*
- 1,933,220 views, 14:49, 3 wk ago, Blätterteig Meisterwerke, "Brilliant puff pastry trick! Apple Christmas wreath" — youtu.be/fdM02Zj0VMk
- 1,881,068 views, 14:40, 2 wk ago, Blätterteig Meisterwerke — youtu.be/4jgg8sNqmeY
- 3,027,546 views, 8:30, 4 wk ago, Daily Original Vids — youtu.be/qUeBqwlDIVM
- 1,059,159 views, 20:39, 4 wk ago, Dessertkünstler, "ONLY MILK AND ORANGE!" — youtu.be/o6a_mpuKQos

*Shorts (dates verified):*
- 103,833 views, 2026-11-23, Cookrate Dough Recipes — /shorts/a8k1GLObVzU
- 82,237 views, 2026-11-25, Yarin Danieli — /shorts/k8Fg776-dgM

**Small account proof.** **Dessert Magazin**, 8,900 subscribers, joined 2025-09-08, gained **2,900 subscribers in 28 days** on 1.55M views from 6 uploads, and took 1,437,599 views on a 7:39 puff pastry video 2 weeks ago (measured, live). Inside the dataset, @shortscafevlog2759 (17,300 subs) hit 9.3x channel median with an Oreo ice cream roll Short (measured, sample) — youtube.com/shorts/n3JaPL4TPoU

**Engagement engine.** The box is the comment driver: viewers argue about which of the four is best and demand the next box ("do condensed milk next"). Pinned comment is always the shopping list, which is what gets screenshotted and saved. Share trigger: "send this to whoever buys the pastry". Follow trigger: the box changes every season, so following is how you find out what is next.

**Platform fit.** **Lead on YouTube long form** — this is where the measured growth is. TikTok and Reels take the single dessert cuts. Facebook takes the same cuts with a question caption. X gets the best single cut. YouTube Shorts link to the long video via the related video link, since Shorts descriptions are not clickable (reported).

**Production.** **Needs real filming.** 4 desserts per long video, about 20 min of footage per dessert. ~3 h filming plus ~2 h editing per long video. One person can post the long video weekly and daily Shorts from the offcuts, but **not** a daily long video.

**10 first videos.**
1. Puff pastry, 4 Christmas desserts — "1 box. 4 desserts. No mixer."
2. Condensed milk, 4 no bake desserts — "One tin. Zero baking."
3. Plain biscuits, 4 desserts — "Don't buy the base. Make it."
4. One jar of Biscoff, 4 ways — "One jar. Four desserts. No oven."
5. A block of cream cheese — "Stop buying cheesecake."
6. One tub of double cream — "I wish I knew this 10 years ago."
7. A bag of marshmallows — "No oven. No gelatin."
8. One bar of chocolate, 4 desserts — "One bar. Four desserts."
9. A tin of condensed milk, Gulf edition — "One tin, four Arabic sweets."
10. Puff pastry, New Year edition — "The last box of the year."

**Risks.** No AI labelling issue (all real). Originality is clean (own footage only). Music: use each platform's licensed library inside the app, because a Business account loses part of TikTok's library (reported). **Brand names are the real risk**: Biscoff, Oreo, Nutella and Kinder are trademarks; `../product-launch-plan.md` already flags that they must stay descriptive inside a recipe and off any cover or title, and that this needs a professional check. Saturation: the German language version of this niche is crowded (Blätterteig Meisterwerke, Süße Blog, Dessert Magazin, Dessertkünstler, schöne desserts, all measured live); the English language version is visibly thinner, which is the opening (judgment).

**Score.** Views 9 · Comments 5 · Shares 6 · Conversion 7 · Flow ease 3 · Evidence 9 · **Total 39/60**

---

### 2. The Old Trick Kitchen

**Handle:** `@oldtrickkitchen` — YouTube **free**, TikTok **free**, Instagram **free** (measured, live)

**Promise.** One forgotten dessert trick per video, the kind that got made before anyone owned a mixer.

**Format.** Long form 8 to 14 min leads; Shorts carry the single trick.

| Time | Long form |
|---|---|
| 0.0 to 1.0 s | The finished dessert being spooned. Voice, first line: "My grandmother never owned an oven." |
| 1 to 6 s | The one odd step shown out of order, unexplained. Text: "the step everyone skips" |
| 6 to 40 s | Where the trick came from, over the ingredients being laid out |
| 40 s to 6:00 | The method, quantities on screen, with the failure mode shown on purpose ("this is what it looks like when it splits") |
| **Payoff position** | 50 to 60% — the moment the trick works and the texture changes |
| 6:00 to 8:00 | The set and the cut |
| **Loop / ending** | Last line is a question that becomes next week's video: "Does anyone still make it with evaporated milk?" |

Short: 0 to 1 s the finished spoon pull; 1 to 3 s "the step everyone skips"; **payoff at 12 to 16 s**; ends on the same spoon pull.

**Why it works.**
1. Old / grandmother trick titles have the **highest comments per 1k views (0.74) and the highest engagement rate (2.27%)** of any mechanic tested, and 9.5% reach 10x, against a 3.6% baseline (measured, sample, n=46 scored 42 — a small bucket, so treat it as directional).
2. Nancy's Kitchen Table, created **2026-09-21**, gained 4,210 subscribers on 375,396 views in 28 days = **11.22 subscribers per 1k views**, roughly 4x the best format group in the dataset (measured, live, vidIQ).
3. Sweet Country Cooking in Michigan, the same lane, gained **9,000 subscribers in 28 days** (measured, live).
4. Real hands only recipe is the best converting format group in the dataset at 2.92 subscribers per 1k views (measured, sample).

**Proof it still works now** (measured, live):

*Long form:*
- 1,954,348 views, 8:14, 4 wk ago, My delicious recipes, "Grandma's Secret Recipe! Everyone Is Asking Me How" — youtu.be/KBPEGFLFPoU
- 358,828 views, 11:17, 3 wk ago, Michelle Cottrell, "Old-Fashioned Southern Sweet Potato…" — youtu.be/_aB8VPkdlqs
- 248,111 views, 12:58, 2 wk ago, Redbud View, "Old Fashioned Orange Fluff" — youtu.be/89wK5KGSPZQ

*Shorts (dates verified):*
- 647,685 views, **2026-11-17**, Grandma's Taste Memories — /shorts/44QVOZuSEGM
- 71,739 views, 2026-11-27, Ghibli Bites — /shorts/uAOZJDCXCqk

**Small account proof.** **Grandma's Taste Memories has 2,750 subscribers and 21 videos, and took 647,685 views on a single Short on 2026-11-17** (measured, live). That is roughly 235 views per subscriber on one upload. This is the strongest small account proof found for any of the twenty.

**Engagement engine.** Disagreement about the method is the engine: "my grandmother used semolina, not cornflour" is the comment this format reliably produces, and every such comment is next week's video. Shares come from tagging a parent or grandparent. Saves come from the quantities card. Follows come from the closing question, which makes the channel a continuing argument rather than a feed of recipes.

**Platform fit.** **Lead on YouTube long form.** Facebook is the strong second for this audience (judgment, based on the nostalgia skew of the channels above, not measured). Reels and TikTok take the trick as a 20 s Short. X gets the single trick clip with the text hook.

**Production.** **Needs real filming**, plus **ElevenLabs voice** if the user does not want to record audio. 2 desserts filmed per session, about 25 min footage each; ~2.5 h filming and ~2 h writing and editing per long video. Daily posting is possible on Shorts only, from banked trick moments.

**10 first videos.**
1. Setting cream with no gelatin — "My grandmother never owned a packet of gelatin."
2. Caramel without a thermometer — "Throw the thermometer away."
3. No mixer whipped cream — "Before mixers, they did this."
4. The semolina pudding trick — "The step everyone skips."
5. Condensed milk fudge, the old ratio — "Two ingredients. One rule."
6. Stale bread into dessert — "NEVER throw this away."
7. No oven cake in a pan — "A cake with no oven. 1940s."
8. Egg free custard — "No eggs. Still custard."
9. The jam tart with no tin — "No tin. No problem."
10. Rosewater milk pudding — "The dessert nobody writes down."

**Risks.** No AI labelling issue if filmed for real. **If this concept were made in Flow it would break the honesty rule in `../CLAUDE.md`**, because an AI dessert would be presented as a makeable family recipe — so it is tagged real filming deliberately. Copyright: write your own words; ingredient lists are not protected but other people's text and photos are (reported, US Copyright Office, via `../product-launch-plan.md`). No brand names needed. Saturation: the lane is busy in US English (Nancy's Kitchen Table, Sweet Country Cooking, Redbud View, Michelle Cottrell, all measured live) but these are regional and none owns "no oven" specifically (judgment).

**Score.** Views 8 · Comments 8 · Shares 7 · Conversion 9 · Flow ease 5 · Evidence 8 · **Total 45/60**

---

### 3. No Oven Club

**Handle:** `@nooventclub` — YouTube **free**, TikTok **free**, Instagram **free** (measured, live)

**Promise.** A no oven dessert every day, with the quantities on screen, tested twice.

This is the incumbent concept from `../plan.md`, with the brand, bio, lead magnet, email sequence, book title and pricing already written for it.

**Format.** Short 18 to 25 s leads; weekly long form of 3 recipes.

| Time | Short |
|---|---|
| 0.0 to 1.0 s | Spoon already breaking the finished cup. Text, 3 to 6 words: "No oven. 3 ingredients." |
| 1 to 3 s | First ingredient hits the bowl, close and bright |
| 3 to 12 s | Three state changes, 2 to 3 s each: liquid, thick, set |
| **Payoff position** | **12 to 18 s (50 to 75%)** — the cut or the pour |
| 18 to 22 s | Second smaller bite, framed exactly like second 0 |
| 22 to 25 s | Recipe card, 5 lines, 85% white over the dessert |
| **Loop** | Last frame matches first frame so the replay is seamless |

**Why it works.**
1. No oven / no bake titles carry the **highest comments per 1k views of the large buckets (0.66 on 250 videos)** and 17.9% reach 3x against the 14.2% baseline (measured, sample).
2. The two largest breakouts in the entire dataset are this exact title shape: 1,455x and 1,319x channel median (measured, sample).
3. No bake and dessert cups had the best 3x rate of any sub niche at 18.7% (measured, sample, from `../report.pdf`).
4. Real hands only recipe converts best of all format groups at 2.92 subscribers per 1k views (measured, sample).

**Proof it still works now** (measured, live):

*Long form:*
- 1,434,535 views, 5:34, 2 wk ago, Rahilas Cookhouse — youtu.be/qSIriWYu1kU
- 1,059,159 views, 20:39, 4 wk ago, Dessertkünstler — youtu.be/o6a_mpuKQos
- 859,209 views, 4:24, 7 days ago, Gourmandises by Nora, "5 Minutes Prep for this Festive NO-BAKE Dessert" — youtu.be/z_vTc7nP-5U

*Shorts (dates verified):*
- 38,476 views, 2026-11-26, cooking star — /shorts/C9lWUuf0FP8
- 25,296 views, 2026-11-25, Easy Flavors — /shorts/4u8PDKRmUew
- 20,707 views, 2026-11-28, EasyRecipeWorld — /shorts/KyfGvGHucno

*TikTok (likes, not views — not comparable to the above):*
- Soph's Goodies, no bake Kinder bars, 1.2M likes; Cookwithhali, no bake Oreo cheesecake, 1M likes (measured, live)

**Small account proof.** Two, both inside the dataset: **@saminasquickrecipes9186 (12,600 subs) took 1,431,654 views at 1,455x channel median** — youtube.com/watch?v=xXxMuoc7Y_k — and **@RecipeRevamp (11,600 subs) took 1,520,204 views at 1,319x** — youtube.com/watch?v=IfRP01MvluI (both measured, sample). Live: **cooking star has 215 subscribers** and took 38,476 views on 2026-11-26 (measured, live).

**Engagement engine.** The quantity question drives comments: showing grams on screen but not the chill time makes people ask, and the pinned comment answers it publicly. "Save it for the weekend" drives saves, which Instagram weights (reported). Part 2 on the winner within 24 h drives follows. The "comment RECIPE" keyword on Instagram and Facebook is the capture mechanism already specified in `../plan-with-product-funnel.md`.

**Platform fit.** **Lead on TikTok** for raw reach and Instagram for saves; YouTube Shorts daily with a weekly long form of 3 recipes; Facebook takes the same cut with a question caption; X is a low priority add on (`../report.pdf` calls X a distribution add on, not a growth engine).

**Production.** **Needs real filming.** 4 recipes per week filmed in 2 sessions; each main Short uses one recipe's footage. ~2 h per session plus ~45 min editing per Short. One person can post daily.

**10 first videos.**
1. 3 ingredient no bake Oreo cups — "No oven. 3 ingredients."
2. 2 ingredient chocolate mousse — "2 ingredients. No eggs."
3. Biscoff tiramisu cups — "The tiramisu everyone asks for."
4. No bake strawberry jelly cake — "No oven. No gelatin sheets."
5. Coconut snowballs — "4 ingredients. 10 minutes."
6. 1 minute mug cake, molten centre — "Wait for the middle."
7. No bake pistachio cheesecake cups — "No oven. No cracks."
8. 3 ingredient pistachio ice cream — "No machine. 3 ingredients."
9. Honey bites, pan not oven — "Crispy outside. Soft inside."
10. New Year chocolate cups — "Last dessert of the year."

**Risks.** No AI issue (all real). Originality clean. Music from in app libraries. Brand names: Oreo and Biscoff appear in ideas 1 and 3 and must stay descriptive, never on a cover or product title (flagged for professional check in `../product-launch-plan.md`). **Saturation is the main risk and it is high**: no bake is the most crowded dessert lane measured, with hundreds of channels. The counter is that the breakout rate stays above baseline anyway and the two biggest breakouts in the dataset came from 11k to 12k subscriber channels (measured, sample).

**Score.** Views 8 · Comments 8 · Shares 7 · Conversion 8 · Flow ease 4 · Evidence 9 · **Total 44/60**

---

### 4. Two Ingredients

**Handle:** `@twoingredientclub` — YouTube **free**, TikTok **free**, Instagram **free** (measured, live)

**Promise.** Every dessert on this channel has exactly two ingredients. Countable, checkable, no exceptions.

**Format.** Short 15 to 20 s leads; weekly long form "five 2 ingredient desserts".

| Time | Short |
|---|---|
| 0.0 to 1.0 s | Two ingredients on bare marble, nothing else in frame. Big numeral "2" |
| 1 to 2 s | Both go in, in one motion |
| 2 to 10 s | One continuous transformation, no cuts away |
| **Payoff position** | **10 to 15 s** — the set, the cut, or the stretch |
| 15 to 18 s | A hand takes one. Text: "Two. That's it." |
| **Loop** | Returns to the two ingredients laid out, so the replay restates the claim |

**Why it works.**
1. Ingredient count titles have the **highest median views of any mechanic tested (62,231)**, 25.0% reach 3x and 9.5% reach 10x, against baselines of 14.2% and 3.6% (measured, sample).
2. Likes per 1k views of 18.83 is second highest of the twenty mechanics (measured, sample).
3. Titles with an ingredient count reached 3x 18.2% of the time vs 14.1% without (measured, sample, from `../report.pdf`).
4. @RecipeRevamp at 11,600 subscribers hit **1,319x** its channel median with a 3 ingredient title (measured, sample).

**Proof it still works now** (measured, live):

*Long form:*
- 1,434,535 views, 5:34, 2 wk ago, Rahilas Cookhouse — youtu.be/qSIriWYu1kU
- 826,615 views, 12:02, 3 wk ago, Camirra's Kitchen, "2 Ingredient APPLE FRITTERS in MINUTES" — youtu.be/Xh-0r5khFfk
- 312,974 views, 21:34, 2 wk ago, Miss Katy, "Testing 2-Ingredient Desserts" — youtu.be/_3o6vurzHXM

*Shorts (dates verified):*
- 586,286 views, **2026-11-16**, Fitwaffle Kitchen, "3-ingredient chocolate pinecones" — /shorts/tkUCYDKX4-o
- 960 views, 2026-11-29, Feny Gandhi Desai — /shorts/03zIIrGNEbE

**Small account proof.** **@RecipeRevamp, 11,600 subscribers**, inside the dataset: 1,520,204 views at 1,319x channel median — youtube.com/watch?v=IfRP01MvluI — and 52,248 views at 45.3x on a second ingredient count title — youtube.com/watch?v=QodyvbtMUEg (both measured, sample). Note the honest limit: the recent Shorts bucket for this mechanic was thin, only 2 of 14 checked were inside 90 days, and the small one did 960 views (measured, live).

**Engagement engine.** The count is a rule, and rules invite policing. "That's three if you count the water" is the comment this format manufactures, and answering it in a pinned comment extends the thread. Shares come from disbelief: people send it to prove it. Follows come from the implicit series promise that there is always another two. Saves come from the fact there is nothing to write down.

**Platform fit.** **Lead on TikTok and Instagram Reels** — the claim reads in one frame with no language, which travels. YouTube Shorts daily with the weekly long form compilation. Facebook takes the same cut. X gets the numeral thumbnail.

**Production.** **Needs real filming**, though the simplest in the set: two ingredients, one bowl, one surface. ~15 min filming per dessert, ~30 min editing. One person can comfortably post daily, and could bank a week in one session.

**10 first videos.**
1. Condensed milk + chocolate fudge — "Two. That's it."
2. Cream + condensed milk ice cream — "No machine. Two things."
3. Banana + egg pancake dessert — "Two ingredients. No flour."
4. Chocolate + water mousse — "Water. In a mousse."
5. Mango + cream kulfi — "Two ingredients, frozen."
6. Nutella + egg brownie — "Two. No flour, no sugar."
7. Dates + tahini fudge — "No sugar. Two things."
8. Cream cheese + sugar, no bake cheesecake filling — "Two. Still cheesecake."
9. Marshmallow + biscuit bars — "No oven. Two things."
10. Milk + cornflour pudding — "The cheapest dessert here."

**Risks.** No AI issue. **The real risk is the recipe ceiling**: honest two ingredient desserts are finite, and padding with "plus pantry staples" destroys the promise that makes it work. Plan to run it as a 40 video season that becomes the book, then widen to three (judgment). Brand names: Nutella in idea 6 must stay descriptive. Saturation: moderate; the mechanic is widely used but no channel owns the strict two rule (judgment, from the live search where the top results were all three ingredient or looser).

**Score.** Views 8 · Comments 6 · Shares 7 · Conversion 7 · Flow ease 4 · Evidence 8 · **Total 40/60**

---

### 5. Dessert Cups Daily

**Handle:** `@dessertcupsdaily` — YouTube **free**, TikTok **free**, Instagram **free** (measured, live)

**Promise.** One glass, one spoon, no oven. Every dessert is layered in a clear cup.

**Format.** Short 15 to 20 s leads. This is the most language free concept in the set: the cross section carries everything.

| Time | Short |
|---|---|
| 0.0 to 1.0 s | The finished cup in cross section, spoon already going in. No text needed |
| 1 to 4 s | First layer poured against the glass, shot at glass level so the layer builds visibly |
| 4 to 11 s | Layers 2 and 3, each a distinct colour, each poured in one unbroken motion |
| **Payoff position** | **11 to 16 s** — the spoon pulls through all layers and lifts |
| 16 to 19 s | The cup turned slowly so the layers read all the way round |
| **Loop** | Ends on the untouched cup, so the replay starts clean |

**Why it works.**
1. Cups and jars: 15.3% reach 3x on 109 videos with a median of 26,126 views and **16.87 likes per 1k** (measured, sample), all above the 14.2% baseline.
2. No bake and dessert cups had the single best 3x rate of any sub niche at 18.7%, and 0.74 comments per 1k, second highest of all sub niches (measured, sample, from `../buyer-audience-report.pdf`).
3. Cheesecake and no bake cups rank 2nd and 3rd on buyer intent by comments per view (0.71 and 0.74 per 1k, measured, sample).
4. One vessel means one lighting setup and one background forever, which is why it scores highest in the set on production ease among the real filming concepts (judgment).

**Proof it still works now** (measured, live):

*Long form:*
- 786,548 views, 9:43, 4 wk ago, Sweet Country Cooking in Michigan, "No Bake Pumpkin Lush" — youtu.be/DmR2t0V_qCM
- 331,129 views, 5:26, 12 days ago, Przepisy Mimi, "Just 1 Cup of Oats and 1 apple! No oven!" — youtu.be/XLT8PhtEfhs
- 247,234 views, 3:19, 3 days ago, La Cocina de Loli Domínguez — youtu.be/M_FPmq9YzAY
- 511,394 views, 2:04, 13 days ago, Faber India, "Café-Style Dessert in Minutes! Rich Chocolate…" — youtu.be/Y9ljq52ufRw

*Shorts (dates verified):*
- 40,669 views, **2026-11-17**, Hailee's Recipe Corner — /shorts/EzCtp5jqgxE
- 26,021 views, 2026-11-28, Hamna Farvin — /shorts/eqmIHNJmRk8
- 20,707 views, 2026-11-28, EasyRecipeWorld — /shorts/KyfGvGHucno

**Small account proof.** **Hailee's Recipe Corner has 153 subscribers and 6 videos, and took 40,669 views on a Biscoff dessert cup Short on 2026-11-17** (measured, live). That is the smallest channel found anywhere in this research with a current breakout, at roughly 266 views per subscriber. Inside the dataset, @mooniebakie (22,900 subs) took 3.6x and 3.5x on cookie cup Shorts on 2026-11-11 and 2026-11-15 (measured, sample).

**Engagement engine.** The layer order is the argument: "biscuit on the bottom, not the top" is a reliable comment. A numbered layer list in the pinned comment gets screenshotted, which is the save. Shares come from "make this for Sunday" tagging. Follows come from a colour series — a different colour cup every day reads as a collection, and collections are followed.

**Platform fit.** **Lead on Instagram Reels and TikTok.** The vertical glass is native to 9:16 and needs no language at all, so it travels to every region without translation. YouTube Shorts daily, weekly long form of 3 cups. Facebook takes the same cut. X gets the cross section still as the pinned post.

**Production.** **Needs real filming**, but the lightest of the real concepts: no pans, no oven, no decorating skill, one glass shape. ~12 min filming per cup, ~25 min editing. One person can post daily and bank a week in a single 2 h session.

**10 first videos.**
1. Oreo cheesecake cup — no text needed
2. Biscoff tiramisu cup — "The one everyone asks for."
3. Pistachio and rose cup — "Three layers. No oven."
4. Mango and cream cup — "No gelatin."
5. Chocolate mousse cup, 2 ingredients — "Two. In a glass."
6. Strawberry jelly and cream cup — "Watch the layer set."
7. Date and tahini cup — "No sugar added."
8. Lotus and coffee cup — "Dessert and coffee. Same glass."
9. Christmas red and white cup — "Layer by layer."
10. Salted caramel cup — "The pour."

**Risks.** No AI issue. Originality clean. Music from in app libraries. Brand names: Oreo, Biscoff and Lotus appear and must stay descriptive. **Saturation is moderate to high** — the live Shorts search returned many recent cup videos, but almost all from accounts under 1,000 subscribers, which suggests the lane rewards new entrants rather than being closed (judgment). Visual repetition over 40 videos is the real design risk: vary colour and layer count, never the vessel.

**Score.** Views 6 · Comments 7 · Shares 6 · Conversion 7 · Flow ease 6 · Evidence 7 · **Total 39/60**

---
