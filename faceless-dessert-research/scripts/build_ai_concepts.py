import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1]

WEIGHTS = [  # key, label, weight, definition
    ("V", "Views", 15, "Reach potential: proven views for the mechanic in the last 90 days, breakout rate (3x / 10x) in our sample."),
    ("C", "Comments", 15, "Built in reason to comment; anchored on comments per 1k views (0.9+ = 9, 0.7 to 0.9 = 8, 0.45 to 0.55 = 6, under 0.3 = 3 or 4)."),
    ("S", "Shares", 10, "Is there a specific person to send it to? Judgment (no share data exists in any source)."),
    ("Sv", "Saves", 5, "Useful enough to keep (recipe, list, calendar). Judgment."),
    ("F", "Follower conversion", 15, "Followers per 1k views: series and characters convert, one off spectacle does not (AI average 1.96, compilations 0 to 1, character series highest reported)."),
    ("R", "Watch time / retention", 10, "Reason to watch to the end or rewatch (reveal, story, loop, long form)."),
    ("Fl", "Flow feasibility", 10, "How well Gemini Omni Flash 1.2 makes it: 3 to 15 s clips, weak on close hands, on screen text and more than 3 shots of the same character."),
    ("P", "Policy safety", 10, "Distance from YouTube's 'inauthentic / repetitive' rule, TikTok's see less AI slider, Meta originality and labelling rules, slop backlash."),
    ("E", "Evidence strength", 10, "How strong the proof is: our 6,873 video sample, live recheck 2026-11-30, reported cases."),
]
KEYS = [w[0] for w in WEIGHTS]

