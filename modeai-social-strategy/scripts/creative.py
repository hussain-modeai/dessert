"""Creative direction for ModeAI's best concepts: one source for creative-direction.md and the page.

Labels follow the house rule: measured, reported, assumption, prior knowledge.
Edit here, then run: python3 scripts/build.py
"""

MODE_LINE = (
    "A calm night shift operator who shows receipts. Every video lives in the minute a small business "
    "phone rings and nobody can pick up, and in the place where the fix gets built."
)

# The personal touch: assets that repeat in every concept, so a viewer knows it is ModeAI before the name shows.
SIGNATURES = [
    {
        "name": "The receipt",
        "what": "Every result ends on a thermal receipt printing the real numbers: period, calls after hours, answered, jobs booked, value, built by ModeAI. Drawn in code; optionally a real receipt printer on Hassan's desk prints it on camera.",
        "why": "It is the positioning (receipts, not tutorials) turned into an object people remember. A printed slip is also a pattern interrupt no AI creator uses (assumption).",
    },
    {
        "name": "The two rings",
        "what": "Every video opens on two phone rings. Then either the voicemail beep (the problem) or a soft chime and a calm voice (the fix).",
        "why": "A sound cue can catch attention in 3 seconds or less when sound is on (Ipsos, reported). A small older study found sonic logos did not lift cued recall (University of Missouri thesis, reported), so the picture must carry the brand on mute too. Treat it as a test.",
    },
    {
        "name": "A waveform, never a face",
        "what": "The AI always appears as a cobalt waveform with a live transcript, never as an AI human avatar. Every AI voice is labelled on screen.",
        "why": "Honest, inside platform rules on realistic synthetic people, and different from the avatar vendors.",
    },
    {
        "name": "The clock",
        "what": "Every scene carries a timestamp in the buyer's time zone: 2:14 AM, ring 3, booked in 41 seconds.",
        "why": "Speed is the product. A time makes each clip concrete, Harry Dry's rule (reported).",
    },
    {
        "name": "Two colours with a meaning",
        "what": "Cobalt means answered or built. Signal orange means missed or leaking. Used the same way in every concept, chart and carousel.",
        "why": "Distinctive assets have to be consistent to work; only 15% of brand assets were found truly distinctive (Ipsos and Jones Knowles Ritchie, reported).",
    },
    {
        "name": "One closing line",
        "what": "Hassan ends every video the same way: \"That's the receipt.\"",
        "why": "A repeated line becomes the comment people quote back (assumption). Test it for 6 weeks, then keep or drop it.",
    },
]

