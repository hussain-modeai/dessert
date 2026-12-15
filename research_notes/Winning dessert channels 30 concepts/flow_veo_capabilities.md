# Production stack: Google Flow (Veo / Gemini Omni) and ElevenLabs, as of 2026-12-15

Method note: research done 2026-12-15 by web search only. Direct page fetching was blocked in this session for every host tried (support.google.com, elevenlabs.io, thenextweb.com, nereo.io, dreamdrive.ai, metacreations.com), so almost every fact below comes from search snippets of the cited pages, not full reads. Google's own Flow help pages could not be opened. Treat every number as "reported" unless marked otherwise. Nothing here is "measured" by us. Before production starts, open Flow on the Mac session and check the live credit quote, models and aspect ratios in the UI.

BIGGEST CHANGE vs. what the earlier research assumed: Veo 3 / Veo 3.1 Fast and Quality are no longer the main models in Flow. Since Dec 5, 2026, Flow's video models are Gemini Omni Flash 1.2 (main model) and Veo 3.1 Lite (cheap 720p fallback). Plan the channel around Omni Flash 1.2, not Veo 3.

## 1. Which models and features does Flow offer right now?

### Takeaway
Flow now runs on Gemini Omni Flash 1.2 (launched in Flow Nov 5, 2026; 3 to 15 s clips, 16:9 or 9:16, native audio, reference images, conversational video editing) plus Veo 3.1 Lite (4/6/8 s, 720p, no editing or extend). Veo 3.1 Fast, Veo 3.1 Quality, Omni Flash 1.1 and Veo Extend have been removed from Flow. No "Veo 4" exists.