# name, verdict, family, promise, learns_from, our_twist, signature, lead_platform, format, ai_stack, credits,
# ratings dict, cost_eff, modes (list of (mode, note)), start_mode, risk, evidence, why
C = [
 dict(name="The Midnight Display Case", verdict="GO: pick 1", family="AI character series",
  promise="When the bakery closes, the desserts come alive. A new episode every night.",
  learns="Fruit Love Island (AI fruit characters, 3.1M TikTok followers in 9 days, reported); Nino's Home (one fixed recurring element).",
  twist="Our own world and cast (not a reality show copy); every episode hides one real dessert fact; viewers vote on the next plot twist.",
  signature="Display case lights flicker on at midnight with the same chime in second 0.",
  platform="TikTok (lead), Reels, Shorts; YouTube collects monthly 'season' cuts; X plot polls.",
  fmt="30 to 45 s episode, max 3 shots: cliffhanger line at 0 s, twist at ~70%, ends 'Part X tomorrow'.",
  stack="Flow (Omni 1.2, 6 reference images per character) + ElevenLabs character voices + editor for captions and AI label.",
  credits="~270 per episode (3 clips x 10 s x 3 takes, estimate)",
  r=dict(V=8,C=8,S=8,Sv=3,F=8,R=7,Fl=4,P=5,E=5), cost=5,
  modes=[("Cosy mystery","warm case light against blue street light, rain on the shop window"),
         ("Pastel animated","soft 3D pastel, round characters, high key light (safest under Meta's realistic AI rule)"),
         ("Noir one colour","black and white bakery, only the dessert in colour; for dramatic episodes"),
         ("Holiday special","snow outside, fairy lights in the case; Christmas / New Year arcs")],
  start="Pastel animated",
  risk="Character drift beyond 3 shots; slop backlash and copying claims (Fruit Love Island); Super Cat League videos wiped in Jan 2026. Keep the world, cast and look clearly our own.",
  evidence="Reported only; one viral case. Lesson 4 of the report: AI wins reach in bursts, characters keep it.",
  why="The AI mechanic with the best reported follower conversion; comments and follows come from wanting the next episode."),
 dict(name="Dessert Atlas", verdict="GO: pick 2", family="Numbered country series",
  promise="One country's dessert, one story, stamped in your dessert passport.",
  learns="AI country compilations (@Top_Notch_ASMR 755,691 views on 18 min, measured sample); 'Which country has the best Dubai chocolate?' Short at 6.9M (measured live).",
  twist="A narrated heritage story instead of flag spam; numbered passport stamps make a collection; fits Whole Foods' #1 2027 trend (provenance).",
  signature="Passport stamp hits the screen at 0 s: 'Country 7 of 50'.",
  platform="YouTube long form (lead, 10 to 20 min, ten countries); Shorts, TikTok, Reels 30 to 45 s; X 'which country next?'",
  fmt="Short: dessert + stamp 0 to 1 s; 2 to 3 Flow scenes of the place (no faces); payoff at 60 to 70% (what makes it theirs); ends 'Which country next?'.",
  stack="Flow + ElevenLabs narrator (designed voice, disclosed) + ElevenLabs ambience; script researched and fact checked.",
  credits="Short ~216 to 288; long episode ~1,440 (estimate)",
  r=dict(V=8,C=5,S=7,Sv=5,F=5,R=8,Fl=7,P=6,E=8), cost=4,
  modes=[("Cinematic travel doc","35 mm film look, natural light, slow dolly; the default"),
         ("Golden hour postcard","warm sunset light, postcard framing; good for Mediterranean countries"),
         ("Night market","neon and lanterns, steam; good for Asian and Middle Eastern desserts"),
         ("Storybook map","illustrated map transitions between countries; for long form chapter breaks")],
  start="Cinematic travel doc",
  risk="Crowded AI lane; cultural mistakes in public; long form is credit heavy (Ultra plan territory); templated episodes drift toward 'inauthentic'.",
  evidence="AI country long form: 25.2% of uploads at 3x and 8.1% at 10x on 246 uploads; country titles 27.1% at 3x (measured, sample). But comments only 0.45 per 1k.",
  why="The strongest measured AI evidence of any format, and long form is what tops dessert search right now."),
 dict(name="Lantern Nights (Ramadan, Arabic)", verdict="GO: seasonal (Ramadan 2027)", family="Seasonal numbered series",
  promise="30 nights, 30 sweets of the Arab world, one story every iftar.",
  learns="Betty Crocker's '30 recipes for 30 days of Ramadan' (5M+ views, reported); Arabic dessert channels lead engagement (2.40%, 0.72 comments per 1k, measured sample); Ramadan dessert searches grow 2x faster than cooking (Think with Google).",
  twist="Faceless, story led (where the sweet comes from, who serves it), Gulf hosting look; can run as an Arabic season of Dessert Atlas.",
  signature="A lantern counter 'Night 7/30' that lights one more lantern each night.",
  platform="Instagram Reels and YouTube (lead), TikTok, Facebook; Arabic captions with English subtitles.",
  fmt="30 to 45 s nightly: lantern counter 0 s; the sweet in its setting; payoff (syrup pour / cut) at 60%; ends 'Tomorrow: night 8'.",
  stack="Flow + ElevenLabs Arabic voice (Gulf voice tested by a native speaker) + editor for Arabic text.",
  credits="~216 per night (estimate); all 30 nights banked before night 1",
  r=dict(V=7,C=7,S=7,Sv=6,F=7,R=6,Fl=7,P=7,E=6), cost=6,
  modes=[("Lantern majlis at dusk","gold, pistachio green, cream; brass tray, dates, dallah"),
         ("Old souk at night","lantern lit alleys, sweets stalls, steam (no faces)"),
         ("Geometric pattern","minimal animated Islamic geometry backgrounds; cleanest, cheapest"),
         ("Iftar table","a full table reveal at sunset, slow overhead push")],
  start="Lantern majlis at dusk",
  risk="Only ~5 weeks a year (Ramadan expected ~8 Feb to ~9 Mar 2027); Arabic voice may default to Modern Standard Arabic; religious sensitivity: keep it about food and hospitality.",
  evidence="Arabic real channels lead every language group on engagement (measured, sample); Ramadan search spike (reported); part number titles 23.4% at 3x (measured, sample).",
  why="Highest score of all, but seasonal, so it runs as a Ramadan season rather than a year round channel. Start production in January."),
 dict(name="Grandma's Dessert Stories", verdict="TEST: backup", family="Voice and nostalgia story",
  promise="The dessert my grandmother made, and the story behind it.",
  learns="Nancy's Kitchen Table (persona voice, 11.22 subs per 1k, measured live); 'grandma's secret' titles: 0.74 comments per 1k, best of any mechanic (measured, sample, small n).",
  twist="Fully AI as a story, not a tutorial: sepia memory scenes, the dessert on the table, a warm narrator. Recipe only in the description and only if it is real and checked.",
  signature="Opening line structure every time: 'My grandmother never owned a ___.'",
  platform="YouTube long form (lead), Facebook (nostalgia audience), TikTok and Reels story cuts.",
  fmt="Short 30 to 45 s; long 6 to 10 min. Payoff at 50 to 60% (the dish revealed on the table); ends with a question that becomes next week's story.",
  stack="Flow + ElevenLabs narrator (designed voice, disclosed) + scripts written with care.",
  credits="~216 to 288 per Short; ~1,000 per long (estimate)",
  r=dict(V=7,C=8,S=7,Sv=6,F=6,R=7,Fl=7,P=5,E=5), cost=5,
  modes=[("Sepia memory kitchen","1960s kitchen, film grain, dust in window light"),
         ("Watercolour storybook","painted illustration style; clearly not photoreal"),
         ("VHS home video","1980s family video grain; for 'the party dessert' stories"),
         ("Warm present day","today's table with the old recipe card; for the ending")],
  start="Sepia memory kitchen",
  risk="The conversion proof came from channels with real footage; fully AI may convert less. Never imply AI food is a tested recipe; a synthetic narrator must be disclosed.",
  evidence="Measured only with real footage; untested fully AI. Treat as a test.",
  why="Best comment mechanic in the sample and the best conversion found anywhere, if the voice carries it without real footage."),
 dict(name="Dessert Says", verdict="TEST: backup / feeder", family="AI character comedy",
  promise="Your dessert has notes for you.",
  learns="'AI Food Yelling At You' format (food scolding viewers for kitchen mistakes, 2025 to 2026, reported); BBC: AI talking fruit avoided slop backlash because viewers swap advice.",
  twist="One consistent cast we design; stylised cartoon look; every scolding teaches a real, correct kitchen fix (as advice, not a tested recipe claim).",
  signature="A panna cotta character who wobbles when annoyed, one catchphrase.",
  platform="TikTok and Reels (lead); Shorts compilations of best lines; X 'confess below'.",
  fmt="15 to 25 s: character shouts first line at 0 s; the mistake; the fix at 9 to 15 s; catchphrase; 'Comment your worst dessert fail.'",
  stack="Flow (reference images for the character) + ElevenLabs character voice + editor captions.",
  credits="~144 per video (estimate)",
  r=dict(V=6,C=8,S=7,Sv=4,F=6,R=6,Fl=8,P=7,E=4), cost=7,
  modes=[("Stylised 3D clay","soft clay texture, candy pastels, high key"),
         ("Sitcom kitchen","one fixed cartoon kitchen set, spotlight on the character"),
         ("Stop motion look","handmade claymation feel, slightly choppy motion")],
  start="Stylised 3D clay",
  risk="Character drift; Omni 1.2 missing audio reports; template risk if every video is the same joke; must not copy @freshhacks's look.",
  evidence="Qualitative only; no view or comment counts found.",
  why="Cheap, comment driven, safe look under Meta rules; good second slot or feeder for pick 1."),
 dict(name="Your Month, Your Dessert", verdict="LATER: weekly feeder", family="Personalised choice",
  promise="Your birth month already picked your dessert.",
  learns="Personalised TikTok choice posts ('Your month, Is your Dessert' 7,577 likes; dream house cake / ice cream 30.8K likes, measured live); POV titles 3.07 comments per 1k (measured, sample, small n).",
  twist="Twelve desserts in one consistent world, revealed month by month; tag your friends by month.",
  signature="Calendar page flip at 0 s.",
  platform="TikTok and Instagram only (cold on YouTube).",
  fmt="20 to 30 s: 12 quick reveals; month label added in editor; ends 'Tag someone born in March'.",
  stack="Flow only + editor text.",
  credits="~540 per video (12 short clips, estimate)",
  r=dict(V=5,C=9,S=8,Sv=4,F=3,R=6,Fl=9,P=6,E=5), cost=5,
  modes=[("Pastel calendar","soft pastel set, one dessert per month page"),
         ("Zodiac night sky","each dessert under its constellation"),
         ("Seasonal rooms","each month's dessert in its season (snow, blossom, beach)")],
  start="Seasonal rooms",
  risk="Low follower conversion; template risk if posted daily; plain 'which would you choose' is cold on YouTube.",
  evidence="Comment rate strong on small n; conversion weak (AI choice 1.31 subs per 1k).",
  why="Near automatic comments and tags; use about once a week inside a main channel."),
 dict(name="Dessert Time Machine", verdict="LATER", family="History story",
  promise="One dessert, one year, why it exists.",
  learns="Tasting History (historical recipes plus story, ~4.4M subscribers, reported).",
  twist="Faceless, AI period scenes, a year stamp signature, short and long versions.",
  signature="A year stamp ('1871') hits the screen at 0 s with a clock tick.",
  platform="YouTube long form (lead), Shorts as trailers.",
  fmt="Short 30 to 45 s, long 8 to 15 min; payoff when the dessert is first made in the story.",
  stack="Flow + ElevenLabs narrator; history researched with sources.",
  credits="Short ~216; long ~1,080 (estimate)",
  r=dict(V=6,C=6,S=6,Sv=5,F=7,R=7,Fl=7,P=6,E=4), cost=4,
  modes=[("Sepia archive film","old newsreel grain"),
         ("Oil painting tableau","painted period scenes, slow pan"),
         ("Technicolor 1950s","saturated mid century colour")],
  start="Sepia archive film",
  risk="History audiences punish errors; Flow may block period public figures; credit heavy long form.",
  evidence="Only presenter led proof (Tasting History); country and world titles 22.8% at 3x as a proxy.",
  why="Good conversion potential but weak proof for a faceless AI version; overlaps with Dessert Atlas."),
 dict(name="Recipe, Visualised", verdict="LATER: needs care", family="AI illustrated recipe (Vitality style)",
  promise="A real, simple dessert recipe, shown beautifully step by step.",
  learns="Vitality Desserts / Better Desserts (simple healthier recipes with AI visuals reported, 469K subs on 193 videos, PDF cookbooks, reported).",
  twist="No oven recipes only; quantities in the editor; labelled 'AI visualisation'.",
  signature="The same clear glass cup and a closing recipe card.",
  platform="TikTok, Reels, Shorts; Pinterest for saves.",
  fmt="25 to 40 s: finished dessert at 0 s; 4 to 6 steps; payoff layer cut at 60%; recipe card.",
  stack="Flow (several clips) + editor text; recipes from trusted sources and checked.",
  credits="~288 to 432 per video (estimate)",
  r=dict(V=7,C=7,S=6,Sv=8,F=6,R=6,Fl=5,P=4,E=5), cost=5,
  modes=[("Bright marble overhead","clean white marble, daylight, Vitality like clarity"),
         ("Glass cup layers","macro side view of layered cups"),
         ("Warm wood kitchen","homely, morning light")],
  start="Glass cup layers",
  risk="Highest trust risk: AI hands and steps fail often, and 'untested AI recipe slop' is a known backlash (Fortune, CNN). Without anyone cooking the recipe, honesty is hard. Only if recipes are checked.",
  evidence="One reported case (Vitality Desserts) plus our sample's 'no oven' comment lift (0.75 per 1k, measured on real footage).",
  why="Most saveable and closest to a recipe book, but the riskiest to do honestly with AI only."),
 dict(name="Dessert Court", verdict="OPTIONAL: X feeder", family="Debate",
  promise="Dessert debates, settled. Appeals in the replies.",
  learns="X ranking weights replies far above likes (2023 open source code, reported).",
  twist="A stylised courtroom where desserts are on trial; viewers appeal.",
  signature="Gavel sound and a 'VERDICT' stamp.",
  platform="X (lead), then TikTok and Reels.",
  fmt="20 to 30 s: the charge, two sides, verdict; 'Appeal below'.",
  stack="Flow + ElevenLabs voices.",
  credits="~216 (estimate)",
  r=dict(V=5,C=8,S=7,Sv=2,F=5,R=5,Fl=7,P=7,E=3), cost=6,
  modes=[("Stylised courtroom","3D cartoon court"),
         ("Game show stage","bright studio, podiums, buzzers")],
  start="Stylised courtroom",
  risk="Low conversion; risk of outrage bait.",
  evidence="No data on debate formats in food (gap).",
  why="Replies are what X rewards; a cheap feeder, not a main channel."),
 dict(name="Guess the Inside", verdict="OPTIONAL: feeder", family="Prediction and reveal",
  promise="Guess what's inside. Then we cut.",
  learns="Tasty: viewers stay 'to see the end result'; mystery titles 17.9% at 3x (measured, sample).",
  twist="AI fantasy desserts with a hint clip, a countdown and a guess bar.",
  signature="3, 2, 1 knife countdown with a guess bar.",
  platform="TikTok (lead); X poll.",
  fmt="15 to 25 s: outside view, hint, countdown, cut at 70%, ends 'Did you guess right?'.",
  stack="Flow only.",
  credits="~144 (estimate)",
  r=dict(V=7,C=6,S=6,Sv=2,F=4,R=8,Fl=5,P=6,E=5), cost=7,
  modes=[("Black studio spotlight","dark backdrop, macro, dramatic"),
         ("Bright clean macro","white background, crisp")],
  start="Black studio spotlight",
  risk="Cross sections are a known Flow weak point (test first); breakouts without conversation in the sample (0.22 comments per 1k).",
  evidence="Measured sample: good breakout rate, weak comments.",
  why="Retention hook; use as a feeder inside another channel."),
 dict(name="Dessert Science Lab", verdict="OPTIONAL", family="Explainer",
  promise="Why your dessert sets, splits or sinks, shown up close.",
  learns="Story plus recipe pairing (Tasting History); 'without X' comment lift (0.94 per 1k, measured sample).",
  twist="Stylised macro science visuals with a narrator; no recipe claims.",
  signature="A lens ring sound before every zoom.",
  platform="YouTube Shorts (lead).",
  fmt="20 to 40 s: the problem, the zoom, the reason, the fix.",
  stack="Flow + ElevenLabs narrator.",
  credits="~144 to 216 (estimate)",
  r=dict(V=5,C=6,S=6,Sv=6,F=6,R=6,Fl=6,P=7,E=2), cost=6,
  modes=[("Microscope macro","extreme close up, lab light"),
         ("Clean 3D cutaway","diagram like 3D cross sections")],
  start="Clean 3D cutaway",
  risk="Accuracy; unproven demand.",
  evidence="No direct evidence (gap).",
  why="Low risk, low proof."),
 dict(name="Impossible Dessert Lab", verdict="AVOID as main", family="AI spectacle ASMR",
  promise="Desserts that cannot exist, labelled and satisfying.",
  learns="AI glass kiwi 68M views in 8 days (2025, reported); live 'AI Clear Jelly Cups' 10M and 'AI Glacier Dessert' 2.8M Shorts.",
  twist="Numbered experiments; avoid glass cutting (now cold).",
  signature="Lab label: 'Experiment 41: Aurora jelly'.",
  platform="Shorts and TikTok as a feeder.",
  fmt="10 to 15 s single clip loop.",
  stack="Flow only.",
  credits="~90 to 180 (estimate)",
  r=dict(V=6,C=4,S=6,Sv=2,F=3,R=6,Fl=9,P=4,E=6), cost=8,
  modes=[("Clear jelly / glacier","still alive in live data"),
         ("Aurora / galaxy glaze","colour shifting glaze"),
         ("Molten lava","glowing molten centre")],
  start="Clear jelly / glacier",
  risk="Glass ASMR cold (best 6,726 views in 30 days, measured live); AI Shorts reach 10x only 0.7% of the time; slop backlash; repetitive content rule.",
  evidence="Measured sample and live: views without followers.",
  why="Easiest to make, worst to grow a channel on. Use only as an occasional hook."),
 dict(name="Sleep Sweets", verdict="AVOID", family="Ambient long form",
  promise="One hour of slow dessert sounds to fall asleep to.",
  learns="1 hour AI compilations (276K views, 83x, measured sample).",
  twist="Candle progress bar, new clips not reused.",
  signature="A candle burning down as the progress bar.",
  platform="YouTube long form only.",
  fmt="60 min ambient.",
  stack="Flow + ElevenLabs ambience.",
  credits="~720 per hour (estimate)",
  r=dict(V=6,C=3,S=3,Sv=5,F=4,R=9,Fl=7,P=3,E=4), cost=4,
  modes=[("Candlelit dark","dark warm ambient"),
         ("Rainy café window","rain sounds, café at night")],
  start="Rainy café window",
  risk="Closest of all to YouTube's 'repetitive / template' demonetisation bucket; the glass compilations that proved it are now cold.",
  evidence="AI 30 min+ breaks out (31.9% at 3x) but 0.34 comments per 1k.",
  why="Watch time without community; policy risk too high."),
 dict(name="Tiny Patisserie", verdict="AVOID", family="AI miniature",
  promise="A tiny pastry chef, a giant dessert.",
  learns="Miniature cooking (113.8M views on one video, measured sample) and AI tiny chef channels.",
  twist="Thimble mixing bowl signature.",
  signature="A thimble used as a mixing bowl.",
  platform="YouTube Shorts.",
  fmt="15 to 25 s.",
  stack="Flow only.",
  credits="~144 (estimate)",
  r=dict(V=7,C=3,S=5,Sv=2,F=3,R=6,Fl=5,P=5,E=4), cost=7,
  modes=[("Tilt shift diorama","miniature look"),
         ("Dolls house warm","cosy tiny kitchen")],
  start="Tilt shift diorama",
  risk="Tiny hands are a Flow weakness; maximum views, minimum audience (about 1 sub per 1k).",
  evidence="Measured: 0.99 subs per 1k and 0.13 comments per 1k for miniature.",
  why="Views without followers."),
]