SETS = [
    {
        "key": "bench",
        "name": "The Bench",
        "kind": "Real place",
        "where": "Hassan's real desk, wherever ModeAI actually works. Never dressed up as a US office.",
        "environment": "Two monitors showing the real build (call log, automation canvas, CRM). A phone on a stand on speaker for live test calls. The receipt printer. One cobalt practical light behind (lamp or LED strip), one soft key light at 45 degrees, a shelf behind for depth rather than a blank wall. A visible microphone.",
        "camera": "A phone at eye level framed for vertical first (subject centred, so the same shot crops to 16:9), plus a second phone top down on the desk for the keyboard and printer.",
        "sound": "Voice recorded close, a rug and curtains to kill echo. No music under explanations.",
        "mode": "Steady. Short sentences, said like a dispatcher reading a job sheet. Plain dark T-shirt or overshirt; no suit, no neon.",
        "copy": "Face plus screen share from the AI builders (Brendan Jowett about 62K, Nate Herk about 1M YouTube subscribers, reported); pricing talk from Ben AI (about 298K, reported). Copy the format, not their audience.",
        "evidence": "Low production Reels got about 40% more views than polished ones across about 150 consumer brands (Dash Hudson, reported, 2022 to 2023). Simpler Reels got more views in 102,394 analysed (NP Digital, reported, 2024). Neither study is B2B.",
        "used_by": [1, 4, 5, 7, 12, 13, 17],
    },
    {
        "key": "night",
        "name": "The Night Desk",
        "kind": "Drawn in code",
        "where": "A small business front desk after hours, drawn flat in Remotion or HTML. Not photoreal. The same room in every video, so it becomes a recurring world.",
        "environment": "Dark room, empty chair, a wall clock, the phone lighting up, a calendar on the wall that fills as jobs book. Props change per market: a van key hook and thermostat poster for HVAC, an appointment book and ring light for a med spa, a key cabinet for a property manager.",
        "camera": "Slow push in on the phone; cut to the waveform and transcript; the booking card drops into the calendar.",
        "sound": "Room tone, rain or AC hum, the two rings. A low ambient bed from a free commercial library.",
        "mode": "Tension, then relief. Change the picture every 1 to 2 seconds in the first 5 (assumption from Kallaway's rhythm teaching).",
        "copy": "Faceless animated explainers like Zelios (one product video 300K+ views and 578 sign ups, agency reported) and the slide style animation of business documentary channels such as Modern MBA (reported).",
        "evidence": "No case in our sample won agency clients with animation only (measured, 0 of 37), so this set carries real calls, real numbers and Hassan's voice, never animation alone.",
        "used_by": [1, 9, 10, 16],
    },
    {
        "key": "floor",
        "name": "The client's floor",
        "kind": "Real place, filmed by the client",
        "where": "The client's truck cab, shop, van, job site or front desk, filmed by the owner on their own phone from a one page shot list we send.",
        "environment": "Whatever is really there: tools, the van, the crew, the noise. Blur customer names, addresses, plates and screens with personal data.",
        "camera": "Four clips: 10 seconds in the truck saying what happened before; a screen recording of the phone showing the booked job; 5 seconds of the crew working; the owner reading one number off their phone.",
        "sound": "Their real sound. No music under the owner's voice.",
        "mode": "Unscripted and plain. The owner talks, we stay quiet.",
        "copy": "Trades creators: a guest on ServiceTitan's podcast said the videos are not perfect and that is part of why people relate (search snippet); Housecall Pro advises real jobsite moments over staged images (both reported). Result structure from Vendasta's AI receptionist case: 1,017 calls staff could not pick up, 778 qualified leads in 4 months (vendor reported).",
        "evidence": "Every agency client story we found showed a real person and real work (measured, 37 cases).",
        "used_by": [2, 8, 11],
    },
    {
        "key": "screen",
        "name": "Screen world",
        "kind": "Real screens, code callouts",
        "where": "Phone framed screen recordings of the software owners already use and of their websites.",
        "environment": "A cobalt cursor ring, orange markers on whatever loses a job, the clock in the corner, zooms drawn in code.",
        "camera": "Phone frame for websites (that is how customers see them); desktop frame for software.",
        "sound": "Hassan's voice, close and quick.",
        "mode": "Fast and exact, like a helpful neighbour who knows the software. Every tutorial ends at the part the software cannot do.",
        "copy": "Short screen tutorials from Simple Strat's HubSpot Hacks (25K+ subscribers, self reported); numbered series from Airdev (\"[3/12]\"); web makeover reels from Blaze Smith, who reported getting clients from reels.",
        "evidence": "Zoho partner tutorial channels are tiny (Appz 21 subscribers, reported), so tool specific search is open ground.",
        "used_by": [3, 5, 6, 11, 15, 18, 19],
    },
    {
        "key": "walk",
        "name": "The walk",
        "kind": "Audio only",
        "where": "Hassan outdoors, a 10 minute voice memo once a week.",
        "environment": "Just the phone. One photo from the Bench to go with each post.",
        "camera": "None. Audio clips can run as captioned audiograms.",
        "sound": "Phone microphone is fine; keep wind off it.",
        "mode": "Reflective and first person. One thing that broke this week and how it was fixed.",
        "copy": "Matt Gray's content waterfall (walk, voice memo, transcript, posts) and Lara Acosta's SLAY structure, both reported.",
        "evidence": "The only per post sales numbers we found were LinkedIn text posts (measured, 4 single post numbers in total).",
        "used_by": [7],
    },
]