### Cited Findings
Timeline (reported):
- Gemini Omni Flash (1.0) announced at Google I/O on May 19, 2026, as "the first model in the Omni family", any input to any output, "starting with video outputs" — [Google I/O 2026 keynote, blog.google](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/); rolled out same day to Gemini app and Flow for AI Plus, Pro, Ultra subscribers and free to YouTube Shorts and YouTube Create; SynthID on by default — [The Next Web](https://thenextweb.com/news/google-gemini-omni-flash-video-model-io-2026); [The Planet Tools](https://theplanettools.ai/blog/gemini-omni-flash-official-launch-google-io-2026-may-19)
- Gemini Omni 1.2 Flash released Nov 5, 2026, GA, retirement "Nov 5, 2027 or later" — [Google Cloud docs: Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini/platform/models/gemini/omni-1-2-flash); clips up to 15 s (up from 10 s), native audio, better speech and lip sync — [StartupHub](https://www.startuphub.ai/ai-news/artificial-intelligence/2026/gemini-omni-1-2-flash-stretches-clips-to-15-seconds); [Screenweaver](https://www.screenweaver.ai/blog/gemini-omni-1-2-flash-15-second-video)
- Veo Extend removed from Flow Nov 5, 2026; extending now uses "Omni Extend" on Omni Flash 1.2 (needs Plus, Pro or Ultra) — [Flowith blog](https://flowith.io/blog/google-flow-retires-veo-3-1-fast-quality/); [Nereo](https://www.nereo.io/blog/google-flow-model-changes-december-2026)
- Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 retired from Flow on Dec 5, 2026 — [Flowith](https://flowith.io/blog/google-flow-retires-veo-3-1-fast-quality/); [Drillup](https://drillup.io/en/blog/veo-3-1-removed-from-flow); [veo3ai.io](https://www.veo3ai.io/blog/google-flow-veo-3-1-retired); [Frank Houbre](https://frankhoubre.com/en/blog/google-flow-veo-31-fast-quality-retires-5-decembre). One review site says 1.1 actually disappeared around Dec 8 or 9 — [unstar.app](https://unstar.app/blog/google-flow-omni-flash-1-1-removed-30-credits-per-video-reviews-2026) (date conflict, small).
- Nano Banana Pro (image model) reportedly retiring from Flow Dec 22, 2026 — [search summary of Flow feature guides, e.g. flowaifx.com](https://flowaifx.com/flow-ai-features) (unverified)
- Veo 3.1 / 3.1 Fast still available outside Flow on Google Cloud until at least May 4, 2027; Gemini API Veo 3.1 preview models shut down Oct 22, 2026 — [cirrela.com](https://cirrela.com/best/veo-3-1-after-december-5) (reported, single source each)
- No official Veo 4: as of May 2026 Google had no Veo 4 page, model card or API ID; "Veo 4" is community shorthand; I/O 2026 video news centered on Omni Flash instead — [PixVerse blog](https://pixverse.ai/en/blog/veo-4-release); [dev.to](https://dev.to/tokenmixai/veo-4-release-date-70-odds-for-google-io-2026-veo-31-lite-live-500e). Nothing found after May contradicting this.

Omni Flash 1.2 specs (reported):
- Clip length 3 to 15 s in 1 s steps; free accounts capped at 10 s and cannot extend — [toolcolumn](https://www.toolcolumn.com/learn/is-google-flow-free); [Nereo: Flow Omni](https://www.nereo.io/blog/google-flow-omni)
- Aspect ratios: only 16:9 and 9:16 (square or 4:5 must be cropped) — [Dreamini](https://dreamini.ai/gemini-omni-flash/); [ai-inspo](https://www.ai-inspo.com/blogs/video/omni-flash-tiktok-reels-short-form). 9:16 confirmed for Shorts style content by several third-party guides; I found no Google page stating 9:16 in Flow specifically (gap).
- Resolution: generates at 360p or 720p; 1080p and 4K are upscales, not native — [e2x.ai](https://e2x.ai/blog/gemini-omni-1-1-flash-4k-cinematic-delivery); [projedefteri](https://projedefteri.com/en/blog/gemini-omni-1-1-flash/); [ppl.studio](https://ppl.studio/blog/veo-vs-gemini-omni-flash) (these mostly describe 1.1; 1.2 same per ppl.studio)
- Native audio generated with the video (sound effects, ambience, speech) — [StartupHub](https://www.startuphub.ai/ai-news/artificial-intelligence/2026/gemini-omni-1-2-flash-stretches-clips-to-15-seconds). Contradicted in practice by some users: one review aggregator reports outputs with missing audio, and one reviewer says 1.2 "has never generated video with audio" for them — [unstar.app](https://unstar.app/blog/google-flow-omni-flash-1-1-removed-30-credits-per-video-reviews-2026)
- Reference images: Google's documentation reportedly allows up to 6 reference images per request (up to 3 shots per character for 2 characters); one Flow review reports up to 10 reference images in Flow — [Incrypted](https://incrypted.com/en/gemini-omni-1-2-flash-overview-and-guide/); [Recraft](https://www.recraft.ai/blog/gemini-omni-flash-1-2-in-recraft-studio) (numbers conflict)
- Conversational / multi-turn video editing (add or remove elements, change camera move) runs only on Omni Flash, not Veo 3.1 Lite; Omni edits only its own generations per one explainer — [Flow features summary, e.g. anijam.ai](https://www.anijam.ai/blog/google-flow-review/); [agentpedia](https://agentpedia.codes/blog/why-gemini-omni-flash-refuses-your-clips)
- For 1.2, audio or voice samples cannot be uploaded as input via the API — [Morphic 1.2 guide](https://morphic.com/resources/how-to/gemini-omni-flash-1-2-guide)

Veo 3.1 Lite in Flow (reported):
- 4, 6 or 8 s clips at 720p in Flow, no video-to-video and no extend; available to every account — [Flowith](https://flowith.io/blog/google-flow-retires-veo-3-1-fast-quality/)
- Model generally: 720p and 1080p, 16:9 and 9:16, native synchronized audio, SynthID; no 4K — [novoads.ai](https://novoads.ai/en/blog/veo-3-1-lite); [aivideobootcamp](https://aivideobootcamp.com/blog/veo-3-1-lite-google-cheap-ai-video-2026/)

Flow tools (reported):
- Frames to Video: first frame, or first + last frame, model fills the motion; on Omni Flash 1.2 this is web only, not mobile app — [aiflowmatrix: Frames vs Ingredients](https://aiflowmatrix.com/google-flow-frames-vs-ingredients/)
- Ingredients to Video: reference images keep a product, character or style consistent — [aiflowmatrix](https://aiflowmatrix.com/google-flow-frames-vs-ingredients/)
- Scenebuilder: arrange, reorder, trim, preview, download clips; it assembles shots, it does not itself keep consistency — [flowaifx](https://flowaifx.com/flow-ai-features); [nemovideo](https://www.nemovideo.com/blog/ai-video-workflows/how-to-use-google-flow-ai)
- Camera movement is directed mainly through the prompt; some guides mention camera position / motion controls — [ameztrix](https://ameztrix.com/ai/google-flow-ai/)
- Earlier (Oct 2025) Google blog on Veo 3.1 in Flow added audio to Ingredients, Frames and Extend, plus insert / remove object editing — [blog.google: Veo 3.1 updates in Flow](https://blog.google/innovation-and-ai/products/veo-updates-flow/) (historical; those Veo modes are now gone from Flow)

### Inferences
- Any concept that depends on native 1080p, "Veo 3 Quality" look, or Veo Extend is now outdated. Design for 720p native generation (upscaled for upload), 8 to 15 s single clips, 9:16.
- A 15 s Omni clip can be one complete Short (payoff at 50 to 75% fits inside one generation), which reduces stitching.
- The "glass fruit / glass dessert ASMR" format was built on Veo 3. It is not proven that Omni Flash 1.2 reproduces the same crisp cutting sound; this must be tested on day one.
- Flow changes every few weeks (two model swaps in Nov to Dec 2026). Any written prompt library should be re-tested monthly.

### Gaps
- Could not open Google's Flow help pages (blocked), so the exact current model list, 9:16 support in Flow UI, and per-model features are not confirmed from the primary source.
- Number of outputs per prompt (1, 2 or 4 variations) in Flow for Omni 1.2: not found.
- Whether "jump to" still exists after the Veo removals: not found.

## 2. Plans, credits, limits, regions, rights, watermarks

### Takeaway
Everyone gets 50 free Flow credits a day; paid plans add monthly credits (Plus $4.99 / 200, Pro $19.99 / 1,000, Ultra $99.99 / 10,000 or $199.99 / 25,000, US prices). Omni Flash 1.2 costs about 3 credits per second at 720p (24 credits for 8 s, 30 for 10 s). Visible watermark is optional since Aug 14, 2026 in most countries, but in India it reportedly cannot be turned off except on Ultra. SynthID stays in every file. Flow is listed as available in UAE, Saudi Arabia and India.

### Cited Findings
Plans (reported, US prices checked late Nov / early Dec 2026):
- AI Plus $4.99/month, 200 Flow credits; AI Pro $19.99, 1,000; AI Ultra $99.99, 10,000 or $199.99, 25,000 — [aliteq](https://aliteq.com/google-flow-pricing); [wavespeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/); [toolcolumn](https://www.toolcolumn.com/tools/google-flow)
- Pro also includes 200 Colab compute units and $10/month Google Cloud credit — [frameliq](https://www.frameliq.com/blog/google-flow-pricing-explained)
- Monthly credits do not roll over — [inferencehub](https://inferencehub.org/blog/google-flow-pricing-2026)
- 50 free credits per day for every eligible account aged 18+ in a supported country, with or without a subscription; refresh is tied to your first generation of the day, not midnight; no rollover — [aitecharchive](https://aitecharchive.com/articles/google-flow-50-free-credits-veo-3-1-guide-2026); [felloai](https://felloai.com/google-flow/)
- Non-subscribers reportedly cannot generate video roughly 2 PM to 5 PM UTC (= 6 PM to 9 PM UAE time) — [toolcolumn](https://www.toolcolumn.com/learn/is-google-flow-free); [saascrmreview](https://saascrmreview.com/google-flow-free/)

Credit costs (reported, third-party reading of Google's credits page; Google page not opened):
- Omni Flash 1.2, clips up to 10 s: 1 credit/s at 360p, 3 credits/s at 720p (8 s at 720p = 24 credits; 10 s = 30) — [magichour](https://magichour.ai/blog/google-flow); [unstar.app](https://unstar.app/blog/google-flow-omni-flash-1-1-removed-30-credits-per-video-reviews-2026)
- Seconds 11 to 15: 2 credits/s (360p) or 6 credits/s (720p), paid plans only; a 15 s 720p clip calculated at 60 credits. Conflicting sources say 5 credits per extra second — [Nereo: Flow Omni](https://www.nereo.io/blog/google-flow-omni); [magichour](https://magichour.ai/blog/google-flow)
- 1.2 costs about double 1.1 in Flow (8 s: 24 vs 15 credits) even though the API price fell — [note.com, bochibochi_ai](https://note.com/bochibochi_ai/n/n1357abee59d3?hl=en); [michaelleung.info](https://www.michaelleung.info/latest-news/gemini-omni-1-2-flash-vs-1-1-flow-credits)
- Veo 3.1 Lite: 10 credits per clip (5 on Ultra) per one source; another lists 10 / 20 on Plus, Pro and $99.99 Ultra and 5 / 10 on the $199.99 tier (likely 720p / 1080p, not confirmed) — [Flowith](https://flowith.io/blog/google-flow-retires-veo-3-1-fast-quality/); [wavespeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/)
- 4K upscale (Ultra): 50 credits for 1 to 10 s, then 5 per extra second — [wavespeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/)
- Historical, now retired: Veo 3.1 Fast 20 credits (10 on Ultra), Veo 3.1 Quality 100 credits — [veopricing](https://www.veopricing.com/veo-flow-credits-calculator/); [geo.higgsfield](https://geo.higgsfield.ai/blog/veo-3-1-cost-and-limits)
- API price for comparison: Omni 1.2 Flash about $0.07/s at 720p — [projedefteri](https://projedefteri.com/en/blog/gemini-omni-1-2-flash/); Veo 3.1 Lite $0.05/s 720p, $0.08/s 1080p with audio — [benchlm](https://benchlm.ai/media-pricing/veo)
- Failed generations: no source found on whether credits are refunded (gap).

Regions (reported):
- Google's "Where you can use Google Flow" help page lists Saudi Arabia and United Arab Emirates; an earlier snapshot also lists India — [Google Flow Help](https://support.google.com/flow/answer/16353544?hl=en); [supportedcountries.com, Feb 2026](https://supportedcountries.com/flow/)
- Omni Flash in Flow: one explainer mentions a "regional upload-edit lock" causing refusals of edits on uploaded clips in some regions — [agentpedia](https://agentpedia.codes/blog/why-gemini-omni-flash-refuses-your-clips) (unverified)

Watermarks (reported):
- Aug 14, 2026: Google added a "Media watermark" toggle (Settings) in Gemini and Flow that turns off the visible watermark on images, video and music; Google says it "only controls the visible watermark" and "doesn't affect SynthID watermarks or Content Credentials" — [GIGAZINE](https://gigazine.net/gsc_news/en/20260817-google-visible-watermarks/); [Crypto Briefing](https://cryptobriefing.com/google-removes-visible-ai-watermarks/); [versely](https://www.versely.studio/blog/google-flow-visible-watermark-is-optional)
- Exceptions: EU and South Korea require visible marks for deepfake content so the toggle is unavailable there; one third-party site says in India, South Korea and Vietnam the visible watermark is always added unless on AI Ultra, and that some Ultra users saw the "Veo" mark return on downloads — [versely](https://www.versely.studio/blog/google-watermark-off-is-not-unmarked); [whiskailabs](https://whiskailabs.net/google-flow-veo-watermark-guide-2026/) (country list conflicts; not confirmed by Google)
- Omni outputs all carry invisible SynthID — [The Next Web](https://thenextweb.com/news/google-gemini-omni-flash-video-model-io-2026)

Commercial rights (reported, conflicting):
- Google's terms say it does not claim ownership of generated output; commercial use is generally described as allowed if the Generative AI Prohibited Use Policy is followed — [itechguides](https://www.itechguides.com/google-veo-3-1-and-flow-explained-how-googles-ai-filmmaking-workflow-works/); [vidpros](https://vidpros.com/ai-platforms-rights/)
- Conflict: one source says Labs tools are preview products for personal, non-commercial use; another found no explicit free-tier commercial license for Flow video — [Gemini Apps community thread](https://support.google.com/gemini/thread/410116358/i-want-to-know-that-if-i-use-flow-to-generate-image-and-video-can-i-use-them-for-commercial-use?hl=en); [aivideopicks](https://aivideopicks.com/posts/google-flow-review-2026.html)
- Copyright protection for purely AI-generated footage is uncertain (US) — [vidpros](https://vidpros.com/ai-platforms-rights/)

### Inferences (estimates, our arithmetic)
- Per-clip cost at 720p Omni: 8 s = 24 credits, 15 s = 60 credits. Free tier only: 50/day = 2 clips of 8 s, or 1 clip of 10 s plus change. Not enough for a daily channel with retakes.
- Google AI Pro (1,000 + 50/day x 30 = about 2,500 credits/month): about 100 eight-second 720p generations, or about 40 fifteen-second ones. If 1 in 3 takes is usable (assumption), that is about 33 usable 8 s clips or 13 usable 15 s clips a month: enough for one platform-agnostic Short a day only if most Shorts are a single 8 s clip.
- Ultra $99.99 (10,000 + 1,500 = about 11,500/month): about 480 eight-second 720p generations, about 160 usable at 1 in 3. Enough for 2 accounts posting 2 to 3 times a day.
- Practical recommendation: draft at 360p (1 credit/s, 8 credits per 8 s) to test prompts, then re-run winners at 720p. A note.com creator compared exactly this cost-saving route — [note.com bochibochi_ai](https://note.com/bochibochi_ai/n/n1357abee59d3?hl=en). Caveat: a 360p draft will not reproduce exactly at 720p.
- Turn the visible watermark off (if allowed in the user's country) and label AI content on each platform anyway; SynthID / C2PA will trigger auto labels regardless (see section 7).
- India based accounts may be stuck with the visible watermark unless on Ultra (unconfirmed). UAE/Saudi status of the toggle not found.

### Gaps
- Google's official credit page and plan page were not opened; the per-second table is from third parties.
- Regional plan prices in AED / SAR / INR not found.
- Refund policy for failed or refused generations not found.
- Exact commercial-use wording in Flow terms not confirmed; recommend the user reads Google's Terms and Flow help before monetizing.

## 3. Known weaknesses and strengths for food / ASMR content

### Takeaway
Strengths: single-subject macro shots, slow pours, glossy textures, slicing of "impossible" materials (glass fruit), explicit sound design. Weaknesses: close-up hands and fingers, legible on-screen text, multi-shot consistency beyond about 3 shots, complex physical interactions, and (for Omni 1.2 right now) refusals, missing audio and stiffer motion reported by creators. No test was found specifically on cake cross-sections or cutting consistency.

### Cited Findings
- Hands: close-up hand interactions reportedly produce extra or merged fingers and impossible grips in "roughly 30%" of generations (single blog, Veo 3 era); stationary hands look fine, rapid finger motion fails — [locitra Veo 3 review](https://www.locitra.com/blog/google-veo-3-review/); [megaoneai](https://megaoneai.com/spotlight/veo-3-review-google-ai-video-generator/)
- Text: on-screen text is often not legible or lands on the wrong object, even in Veo 3.1 (benchmark paper) — [AVGen-Bench, arXiv 2604.08540](https://arxiv.org/pdf/2604.08540)
- Liquids: mixed. Some reviews praise splash trajectories, others list liquids behaving unnaturally and objects passing through each other — [videotoprompt Veo 3.1 review](https://www.videotoprompt.app/posts/veo-31-review-prompt-guide); [aireelvideo](https://aireelvideo.com/en/blog/veo-3-review)
- Pours, Omni vs Veo: one reviewer found Omni 1.2 Flash gave more realistic physics on an espresso pour than Veo; another found Omni "can wobble on complex interactions" where Veo 3.1 was steadier; a scored test had Omni slightly ahead of Veo 3.1 Fast (4.124 vs 4.009); Veo's pour sound matched better in a timed ad test — [Android Police](https://www.androidpolice.com/compared-gemini-omni-against-runway-veo-one-won-me-over/); [skystudioai](https://skystudioai.com/en/guides/veo-3-1-vs-gemini-omni-flash/); [glbgpt](https://www.glbgpt.com/hub/gemini-omni-flash-vs-veo-3-1-hands-on-video-test-and-benchmark-comparison/); [wan27](https://wan27.org/blog/omni-flash-vs-veo-3-1)
- Multi-shot consistency: Omni 1.2 stays stable up to about 3 shots, then breaks down (6-genre review, overall score 52.8) — [note.com Noa AI Lab](https://note.com/noaailab/n/nb0aad2691919?hl=en); Google claims 1.2 keeps characters and environments more consistent with less drift — [Incrypted](https://incrypted.com/en/gemini-omni-1-2-flash-overview-and-guide/)
- Creator complaints about 1.2 (Nov to Dec 2026): stiff, slow movement; worse character consistency and color preservation; prompts ignored; missing audio; requests to restore 1.1. One aggregator counted 26 reviews saying 1.2 is worse or fails more — [Google AI Developers Forum thread](https://discuss.ai.google.dev/t/gemini-omni-1-2-flash/212505); [Forum: bring back 1.1](https://discuss.ai.google.dev/t/please-bring-back-google-flow-omni-flash-1-1-alongside-1-2/211695); [unstar.app](https://unstar.app/blog/google-flow-omni-flash-1-1-removed-30-credits-per-video-reviews-2026) (anecdotal)
- Refusals: false safety flags (benign scene flagged as involving minors), unexplained rejections of simple edits; Flow's "prominent people" filter reportedly blocks some original characters, and the same prompt can succeed in the Gemini app but fail in Flow — [Gemini Apps community](https://support.google.com/gemini/thread/443112598/subject-serious-bug-false-safety-violations-preventing-web-series-production-on-omni-flash?hl=en); [Forum: unexplained rejections](https://discuss.ai.google.dev/t/unexplained-rejections-of-simple-video-edits-by-gemini-omni-flash/169949); [geotoolbox](https://geotoolbox.ai/blog/gemini-omni)
- Glass fruit / glass dessert ASMR was the signature Veo 3 food format (2025): close-up knife slicing "transparent glass" fruit on a wooden board, backlit, static tight camera, slow motion, explicit sounds — [asmrai.video tutorial](https://asmrai.video/blog/google-veo-3-asmr-glass-fruit-cutting-tutorial); [motionpromptlab](https://motionpromptlab.com/veo-asmr-glass-fruit/); [photogrid](https://www.photogrid.app/blog/glass-fruit-cutting/). "67M+ views" type claims on these pages are unverified marketing.

### Inferences
- Design shots to hide hands: knife or spoon only in frame, hands out of focus, or overhead "plate only" shots. The project's existing format "F6 AI made it, I baked it" works well here: real hands for the real bake, AI for the fantasy version.
- Never rely on generated text. Add titles, "Which would you choose?" labels, country names and recipe cards in an editor (CapCut / Canva), not in the prompt.
- Keep each concept to 1 to 3 shots per Short. Long AI series with a recurring "character" are the riskiest format on Omni 1.2 right now.
- Cross-section reveals (cutting a cake, showing layers) are a known risk because a clean, consistent interior after a cut is a physics plus consistency problem; no test found. Prefer Frames to Video with an AI image of the finished cross-section as last frame (estimate, untested).
- Budget 2 to 4 takes per usable clip on 1.2 given the complaint volume (estimate).

### Gaps
- No found test on cake / cheesecake cutting, chocolate snap, syrup drizzle, or kunafa cheese pull specifically on Omni 1.2.
- No found data on how often Omni 1.2 refuses food prompts (most refusals reported involve people).

## 4. Prompting best practices for food / ASMR

### Takeaway
No official Google prompting guide for Omni 1.2 was found. Third-party guides agree on a layered structure (subject, action, setting, camera, lighting, style, audio), timestamped beats for longer clips, exclusions written in the prompt text, and explicit sound direction because otherwise the model invents a soundtrack.

### Cited Findings
- Layer order: subject, action, setting, camera, lighting, audio; Morphic treats subject + action as required and audio as strongly recommended — [Runware prompting guide for Omni 1.2](https://runware.ai/docs/models/google-gemini-omni-flash-1-2/guides/prompting); [Morphic 1.2 guide](https://morphic.com/resources/how-to/gemini-omni-flash-1-2-guide)
- Timestamped beats like "[6-8s] front view..." turn one prompt into a cut-by-cut sequence; timestamp markers in the audio block reduce audio drift — [cinemagiq](https://cinemagiq.com/resources/prompts/gemini-omni); [kenerateai](https://kenerateai.com/blogs/gemini-omni-flash-prompt-guide-tips-examples)
- Without audio direction the model invents a soundtrack; give each spoken line a speaker and delivery verb — [framia](https://framia.converge.ai/page/en-US/news/gemini-omni-flash-prompt-guide)
- No negative prompt field; put exclusions in the text — [Runware](https://runware.ai/docs/models/google-gemini-omni-flash-1-2/guides/prompting)
- ASMR audio wording: "sharp ASMR cutting sounds, delicate glass clinks, subtle room ambiance, no music, no voice"; "crisp glass breaking sounds", "satisfying cutting audio" — [fong.com.hk](https://www.fong.com.hk/2025/07/how-to-make-viral-ai-glass-fruit.html); [propelrc](https://www.propelrc.com/how-to-make-veo-3-asmr-fruit-cutting-videos/)
- Material words: "transparent glass" not "glass"; add "pristine", "crystalline", "light-refracting" if glass looks wrong; backlight for transparency; static tight camera — [islaintel](https://www.islaintel.com/en/prompts/asmr-glass-fruit-slicing); [asmrvideos.io](https://asmrvideos.io/posts/ai-asmr-cutting-videos-tutorial)
- Omni image-to-video: start from a strong still for consistency — [atlascloud 1.1 image-to-video tips](https://www.atlascloud.ai/blog/tips/gemini-omni-flash-1.1-image-to-video)

### Inferences
- Lock a "style block" (lens, lighting, surface, color palette) and reuse it verbatim on every clip of a series; vary only the dessert and action. This was the Veo 3 JSON prompt habit; whether JSON format itself helps Omni 1.2 was not found.
- Example structure for a 10 s dessert ASMR Short (untested template): [0-2s] finished dessert hero shot, slow push in; [2-6s] spoon / knife action; [6-8s] cross-section or pull; [8-10s] final bite or drip. Audio: named sounds per beat, "no music, no voice". Put text in the edit.

### Gaps
- No Google-published food or ASMR prompt guide for Omni found.

## 5. Workflow speed and daily output

### Takeaway
No reliable measured data on minutes per clip for Omni 1.2 in Flow was found. Older Veo 3 tutorials reported 3 to 5 minutes per 8 s clip. Output per day is limited more by credits, take quality and the peak-hour block than by render time.

### Cited Findings
- Veo 3 era: 3 to 5 minutes to generate an 8 s clip (single blog, may be outdated) — [summary of asmrai.video / tutorial results](https://asmrai.video/blog/google-veo-3-asmr-glass-fruit-cutting-tutorial)
- Free users blocked from video during peak window ~2 to 5 PM UTC — [toolcolumn](https://www.toolcolumn.com/learn/is-google-flow-free)
- Hands roughly 30% failure in close-ups (Veo 3, single source) — [locitra](https://www.locitra.com/blog/google-veo-3-review/)

### Inferences (estimates, not measured)
- Per finished single-clip Short (prompt, 2 to 4 takes, pick, edit text and music, export 4 versions): about 30 to 60 minutes for one person once a template exists.
- One person can realistically finish about 4 to 8 single-clip Shorts a day, or 2 to 3 multi-clip (3 shot) Shorts, if credits allow (Ultra tier). On AI Pro credits, about 1 Short a day.
- Driving Flow through Claude in Chrome with user approval per generation will add wait time; batch prompts and approve in groups.

### Gaps
- Real render times for Omni 1.2 at 720p in Flow, outputs per prompt, and queue behavior: not found. Measure on the Mac session in the first test day.

## 6. ElevenLabs: voices, Arabic, SFX, music, pricing, rights

### Takeaway
ElevenLabs paid plans start at $6/month (Starter, 30,000 credits, commercial license). Sound effects are royalty free for commercial use on paid plans. Arabic is supported, but v3 reportedly defaults to Modern Standard Arabic; Gulf dialect relies on specific community voices that must be tested. Cloning public figures and celebrities is blocked.

### Cited Findings
Pricing (reported, 2026):
- Free: 10,000 credits/month, no commercial license, must credit ElevenLabs — [chatcut](https://chatcut.io/blog/elevenlabs-pricing); [howtoai](https://howtoai.com/elevenlabs-pricing/)
- Starter $6: 30,000 credits (~30 min of speech), commercial license, Instant Voice Cloning, 20 Studio projects, commercial use of music, Dubbing Studio — [cartesia](https://www.cartesia.ai/learn/elevenlabs-pricing); [aitoolsboost](https://aitoolsboost.com/blogs/elevenlabs-pricing-2026)
- Creator $22: 121,000 credits, Professional Voice Cloning, 192 kbps — [flexprice](https://flexprice.io/blog/elevenlabs-pricing-breakdown)
- Pro $99: 600,000 credits, 44.1 kHz PCM via API; Scale $299 (1.8M, 3 seats); Business $990 (6M, 10 seats) — [cloudzero](https://www.cloudzero.com/blog/elevenlabs-pricing/); [felloai](https://felloai.com/elevenlabs-pricing/)
- Annual billing about 17% cheaper; intro promo (Starter $1, Creator $11 first month) reported running until Dec 15, 2026 — [endless.app](https://endless.app/blog/elevenlabs-pricing); [stackproofhq](https://stackproofhq.com/costs/elevenlabs-pricing/) (check live page)

Sound effects and music:
- ElevenLabs FAQ: with a paid account sound effects are royalty free in commercial projects incl. YouTube and social; free users non-commercial only; may not use output to build competing products — [ElevenLabs Sound Effects](https://elevenlabs.io/sound-effects)
- Eleven Music marketed as cleared for commercial use via licensing deals with Merlin and Kobalt (third-party; official terms not opened) — [Kompozy](https://kompozy.io/ai-tools/elevenlabs-music)

Arabic:
- Arabic listed for v3 (and reportedly "Eleven v4 / v4 Turbo") with no dialect breakdown; older Multilingual v2 lists Saudi and UAE Arabic — [voclalabs](https://voclalabs.com/en/blog/elevenlabs-arabic-dialects) (vendor blog; "v4" name unverified)
- Native speaker test: v3 defaults to MSA pronunciation regardless of dialect instructions — [munsit](https://www.munsit.com/blog/elevenlabs-alternatives) (competitor vendor, possible bias)
- Voice library has 200+ Arabic voices including Gulf accent community voices (e.g. "Arabic · Gulf Male · Confident") — [json2video Arabic voices](https://json2video.com/ai-voices/elevenlabs/languages/arabic/)
- About 74 languages in real count — [theplanettools](https://theplanettools.ai/blog/elevenlabs-multilingual-70-languages-tested-2026)

Restrictions:
- "No-Go Voices" safeguard blocks clones approximating prominent public figures, political candidates, and celebrities — [ElevenLabs: What are No-Go Voices](https://elevenlabs.io/docs/help-center/legal/what-are-no-go-voices); [ElevenLabs election post](https://elevenlabs.io/blog/an-update-on-our-preparation-for-elections)
- Prohibited Use Policy covers input and output; violations can lead to bans — [ElevenLabs Use Policy](https://elevenlabs.io/use-policy)

### Inferences
- For dessert ASMR, Flow's native audio may be enough; ElevenLabs is most useful for (a) sound effects to replace weak or missing Omni audio (crunch, glass crack, syrup pour), (b) a consistent narrator voice for "real recipe" or "country series" formats, and (c) Arabic voiceover. Starter ($6) covers SFX plus short VO; Creator ($22) if doing daily voiceovers in two languages.
- Use a designed or library voice, never a clone of a known chef or celebrity.
- For Gulf Arabic, test 3 to 5 library voices on a real script and have a native speaker check before committing.

### Gaps
- Official ElevenLabs pricing and Music terms pages could not be opened; numbers are from third parties.
- Credits per second of sound effects and per minute of music not found.

## 7. Policy and disclosure

### Takeaway
Google's Generative AI Prohibited Use Policy bars deceptive use, including misleading health claims; removing SynthID is also reported as prohibited. Platforms auto-detect and label AI content via C2PA / SynthID, and YouTube since July 16, 2026 demonetizes repetitive template AI content. Always label AI, vary formats, and never pass AI desserts off as real recipes.

### Cited Findings
- Google GenAI Prohibited Use Policy (dated Dec 17, 2024 in indexed versions): bans misinformation, misrepresentation and misleading activity incl. "misleading claims about harmful health practices" made to deceive; frauds, scams; impersonation without disclosure; exceptions for educational, documentary, scientific or artistic purposes — [Google Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy?hl=en-GB)
- Removing SynthID listed as prohibited by a third-party summary — [aivideopicks](https://aivideopicks.com/posts/google-flow-review-2026.html) (not confirmed in policy text)
- YouTube July 16, 2026: three categories removed from monetization: repetitive or template-based (AI) content, emotionally distressing or off-putting videos, AI personas on sensitive topics like health and finance; channels "dedicated" to it removed from YPP; AI itself not banned — [TechCrunch, 2026-07-20](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/); [Android Headlines](https://www.androidheadlines.com/2026/07/youtube-monetization-rules-ai-slop-inauthentic-content.html)
- YouTube requires disclosure of realistic altered or synthetic content; an AI label does not protect monetization — [Kompozy YouTube AI policy guide](https://kompozy.io/guides/youtube-ai-content-policy); [faceless.so](https://faceless.so/guides/does-youtube-monetize-ai-videos)
- TikTok: creators must label realistic AI content; auto-labels using C2PA Content Credentials and invisible watermarks; joined C2PA Steering Committee July 2026 — [TikTok Newsroom](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content?lang=en); [C2PA](https://c2pa.org/c2pa-welcomes-tiktok-to-steering-committee/)
- Meta: labels photorealistic AI on Facebook / Instagram using C2PA and other signals; one marketing blog reports a Dec 2, 2026 tightening requiring AI labels on realistic organic posts (not confirmed with Meta) — [billo.app](https://billo.app/blog/ai-labeling/)
- EU AI Act Article 50 transparency rules apply since Aug 2, 2026 (reported) — [billo.app](https://billo.app/blog/ai-labeling/)

### Inferences
- AI glass / fantasy desserts are clearly artistic and fine under Google policy; risk comes only if AI clips are presented as real recipes or with health claims ("guilt free", "sugar free cures"), which also matches the project's existing rule.
- The biggest monetization risk on YouTube is "repetitive template" content: 30 near-identical glass-cut Shorts. Vary hooks, add real recipe content (formats F4 to F7), and add human value (real bakes, voice) to stay clear.
- Expect automatic "AI generated" labels on TikTok, Instagram and Facebook from SynthID / C2PA even if the visible watermark is off; plan creative around being openly AI ("AI made it, I baked it").

### Gaps
- Primary YouTube Help Center text for the July 2026 update not opened.
- Whether Google's Flow terms explicitly permit monetized commercial use for Plus / Pro subscribers not confirmed from Google's own page.