EXCLUDED = [
 ("The Old Trick Kitchen", 45, "Needs real hands only filming for the method; its conversion proof is real footage plus voice. Fully AI version kept as 'Grandma's Dessert Stories'."),
 ("Gulf Sweets Table", 44, "Needs real recipe filming; the fully AI Arabic version is kept as 'Lantern Nights'."),
 ("No Oven Club", 43, "Real recipe footage is the whole value; AI only version kept as 'Recipe, Visualised' (with honesty risk)."),
 ("AI Made It, I Baked It", 41, "Half of every video is real baking."),
 ("One Box Bakery", 40, "Real filming of one ingredient box."),
 ("Two Ingredient Rule", 39, "Real recipe filming."),
 ("Viral, Tested", 39, "The test is real; reusing others' viral clips breaks originality rules."),
 ("Dessert Fixes", 39, "Real fix footage; its comedy version is 'Dessert Says'."),
 ("Dessert Cups Daily", 38, "Real filming."),
 ("Thirty Nights", 38, "Real recipe nights; AI version merged into 'Lantern Nights'."),
 ("AI Sketch, Real Recipe", 37, "Real recipe half."),
 ("Real or AI?", 37, "Needs one real plate in every video."),
 ("Cheap and Elegant", 35, "Real filming with real costs."),
 ("You Pick, I Make", 35, "Viewers pick, we really make it."),
 ("Silent Spoon", 34, "Real sound is the point; AI version overlaps 'Impossible Dessert Lab'."),
 ("Café at Home", 33, "Real filming."),
 ("Dessert for One", 31, "Real filming."),
 ("Protein Dessert Lab", 31, "Real recipes with nutrition claims."),
 ("Live Dessert Table", 29, "Live real stream."),
]