# Per concept direction for the best concepts (grade A plus the start first ones).
LOOKS = [
    {
        "n": 1, "ref": "Brendan Jowett's voice agent demos; vendor demo lines", "name": "The Demo Line", "sets": ["night", "bench"],
        "copy": "Brendan Jowett's voice agent demos (founder plus screen, about 62K subscribers, reported) and the call it yourself demo lines vendors run (ElevenLabs and Beside both offer one, reported).",
        "touch": "A real number viewers can call. The comments' hardest tests become the next video (\"try to break it\"). The booking card drops into the calendar on screen.",
        "mode": "Live test: real time, no cuts inside the call, Hassan barely speaks. Shorts on the Night Desk, the 6 to 10 minute \"we tried to break it\" version at the Bench.",
        "first": "Dark desk, clock at 2:14 AM, the phone lights up. Text: \"No heat call. Nobody's in the office.\"",
        "lead": "TikTok, Reels, Shorts; long version on YouTube",
    },
    {
        "n": 2, "ref": "Vendasta's AI receptionist case; Zelios results", "name": "Receipts", "sets": ["floor", "screen"],
        "copy": "Vendasta's AI receptionist case structure (missed calls, then qualified leads, then the share, vendor reported) and Zelios' result framing (views, then sign ups, agency reported).",
        "touch": "The client's own voice first. The consenting voicemail from before. The receipt end card with their real numbers.",
        "mode": "Case file: quiet documentary, no music swells, numbers read slowly.",
        "first": "The receipt printing, headline number first.",
        "lead": "YouTube 8 to 15 minutes; LinkedIn document; Instagram carousel",
    },
    {
        "n": 3, "ref": "Business documentary channels (Modern MBA); long AI build tutorials", "name": "The Industry Blueprint", "sets": ["screen", "bench"],
        "copy": "Business documentary channels (Modern MBA's slide style animation with analytical voiceover, reported) plus the chaptered long tutorials of AI builders (Nick Saraev's full courses 1.1M to 2.5M views, reported), aimed at owners, not builders.",
        "touch": "One map that grows piece by piece, each piece with a price tag and build time. The same map reappears in the X-ray, so the brand looks the same everywhere.",
        "mode": "Documentary explainer: chaptered, calm, Hassan's voice; Bench segments only to introduce chapters.",
        "first": "An empty cobalt grid. The first line draws: \"A call comes in.\"",
        "lead": "YouTube 15 to 30 minutes; chapters cut to Shorts",
    },
    {
        "n": 4, "ref": "Ben AI on pricing; agencies that publish prices", "name": "Priced in Public", "sets": ["bench"],
        "copy": "Ben AI's \"How We Price & Sell AI Solutions\" (reported) and agency pages that publish prices (Airdev, Goodspeed's price comparisons, reported).",
        "touch": "Open the books: a real quote on screen, line by line, like the estimates trades owners write every day. Hassan says what he refuses to charge for.",
        "mode": "Straight talk to camera, zero hype, an estimator walking through a quote.",
        "first": "A quote sheet with the total hidden, then each line item fills in.",
        "lead": "YouTube and TikTok search; LinkedIn document; pricing page",
    },
    {
        "n": 5, "ref": "Goodspeed and Flow Ninja comparisons", "name": "Which Should I Buy?", "sets": ["bench", "screen"],
        "copy": "Goodspeed's \"7 Compared on Price and Work\" and Flow Ninja's ranked and scored lists (reported), turned into video.",
        "touch": "The same five scripted test calls put to every option (2 AM emergency, price shopper, angry customer, a caller who mumbles, a wrong number). \"Hire a person\" and \"answering service\" are on the list too.",
        "mode": "Test lab: neutral, measured, split screen scorecards, the verdict only at the end.",
        "first": "Split screen, the same phone ringing in every panel.",
        "lead": "YouTube long form; comparison page; one Short per test call",
    },
    {
        "n": 6, "ref": "Simple Strat's HubSpot Hacks", "name": "The Software You Already Pay For", "sets": ["screen"],
        "copy": "Simple Strat's HubSpot Hacks: short, specific screen tutorials (25K+ subscribers, self reported). Zoho partner channels show how little competition there is (reported).",
        "touch": "The 60 second fix: one setting in Housecall Pro, Jobber, ServiceTitan or Vagaro that stops a lost job, then the part it cannot do, then the keyword.",
        "mode": "Helpful neighbour who knows the software: fast, exact, Hassan's voice only.",
        "first": "The settings screen with one toggle circled in orange.",
        "lead": "YouTube search and Shorts; the tools' Facebook user groups",
    },
    {
        "n": 7, "ref": "Matt Gray, Lara Acosta, Justin Welsh", "name": "Hassan's Build Notes", "sets": ["walk", "bench"],
        "copy": "Matt Gray's voice memo waterfall, Lara Acosta's SLAY posts and Justin Welsh's text posts (all reported).",
        "touch": "A weekly \"what broke\": one honest failure and its fix, plus one photo from the Bench (the receipt, a whiteboard, the call log).",
        "mode": "Founder's log: reflective, first person, plain.",
        "first": "Opening line pattern: \"A plumbing client's AI hung up on a customer on Tuesday. Here's why.\"",
        "lead": "LinkedIn personal profile and X",
    },
    {
        "n": 9, "ref": "Harry Dry; Zelios; Chris Do carousels", "name": "Missed Call Math", "sets": ["night"],
        "copy": "Harry Dry's one concrete example per post, Zelios' animated explainers and Chris Do's 10 slide carousels (all reported).",
        "touch": "An orange counter of missed calls ticking up over the Night Desk; the viewer puts in their own numbers on the calculator page. No dollar figure we cannot source.",
        "mode": "One number, fast, 30 to 45 seconds.",
        "first": "\"Owners guessed they answer 97% of calls.\" Cut. \"Measured: 66%.\" (Service Direct 2019 report, reported.)",
        "lead": "Reels, TikTok, Shorts, Facebook Reels; Instagram carousel",
    },
    {
        "n": 10, "ref": "Clio's secret shopper study; Valve+Meter", "name": "The Speed to Lead Report", "sets": ["night", "bench"],
        "copy": "Clio's secret shopper study, which became its industry's reference figure: in 2024 only 40% of 500 law firms answered the phone, down from 56% in 2019 (reported). Valve+Meter's study of 466 home service companies, 60% replied within five days (reported). Kyle Poyar's benchmarks as a data brand.",
        "touch": "A named index (working name \"The Pick Up Index\") for one metro at a time; a map whose dots turn cobalt or orange; totals only, never names; repeated twice a year.",
        "mode": "Newsroom report: sober, sourced, Hassan reads it like a bulletin.",
        "first": "A map of the metro with 100 grey dots. They light up one by one.",
        "lead": "LinkedIn document; YouTube data story; trade press; Facebook owner groups",
    },
    {
        "n": 11, "ref": "Blaze Smith makeovers; Post Protocol funnel", "name": "Would You Call This Business?", "sets": ["screen", "floor"],
        "copy": "Blaze Smith's web makeover reels (reported clients from Instagram and TikTok), Post Protocol's funnel (show the example, name the pattern, ask for a keyword) and Paddy Galloway's analysis videos as proof of skill (reported).",
        "touch": "The 5 second test on a phone: can I call or book in 5 seconds? A countdown, orange marks on what fails, then a swipe to the rebuilt version. Volunteers only; the owner's reaction if they agree.",
        "mode": "Friendly teardown and makeover. Never mocking.",
        "first": "A phone scrolling a volunteer's site with a 5 second countdown.",
        "lead": "TikTok, Reels, Shorts; Instagram before and after carousel",
    },
    {
        "n": 16, "ref": "Zelios explainers; Chris Do carousels", "name": "The Revenue Leak X-ray", "sets": ["night"],
        "copy": "Zelios' faceless explainers and Chris Do's carousels (reported), with a medical X-ray as the metaphor.",
        "touch": "The signature look: a cobalt scan line sweeps across a business's day and the leaks glow orange. The same map as the Blueprint.",
        "mode": "Diagnostic: clinical, calm, like reading a scan.",
        "first": "A scan line sweeping across a shop's day, 7 AM to 11 PM.",
        "lead": "Instagram Reel and carousel; LinkedIn document; Shorts",
    },
]