MODES = [
 ("Pastel animated", "The Midnight Display Case", "Soft rounded 3D characters, pastel shop interior, high key", "Even soft light, no harsh shadows", "Peach, mint, cream, lilac", "Character centre frame, slow push in, max 3 shots", "Shop chime, soft ambience, ElevenLabs character voices", "Stylised 3D animated bakery display case at night, soft rounded pastry characters with expressive faces, pastel colours, high key soft lighting, centred medium shot, slow push in, no humans, no hands, no text, gentle shop chime, quiet ambience, no music."),
 ("Cosy mystery", "The Midnight Display Case", "Closed bakery at midnight, rain on the window", "Warm case light vs blue street light", "Amber, navy, cream", "Low angle through the glass, slow dolly", "Rain, fridge hum, chime", "Closed bakery at midnight, glass display case glowing warm amber, blue street light through a rainy window, pastry characters on shelves, cinematic, shallow depth of field, slow dolly, no humans, no hands, no text, soft rain and fridge hum, no music."),
 ("Cinematic travel doc", "Dessert Atlas", "The real place of each dessert, dessert on a table in front", "Natural light of the place and time", "Per country, but same framing", "Wide establishing, then macro dessert, then detail; 3 shots", "Narrator + place ambience", "Cinematic travel documentary, [city] at [time of day], [dessert] on a small table in the foreground, background softly blurred, natural light, 35mm film look, slow dolly in, no faces, no hands, no text, ambient [city] sounds, no music."),
 ("Night market", "Dessert Atlas", "Lantern and neon lit stalls, steam", "Mixed warm practical lights", "Red, gold, teal", "Handheld feel slow drift", "Crowd murmur, sizzling, no voices up front", "Night market in [city], lantern and neon light, steam rising from a dessert stall, [dessert] in the foreground, shallow depth of field, slow drift, no faces, no hands, no text, market ambience, no music."),
 ("Lantern majlis at dusk", "Lantern Nights", "Gulf home majlis, brass tray, dates, dallah", "Warm evening light plus lantern glow", "Gold, pistachio green, cream, deep brown", "Overhead tray reveal, 45 degree, macro syrup pour", "Syrup pour, tray on wood, ElevenLabs Arabic narrator, soft oud at end", "Gulf home majlis at dusk, brass lantern glowing, [Arabic sweet] on a brass tray with dates and a dallah, warm gold light, patterned textile, shallow depth of field, slow push in, no people, no hands, no text, quiet evening ambience, no music."),
 ("Geometric pattern", "Lantern Nights", "Minimal animated Islamic geometry background, dessert centre", "Soft studio light", "Deep blue, gold, white", "Static centre, slow rotate", "Narrator only", "Minimal animated Islamic geometric pattern background in deep blue and gold, [Arabic sweet] centred on a white plate, soft studio light, slow rotation, no people, no hands, no text, soft ambience, no music."),
 ("Sepia memory kitchen", "Grandma's Dessert Stories", "1960s home kitchen, lace curtain, jars on shelves", "Late afternoon window light, dust in the beam", "Sepia, cream, faded blue", "Slow push in, empty room", "Room tone + narrator", "Vintage home kitchen, 1960s, sepia film grain, soft window light, dust in the light beam, lace curtain, jars on a shelf, empty room, no people, no hands, no text, slow push in, quiet room tone, no music."),
 ("Watercolour storybook", "Grandma's Dessert Stories", "Painted illustrations of the kitchen and the dish", "Soft painted light", "Warm watercolour", "Slow pan across the painting", "Narrator + page turn", "Watercolour storybook illustration of a grandmother's kitchen table with [dessert], soft painted light, warm palette, slow pan, no faces, no hands, no text, quiet ambience, no music."),
 ("Stylised 3D clay", "Dessert Says", "One cartoon kitchen counter, always the same", "High key, bright", "Candy pastels", "Character close, one cutaway to the mistake", "Character voice, wobble sound effect", "Stylised 3D animated kitchen, soft clay texture, a wobbly panna cotta character with an expressive face on a white plate, high key lighting, candy pastel colours, centred close shot, no hands, no text, the character says: \"[line]\", playful sound effects, no music."),
 ("Seasonal rooms", "Your Month, Your Dessert", "Each month's dessert in its season", "Season appropriate", "Changes per month", "One 5 s clip per month", "Soft chime per reveal", "[Dessert] on a table in a cosy room in [season], [seasonal detail: snow outside / cherry blossom / beach light], soft light, centred, slow push in, no people, no hands, no text, soft chime, no music."),
 ("Clear jelly / glacier", "Impossible Dessert Lab", "Translucent jelly or ice dessert on a plain surface", "Backlit, glowing", "Ice blue, clear, white", "Macro, slow spoon or slow rotation (no hand in frame)", "Prompted wobble / crack sound", "Macro shot of a translucent [clear jelly / glacier] dessert, backlit so it glows, ice blue and clear, on a matte grey surface, slow rotation, no hands, no text, soft crisp ASMR sound, no music."),
 ("Black studio spotlight", "Guess the Inside", "Dark backdrop, one dessert under a spotlight", "Single hard spotlight", "Black, gold, dessert colour", "Macro, countdown, cut at 70%", "Countdown ticks, crisp cut sound", "A [dessert] on a black backdrop under a single spotlight, macro, the dessert slowly splits open to reveal [inside], dramatic, no hands, no text, crisp ASMR sound, no music."),
]

# ---------------------------------------------------------------- styles
H = Font(bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="5B3A29")
TITLE = Font(bold=True, size=16, color="5B3A29")
SUB = Font(italic=True, size=10, color="666666")
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
thin = Side(style="thin", color="DDDDDD")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
GO = PatternFill("solid", fgColor="C6EFCE")
TEST = PatternFill("solid", fgColor="FFEB9C")
AVOID = PatternFill("solid", fgColor="FFC7CE")

wb = Workbook()

# ---------------------------------------------------------------- Scoring method sheet (weights first so formulas can point at it)
sm = wb.active
sm.title = "Scoring method"
sm["A1"] = "How every concept is scored"; sm["A1"].font = TITLE
sm["A2"] = "Each rating is 0 to 10. Overall score = weighted average x 10 (out of 100). Change a weight in column C and every score and rank updates."; sm["A2"].font = SUB
sm.append([])
sm.append(["Key", "Rating", "Weight (%)", "What it measures"])
for c in sm[4]:
    c.font = H; c.fill = HFILL; c.alignment = CENTER
WROW = {}
for i, (k, lab, wt, d) in enumerate(WEIGHTS, start=5):
    sm.cell(i, 1, k); sm.cell(i, 2, lab); sm.cell(i, 3, wt); sm.cell(i, 4, d)
    WROW[k] = i
    for col in range(1, 5):
        sm.cell(i, col).alignment = WRAP; sm.cell(i, col).border = BORDER