REST = "The other nine concepts take the same house style: the Front Desk Test (8) uses Screen world and the client's floor; Live Build Night (12), Owner Questions (13) and What We Would Not Automate (17) use the Bench; Steal This System (15), Rescue and Migration (18) and Spreadsheet to System (19) use Screen world; Borrowed Audiences (14) is filmed on the host's set with the receipt as the end card; the Deadline Desk (20) uses the Bench with Arabic captions."

SKINS = [
    {
        "market": "US home services (first)",
        "props": "Van key hook, thermostat poster, work order clipboard; truck door, ratchet, rain and AC hum as sound.",
        "words": "Calls, jobs, techs, dispatch, no heat, burst pipe. Say \"the phone answers and books the job\", not \"AI agent\".",
        "time": "Central and Eastern time stamps (Texas first).",
        "mode": "Plain, a little dry humour, respect for the trade.",
    },
    {
        "market": "US med spas (second, Texas and Florida)",
        "props": "Soft lit reception, appointment book, ring light; warm neutral next to cobalt.",
        "words": "No shows, rebooking, consult requests, after hours DMs.",
        "time": "Evening and weekend timestamps, when DMs pile up.",
        "mode": "Calm and premium. Never show a patient, a name or a treatment.",
    },
    {
        "market": "Property managers (third, Florida)",
        "props": "Leasing office, key cabinet, a maintenance board.",
        "words": "Maintenance emergencies, after hours triage, tenant calls, owner reports.",
        "time": "2 AM burst pipe calls.",
        "mode": "Night operations: triage first, then the fix.",
    },
]