tot = 5 + len(WEIGHTS)
sm.cell(tot, 2, "Total (must be 100)").font = Font(bold=True)
sm.cell(tot, 3, f"=SUM(C5:C{tot-1})").font = Font(bold=True)
notes = [
 "",
 "Labels used in the evidence column: measured (sample) = our 6,873 video dataset collected 2026-11-22 to 25; measured (live) = browser recheck on 2026-11-30; reported = press, vendor or third party stats seen in search results; estimate = our arithmetic or judgment.",
 "Most web figures came from search result snippets (page fetching was blocked in the research session); recheck the ones that matter in Chrome before spending money.",
 "Ratings are judgments anchored on that evidence (see 'Winning dessert channels 30 concepts' report), re-scored for a fully AI production with no filming. No score is a guarantee.",
 "Cost efficiency (shown, not weighted) = how many usable videos per Flow credit: 10 = cheapest.",
 "Credits use: usable clips x credits per clip at 720p (8 s about 24, 10 s about 30, 15 s about 60) x 3 takes. Reported Flow prices: AI Pro $19.99 / 1,000 credits a month, Ultra $99.99 / 10,000, plus 50 free credits a day. Check live in Flow.",
 "Model assumed: Gemini Omni Flash 1.2 in Google Flow (Veo 3.1 Fast and Quality retired 2026-12-05, reported). 3 to 15 s clips, 9:16, 720p, native audio, up to 6 reference images.",
 "Rules for every concept: label all AI on every platform; never present an AI dessert as a tested recipe; text added in the editor, not generated; 1 to 3 shots per sequence; vary every upload; our own clips only; no real brand names in AI titles; never copy another channel's name, look or characters.",
]
for n in notes:
    sm.append([n])
    sm.cell(sm.max_row, 1).alignment = Alignment(wrap_text=True, vertical="top")
    sm.merge_cells(start_row=sm.max_row, start_column=1, end_row=sm.max_row, end_column=4)
    sm.row_dimensions[sm.max_row].height = 45
sm.column_dimensions["A"].width = 8; sm.column_dimensions["B"].width = 24
sm.column_dimensions["C"].width = 12; sm.column_dimensions["D"].width = 90