DONTS = [
    ["Fake a place or a person", "No AI or stock footage passed off as a ModeAI office, a US storefront, a client or a result. Use Hassan's own voice rather than a synthetic American one. Film where you really work; the night that matters is the customer's, not ours."],
    ["Say \"replace your staff\"", "Artisan's \"Stop Hiring Humans\" billboards drew outrage and threats and the company backed away from the slogan (reported, Fast Company and others). Our line: the crew stays on the job and the phone still gets answered."],
    ["Copy the AI creator look", "Neon, shocked faces and \"$10K a month\" titles attract people who want to start an agency, the audience trap (measured: 9 of 11 AI creators we checked run a community, mostly on Skool)."],
    ["Use green screen", "One agency's A/B tests found green screen versions did poorly on TikTok while doing fine on Instagram (anecdotal, Studio Cores)."],
    ["Publish a call without consent", "California and Florida need every party's consent to record a call (reported). Staged or consenting calls only, and a legal check first."],
    ["Reuse a template where only the words change", "Instagram, Meta and YouTube cut reach for repetitive, unoriginal posts (reported). Each video carries its own real call, build, result or data."],
]

SOURCES = [
    ("Dash Hudson, lo fi vs hi fi Reels", "https://www.dashsocial.com/blog/lo-fi-vs-hi-fi-video-performance"),
    ("NP Digital via Neil Patel, 102,394 Reels", "https://neilpatel.com/marketing-stats/which-videos-generate-more-views/"),
    ("Studio Cores A/B tests (LinkedIn post)", "https://ca.linkedin.com/in/ailis"),
    ("Ipsos, Recognisably You", "https://www.ipsos.com/en-ch/recognisably-you"),
    ("University of Missouri thesis on sonic logos", "https://mospace.umsystem.edu/items/3ef128aa-1dc9-4777-b69a-17bd1b1607bb"),
    ("Clio secret shopper, 2024", "https://www.clio.com/about/press/clios-legal-trends-report-reveals-law-firms-struggle-to-respond-to-client-inquiries/"),
    ("Above the Law on the Clio study", "https://abovethelaw.com/2024/10/law-firms-failing-at-the-single-most-basic-lawyering-task/"),
    ("Valve+Meter response time study", "https://www.proremodeler.com/business/financials/article/55187904/a-5-day-look-at-response-times"),
    ("Service Direct, call answer rate (97% guessed, 66% measured)", "https://blog.servicedirect.com/why-you-need-to-know-your-call-answer-rate"),
    ("Service Direct, home service call performance report", "https://blog.servicedirect.com/home-service-call-performance-report"),
    ("Invoca, 2026 home services benchmarks (52% of callers reach a person)", "https://invoca.com/reports/the-invoca-home-services-lead-conversion-benchmarks-report-2026"),
    ("Recording consent by state, RCFP", "https://www.rcfp.org/introduction-to-reporters-recording-guide/"),
    ("Artisan backs away from its slogan, Fast Company", "https://www.fastcompany.com/91589172/artisan-ai-stop-hiring-humans-new-marketing"),
    ("Trades creators on TikTok, Dwell", "https://dwell.com/article/how-tiktok-is-changing-the-trades-home-maintenance-influencers-f83692d0"),
    ("ServiceTitan podcast interviews with trades creators", "https://www.servicetitan.com/podcast/armando-ramos-interview"),
    ("Housecall Pro, HVAC social media", "https://www.housecallpro.com/resources/hvac-social-media-marketing/"),
    ("Faceless business documentary formats, OutlierKit", "https://outlierkit.com/resources/faceless-business-documentary-channels/"),
    ("ElevenLabs HVAC demo agent", "https://elevenlabs.io/ai-answering-service/hvac"),
    ("Beside live demo line", "https://www.beside.com/industries/hvac"),
    ("Home service owner podcasts, ServiceTitan", "https://www.servicetitan.com/blog/best-hvac-podcasts"),
    ("HVAC influencers 2026, ServiceTitan", "https://www.servicetitan.com/blog/hvac-influencers"),
]