# ---------------------------------------------------------------- All concepts sheet
al = wb.create_sheet("All AI concepts", 0)
al["A1"] = "Fully AI dessert channel concepts (Google Flow + ElevenLabs, no filming)"; al["A1"].font = TITLE
al["A2"] = "Ratings 0 to 10. Overall /100 and Rank are formulas (weights on 'Scoring method'). Green = go, yellow = test or later, red = avoid as a main channel."; al["A2"].font = SUB
HDR = (["Rank", "Overall /100", "Verdict", "Concept", "Type", "One line promise"] +
       [w[1] for w in WEIGHTS] + ["Cost efficiency (not weighted)",
       "Modes to try (A/B test these looks)", "Start with this mode", "Signature (fixed in every video)",
       "Lead platform", "Format", "AI tools needed", "Flow credits per video", "Learns from (proof)",
       "How ours differs", "Why this verdict", "Main risk", "Evidence strength note"])
HR = 4
for j, h in enumerate(HDR, start=1):
    c = al.cell(HR, j, h); c.font = H; c.fill = HFILL; c.alignment = CENTER; c.border = BORDER
al.row_dimensions[HR].height = 48
first = HR + 1
last = HR + len(C)
rcol0 = 7  # first rating column (G)
rcols = [get_column_letter(rcol0 + i) for i in range(len(WEIGHTS))]
for i, c in enumerate(C):
    r = first + i
    ratings = [c["r"][k] for k in KEYS]
    parts = "+".join(f"{rcols[n]}{r}*'Scoring method'!$C${WROW[k]}" for n, k in enumerate(KEYS))
    al.cell(r, 2, f"=ROUND(({parts})/'Scoring method'!$C${tot}*10,1)")
    al.cell(r, 1, f"=RANK(B{r},$B${first}:$B${last})")
    al.cell(r, 3, c["verdict"]); al.cell(r, 4, c["name"]); al.cell(r, 5, c["family"]); al.cell(r, 6, c["promise"])
    for n, v in enumerate(ratings):
        al.cell(r, rcol0 + n, v)
    col = rcol0 + len(ratings)
    al.cell(r, col, c["cost"]); col += 1
    al.cell(r, col, "\n".join(f"• {m}: {d}" for m, d in c["modes"])); col += 1
    al.cell(r, col, c["start"]); col += 1
    for key in ["signature", "platform", "fmt", "stack", "credits", "learns", "twist", "why", "risk", "evidence"]:
        al.cell(r, col, c[key]); col += 1
    for j in range(1, len(HDR) + 1):
        cell = al.cell(r, j); cell.border = BORDER
        cell.alignment = CENTER if j <= 3 or rcol0 <= j <= rcol0 + len(WEIGHTS) else WRAP
    al.cell(r, 4).font = Font(bold=True)
    v = c["verdict"]
    al.cell(r, 3).fill = GO if v.startswith("GO") else AVOID if v.startswith("AVOID") else TEST
    al.row_dimensions[r].height = 150
widths = [7, 10, 16, 24, 18, 34] + [10] * len(WEIGHTS) + [11, 48, 18, 30, 30, 36, 32, 22, 40, 36, 36, 40, 34]
for j, wdt in enumerate(widths, start=1):
    al.column_dimensions[get_column_letter(j)].width = wdt
rng = f"{rcols[0]}{first}:{get_column_letter(rcol0 + len(WEIGHTS))}{last}"
al.conditional_formatting.add(rng, ColorScaleRule(start_type="num", start_value=0, start_color="F8696B",
                              mid_type="num", mid_value=5, mid_color="FFEB84", end_type="num", end_value=10, end_color="63BE7B"))
al.conditional_formatting.add(f"B{first}:B{last}", ColorScaleRule(start_type="min", start_color="F8696B",
                              mid_type="percentile", mid_value=50, mid_color="FFEB84", end_type="max", end_color="63BE7B"))
al.freeze_panes = al.cell(first, 5)
al.auto_filter.ref = f"A{HR}:{get_column_letter(len(HDR))}{last}"

# ---------------------------------------------------------------- Go for these (summary)
go = wb.create_sheet("Go for these", 0)
go["A1"] = "What to launch: fully AI, no filming"; go["A1"].font = TITLE
go["A2"] = "Scores pull live from 'All AI concepts'. Built from the research in reports/Winning dessert channels 30 concepts.md. Nothing here is guaranteed; test for 14 days, then scale or cut."; go["A2"].font = SUB
gh = ["Decision", "Concept", "Overall /100", "Rank", "Lead platform", "Why", "Modes to try", "Start with", "Post how often", "Day 14 test: scale if", "Day 14 test: cut if"]
for j, h in enumerate(gh, start=1):
    c = go.cell(4, j, h); c.font = H; c.fill = HFILL; c.alignment = CENTER; c.border = BORDER
picks = [
 ("PICK 1: launch now", "The Midnight Display Case", "Daily episode on TikTok and Reels; weekly season recap on YouTube", "Followers per 1k views above 3 and comments per 1k above 1 on TikTok", "Character drift makes episodes unwatchable, or under 0.5x your own median for 3 episodes running"),
 ("PICK 2: launch now", "Dessert Atlas", "1 long form (10 to 20 min) a week + 3 to 5 Shorts a week from the same clips", "Long form beats 2,329 median views and subscribers per 1k above 2", "Long form under 1,000 views after 3 episodes and Shorts under 0.5x median"),
 ("SEASON: start production in January", "Lantern Nights (Ramadan, Arabic)", "Daily during Ramadan (~8 Feb to ~9 Mar 2027); teasers from late January", "Saves and follows climb night over night", "Native speaker rejects the Arabic voice: switch to captions only"),
 ("BACKUP if a pick fails", "Grandma's Dessert Stories", "2 to 3 a week", "Comments per 1k above 0.7", "Under 0.5x median for 3 posts"),
 ("BACKUP / feeder", "Dessert Says", "3 a week, or 1 a week inside pick 1", "Comments per 1k above 1", "Under 0.5x median for 3 posts"),
]
for i, (dec, name, freq, scale, cut) in enumerate(picks, start=5):
    c = next(x for x in C if x["name"] == name)
    go.cell(i, 1, dec); go.cell(i, 2, name)
    go.cell(i, 3, f"=VLOOKUP(B{i},'All AI concepts'!$D${first}:$B${last},1,FALSE)")  # placeholder replaced below
    go.cell(i, 3, f"=INDEX('All AI concepts'!$B${first}:$B${last},MATCH(B{i},'All AI concepts'!$D${first}:$D${last},0))")
    go.cell(i, 4, f"=INDEX('All AI concepts'!$A${first}:$A${last},MATCH(B{i},'All AI concepts'!$D${first}:$D${last},0))")
    go.cell(i, 5, c["platform"]); go.cell(i, 6, c["why"])
    go.cell(i, 7, "\n".join(f"• {m}: {d}" for m, d in c["modes"])); go.cell(i, 8, c["start"])
    go.cell(i, 9, freq); go.cell(i, 10, scale); go.cell(i, 11, cut)
    for j in range(1, len(gh) + 1):
        go.cell(i, j).border = BORDER
        go.cell(i, j).alignment = CENTER if j in (3, 4) else WRAP
    go.cell(i, 1).fill = GO if dec.startswith(("PICK", "SEASON")) else TEST
    go.cell(i, 1).font = Font(bold=True); go.cell(i, 2).font = Font(bold=True)
    go.row_dimensions[i].height = 130
for j, wdt in enumerate([22, 26, 11, 7, 34, 40, 48, 20, 30, 30, 30], start=1):
    go.column_dimensions[get_column_letter(j)].width = wdt
r0 = 5 + len(picks) + 1
tips = [
 "Why not the highest scoring concept as pick 1? Lantern Nights scores highest but only runs during Ramadan, so it is a season (Arabic), not a year round channel.",
 "Why these two: one character series for TikTok and Reels (the AI mechanic that turns views into followers) plus one narrated long form series for YouTube (long form tops dessert search now, and country series have the strongest AI evidence in our data).",
 "Dessert Atlas and Grandma's Dessert Stories tie on score; Atlas goes ahead because its evidence is measured on 246 AI uploads, while Grandma's proof comes from channels with real footage.",
 "Avoid as main channels: glass / impossible ASMR, sleep compilations, miniatures. They get views but almost no followers, and they sit closest to YouTube's repetitive AI content rules.",
 "Every video: label as AI on every platform (YouTube will auto label Flow videos anyway), add all text in the editor, keep sequences to 1 to 3 shots, and vary every upload visibly.",
 "Before day 1: test each 'Start with' mode at 360p (cheap) 3 to 5 times in Flow, lock the best look for 30 days, and bank 7 videos.",
 "Budget (estimate): the two picks need roughly 270 credits per Midnight episode and ~1,440 per Atlas long form; daily episodes plus a weekly long form is about Ultra plan level. Check live credit costs in Flow first.",
]
for t in tips:
    go.cell(r0, 1, t).alignment = Alignment(wrap_text=True, vertical="top")
    go.merge_cells(start_row=r0, start_column=1, end_row=r0, end_column=len(gh))
    go.row_dimensions[r0].height = 32
    r0 += 1
go.freeze_panes = "C5"

# ---------------------------------------------------------------- Modes sheet
md = wb.create_sheet("Modes and Flow prompts")
md["A1"] = "Mode library: the looks to A/B test, with a Flow style lock prompt for each"; md["A1"].font = TITLE
md["A2"] = "Keep one mode fixed for 30 days once it wins. Replace [brackets] per video. Prompts are starting points; test at 360p first."; md["A2"].font = SUB
mh = ["Mode", "For concept", "Location and set", "Light", "Palette", "Camera", "Sound", "Flow style lock prompt"]
for j, h in enumerate(mh, start=1):
    c = md.cell(4, j, h); c.font = H; c.fill = HFILL; c.alignment = CENTER; c.border = BORDER
for i, row in enumerate(MODES, start=5):
    for j, v in enumerate(row, start=1):
        c = md.cell(i, j, v); c.alignment = WRAP; c.border = BORDER
    md.cell(i, 1).font = Font(bold=True)
    md.row_dimensions[i].height = 95
for j, wdt in enumerate([22, 24, 32, 24, 20, 30, 28, 70], start=1):
    md.column_dimensions[get_column_letter(j)].width = wdt
md.freeze_panes = "B5"

# ---------------------------------------------------------------- Excluded
ex = wb.create_sheet("Removed (needs filming)")
ex["A1"] = "Concepts removed because they need real filming"; ex["A1"].font = TITLE
ex["A2"] = "From the 30 concept report. Score is the original /60 with filming allowed."; ex["A2"].font = SUB
for j, h in enumerate(["Concept", "Original score /60", "Why removed / where its idea went"], start=1):
    c = ex.cell(4, j, h); c.font = H; c.fill = HFILL; c.alignment = CENTER; c.border = BORDER
for i, (n, s, why) in enumerate(EXCLUDED, start=5):
    for j, v in enumerate([n, s, why], start=1):
        c = ex.cell(i, j, v); c.alignment = WRAP if j != 2 else CENTER; c.border = BORDER
ex.column_dimensions["A"].width = 28; ex.column_dimensions["B"].width = 14; ex.column_dimensions["C"].width = 90

wb.save(OUT)
print("saved", OUT)
