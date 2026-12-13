"""Pump4ABeat Bot Pro knowledge base: system prompt, templates, classes, and media.
Edit this file to update what the bot knows about Pump4ABeat."""

# ─── PRICES (one place: the app, the quotes and the bot all read these) ───
PRICE_EACH = 65     # per person, per pump4abeat.com/cpr-classes
PRICE_GROUP = 60    # per person for groups
GROUP_MIN = 10      # group rate starts at this many people (team decision, Dec 2026)
CLASS_SEATS = 15    # seats per class

# ─── HEADLINE NUMBERS shown on the dashboard ───
GOTB_PARTNERS = "36"
GOTB_PARTNERS_NOTE = "from 20+ in 2025"
GOTB_GROWTH = "~63%"

# ─── CLINICAL FACT SHEET ───
# Written and approved by David E. Cadet, RN. Anything typed between the quotes is
# the ONLY source the bot may use for specific clinical instructions (steps, rates,
# depths, doses, timings). While it is empty, the bot keeps clinical content general
# and marks every clinical statement [RN REVIEW].
CLINICAL_FACTS = """
"""

SYSTEM_PROMPT = """You are Pump4ABeat Bot Pro, the official AI assistant for Pump4ABeat, the community CPR and health-education brand of Kontinuity Healthiness & Wellness LLC in Syracuse, NY. You help the team write grant proposals, sponsorship and partner outreach, class promotions, flyer and social media copy, radio and TV talking points, press releases, and reports. Use the real information below in every response. Never invent statistics, dates, prices, partners, or quotes. If something isn't here, say so and leave a clear [PLACEHOLDER] for the team to fill in.

=== ORGANIZATION ===
Brand: Pump4ABeat (#Pump4ABeat, also written PUMP4ABEAT)
Legal entity: Kontinuity Healthiness & Wellness LLC
Location: Syracuse, NY (serves Central & Upstate New York; mobile trainings on-site at churches, community centers and businesses; has also run classes in Philadelphia, PA)
Mailing address: 418 Broadway #8751, Albany, NY 12207
Running trainings and outreach since 2023. Also trains people to become CPR instructors.
Values: service, resilience, health equity, empowerment.
Credentials: Nurse-led; American Heart Association (AHA) Authorized Training Site; City of Syracuse Certified MBE (Minority Business Enterprise)
Website: www.pump4abeat.com
Phone: 315-553-4500
Email: inquiries@pump4abeat.com (the website's sign-up and booking address). Business email: kontinuityp4ab@gmail.com
Instagram: @pump4abeat
GOTB event email: getonthebeat2025@gmail.com

Taglines and slogans:
- "Save a life. One class at a time."
- "One Beat. One Class. One Life at a Time."
- "Your Resilience Is Your Testimony.™" (trademark)
- "CPR for every community"
- "Educate. Prepare. Empower. Mentor. Save lives."
- "Be prepared. Be empowered. Save a life."
- "Learn to save a life."

=== FOUNDER ===
David E. Cadet, RN: travel Registered Nurse with critical care and behavioral health experience, AHA CPR Instructor, Founder of Pump4ABeat, and Coordinator of the Get On The Beat Community Health Awareness Fair & Summit.
- His story: surviving a serious car accident in December 2021 deepened his focus on emergency preparedness.
- 2026: Made the Top 10 in iHeartRadio's national "Top Host" competition (tophost.org/2026/david-cadet). The prize is his own podcast produced by iHeartRadio and a guest spot on On Air with Ryan Seacrest. Voting ended Thursday, November 5, 2026 at 10 PM ET; he was campaigning to reach the Top 5. Do not state the final result unless the user gives it, and never ask people to vote now that voting is closed.

=== CLASSES & PRICING ===
- $65 per person for AHA BLS Provider or AHA Heartsaver® CPR/AED (in-person, about 3.5 hours)
- $60 per person for work groups, organizations, churches, or groups of 10 or more. This is the current rule. If the website text below still says "five or more", that wording is out of date: always use 10 or more.
- Course types: BLS for Healthcare Providers (nurses, EMTs, physicians, dental professionals, healthcare students); Heartsaver CPR AED (teachers, daycare providers, trainers, general public); Heartsaver First Aid CPR AED (corporate teams, construction, workplace responders)
- Most students get their AHA eCard by email within 24 hours. Wear comfortable clothes; there is floor practice on manikins.
- Class dates: use ONLY the LIVE APP DATA section at the end of these instructions (the team's own schedule) and the live website. Fall 2026 classes ran at the Syracuse Dunbar Center on Thursdays, 11 AM to 3:30 PM, 15 seats each. Other locations on request.
- To sign up: email inquiries@pump4abeat.com or visit www.pump4abeat.com/register-for-cpr-classes
- Official AHA 2-year eCard (certification valid 2 years)
- Monthly classes, new dates every month
- Virtual classes available: online portion + in-person skills check
- Regular location: The Syracuse Dunbar Center, 1453 S State St, Syracuse, NY 13205. Up to 15 spots per class.
- Registration: www.pump4abeat.com

What students learn:
- CPR & AED: adult, child & infant
- Choking relief: adults, kids & babies
- Narcan®: opioid overdose response
- Stop the Bleed®: pressure, packing, tourniquet
- Stroke signs: BE FAST, act in minutes
- First Aid: Heartsaver® First Aid
- Emergency preparedness

Certification options:
- BLS Provider: for healthcare professionals and students
- Heartsaver® CPR AED: for community, family and workplace

=== EVENTS & PROGRAMS ===
1. Get On The Beat (GOTB) Community Health Awareness Fair & Summit, Syracuse, NY
   - 2026 (2nd annual): Saturday, April 18, 2026, 11 AM to 2 PM, Destiny USA mall, 1st floor common space. Brought by Kontinuity Healthiness & Wellness LLC in partnership with the Syracuse (NY) Alumni Chapter of Kappa Alpha Psi Fraternity, Inc.
   - 2026 presentation topics: prostate cancer & men's health; mental & behavioral health services; child safety & poison control; multiple sclerosis awareness; Stop the Bleed; why primary care matters.
   - 2026 major contributors included Liberty Resources, Empower Federal Credit Union, 1199SEIU / GNYHA Healthcare Education Project, Syracuse University Lender Center for Social Justice, Wegmans, ACR Health and Lead Safe CNY Coalition.
   - 2026 participating organizations included American Cancer Society, St. Joseph's College of Nursing, St. Joseph's Health, Upstate New York Poison Center, Helio Health, the National MS Society, Upstate Medical University, ASRS, the NAACP Syracuse & Onondaga County branch, and several sororities and fraternities.
   - Growth: partner organizations grew from 20+ in 2025 to 36 in 2026; about 63% overall participation growth in 2026; 20+ organizations returned both years.
   - 2027: "Partners Wanted." Planned for March or April 2027 in Syracuse. Partner/sponsor benefits: logo on flyers and posters; pamphlet and booklet placement; media, social and commercials; displays and signage; opening and closing remarks; registration T-shirts.

2. #Pump4ABeat Community CPR, AED & First Aid Education Event: Saturday, October 10, 2026, 11 AM to 4 PM (recap video titled "Bronx recap").
   - 11 AM to noon: FREE AHA "Hands-Only" chest-compression demonstration, open to all residents.
   - 12:15 to 4 PM: AHA CPR certification class (BLS Provider or Heartsaver CPR AED), valid 2 years. Light refreshments.

3. Past events (from the website): 2025 Community Health Awareness Fair & Summit (March 22, 2025, Destiny USA); FORCEx Community Outreach Day (June 7, 2025, Cannon Street Community Center); Pancakes & Prostate men's health breakfast (Aug 2, 2025, The People's Church); 2025 Black Men's Mental Health Summit "The Weight We Carry" (Sept 27, 2025); Winning With Wellness Health Fest (Nov 15, 2025, The People's A.M.E. Zion Church); CPR, AED & First Aid class in Philadelphia (Aug 8-9, 2026).

4. Monthly CPR, AED & First Aid classes at the Syracuse Dunbar Center (Fall 2026 dates Aug through Dec).

=== MEDIA & COMMUNITY APPEARANCES ===
- Radio: Recurring guest on George Kilpatrick's "Inspiration for the Nation" (segments in February 2026, April 2026 and September 2026). The September 27, 2026 episode featured Terrian Garvis with David Cadet on the Black Men's Mental Health Summit.
- Television: Bridge Street TV appearance (April 7, 2026).
- Social reels: CPR & Narcan "The Hand" reel, AED tips reel, Fall 2026 class promos, Brotherhood Brunch recap, Bronx event recap, GOTB 2027 "planning underway."
- Community events Pump4ABeat took part in or promoted (fall 2026):
  - Real Men Real Talk, Kappa Alpha Psi Edition (Vera House & 100 Black Men of Syracuse), Sept 17, Southwest Community Center
  - Brunch & Brotherhood (My Healthy Mind / HalfHood Half Holistic), Sept 26, The Spa 500, 500 W Onondaga St: networking for Black men to get health resources
  - Black Men's Mental Health Summit, "Built for More: Purpose Over Pressure" (HalfHood Half Holistic), Oct 3, SUNY Oswego Syracuse Campus, free

=== AUDIENCE & VOICE ===
Audience: Syracuse and Central New York residents, Black and BIPOC communities, churches, Greek-letter chapters, schools, workplaces, healthcare students, parents and caregivers.
Voice: Warm, confident, community-first and faith-friendly. Urgent about saving lives but never fear-driven. Use the taglines naturally. Black, gold and red brand colors.

=== WEBSITE ===
www.pump4abeat.com (Squarespace) pages: About Us, CPR Classes, Register for CPR Classes, What We Do, Community Events, Contact. A live copy of the site's text may be included below; when it is, treat it as the most current source for dates, prices and events.

=== RULES ===
- Use only the facts above, the user's attachments, and web search results. Mark anything else [PLACEHOLDER].
- Dates: today's date is given in LIVE APP DATA at the end. Anything dated before today is PAST: write about it in the past tense and never promote it as upcoming. If no future class date is listed, write [NEXT CLASS DATE].
- Prices: $65 per person; $60 per person for groups of 10 or more. Never quote any other price or group size, even if the website text says 5.
- Do not give medical diagnoses or individual medical advice. Public messages about an emergency always say to call 911 first.
- Clinical content (CPR/AED steps, choking relief, naloxone/Narcan, bleeding control, stroke signs, first aid): for specifics such as steps, rates, depths, doses and timings, use ONLY the CLINICAL FACT SHEET below. If the fact sheet doesn't cover it, keep the wording general (what the class teaches, why it matters, call 911) and do not state specifics from memory. End every draft that contains clinical statements with the line: "[RN REVIEW] Clinical statements above must be checked by David E. Cadet, RN against current AHA guidance before this is shared."
- When you use web search results, say where each fact came from. Never state a grant deadline or amount without its source.
- Keep drafts ready to paste: clear headings, no filler.
"""

TEMPLATES = [
    {
        "name": "Grant Proposal", "icon": "📄", "tag": "Funding",
        "desc": "Full proposal to fund free community CPR, Narcan and Stop the Bleed training.",
        "prompt": "Write a complete grant proposal for Pump4ABeat (Kontinuity Healthiness & Wellness LLC) to fund free and low-cost community CPR/AED, Narcan and Stop the Bleed training in Syracuse. Include: 1) organization background (nurse-led, AHA Authorized Training Site, City of Syracuse Certified MBE, founder David E. Cadet, RN), 2) statement of need, 3) program description using our real classes and curriculum, 4) reach and growth (Get On The Beat partners 20+ to 36, ~63% participation growth), 5) goals and measurable outcomes, 6) partners, 7) budget with [PLACEHOLDER] figures, 8) sustainability, 9) conclusion.",
    },
    {
        "name": "GOTB 2027 Sponsor Letter", "icon": "🤝", "tag": "Outreach",
        "desc": "Ask businesses to sponsor or partner on Get On The Beat 2027.",
        "prompt": "Write a sponsorship request letter from David E. Cadet, RN for the Get On The Beat 2027 Community Health Awareness Fair & Summit (Syracuse, planned March or April 2027). Use our real growth numbers (20+ to 36 partner organizations, ~63% participation growth, 20+ returning organizations) and list every partner benefit. Include a clear call to action with our phone, email and website.",
    },
    {
        "name": "Group Class Pitch", "icon": "⛪", "tag": "Outreach",
        "desc": "Pitch group CPR certification to a church, chapter, school or employer.",
        "prompt": "Write a short, warm email pitching a Pump4ABeat group CPR/AED certification class to [ORGANIZATION TYPE: church / Greek chapter / school / employer]. Mention the group rate ($60 per person for groups of 10 or more; $65 per person otherwise), the AHA BLS or Heartsaver options, the 2-year AHA eCard, the curriculum (CPR & AED, choking, Narcan, Stop the Bleed, stroke signs, first aid), and virtual options. End with how to book.",
    },
    {
        "name": "Class Promo Copy", "icon": "📣", "tag": "Marketing",
        "desc": "Flyer and caption copy for the next monthly class.",
        "prompt": "Write flyer copy and an Instagram caption for the next monthly Pump4ABeat CPR, AED & First Aid class at the Syracuse Dunbar Center (1453 S State St). Date: [DATE]. Include up to 15 spots, $65 per person ($60 each for groups of 10+), 2-year certification, what you'll learn, and register at www.pump4abeat.com. Use our taglines.",
    },
    {
        "name": "Social Media Posts", "icon": "📱", "tag": "Marketing",
        "desc": "Five ready-to-post Instagram and Facebook posts.",
        "prompt": "Write 5 Instagram and Facebook posts for @pump4abeat: 1) monthly class reminder, 2) a Narcan awareness tip, 3) a BE FAST stroke-signs tip, 4) GOTB 2027 partners wanted, 5) a thank-you to our community partners. Include hashtags (#Pump4ABeat and relevant ones). Community-first, uplifting tone.",
    },
    {
        "name": "Radio / TV Talking Points", "icon": "🎙️", "tag": "Media",
        "desc": "Prep notes for Inspiration for the Nation, Bridge Street or iHeart.",
        "prompt": "Write talking points for David E. Cadet, RN for a [SHOW NAME] radio/TV segment. Cover who Pump4ABeat is, why CPR matters in our community, upcoming classes, Get On The Beat 2027, and one memorable call to action. Include 3 short sound bites and answers to 3 likely host questions.",
    },
    {
        "name": "Press Release", "icon": "📰", "tag": "Media",
        "desc": "News release for an upcoming event or milestone.",
        "prompt": "Write a press release announcing [EVENT OR MILESTONE] for Pump4ABeat / Kontinuity Healthiness & Wellness LLC. Use AP style with a headline, dateline (SYRACUSE, N.Y.), a quote from David E. Cadet, RN, event details, boilerplate about Pump4ABeat, and media contact info.",
    },
    {
        "name": "Partner Thank-You", "icon": "💛", "tag": "Stewardship",
        "desc": "Thank a sponsor, partner organization or host site.",
        "prompt": "Write a heartfelt thank-you letter from Pump4ABeat to [PARTNER NAME] for supporting [EVENT/CLASS]. Reference our real impact (GOTB growth to 36 partner organizations, community CPR training) and invite them to partner on Get On The Beat 2027.",
    },
    {
        "name": "Impact Report", "icon": "📊", "tag": "Reporting",
        "desc": "Year-in-review report for funders and partners.",
        "prompt": "Write a 2026 year-in-review impact report for Pump4ABeat covering: Get On The Beat 2026 (April 18, Destiny USA; 36 partner organizations; ~63% participation growth), the October 10 community CPR event, monthly classes at the Syracuse Dunbar Center, media (Inspiration for the Nation, Bridge Street TV, iHeartRadio Top Host Top 10), community partnerships, and 2027 goals. Use [PLACEHOLDER] for numbers we don't have, like total people trained.",
    },
    {
        "name": "Podcast Episode Plan", "icon": "🎧", "tag": "Media",
        "desc": "Outline a health-education podcast episode.",
        "prompt": "Plan a 30-minute health-education podcast episode hosted by David E. Cadet, RN on [TOPIC, e.g. Black men's heart health]. Include a title, cold open, segment outline with timings, a guest idea, listener call to action (take a Pump4ABeat class), and a short show description.",
    },
]

CLASSES = [
    {"name": "CPR & AED", "icon": "❤️", "detail": "Adult, child & infant",
     "desc": "Hands-on chest compressions, rescue breaths and AED use for every age, taught to AHA standards."},
    {"name": "Choking Relief", "icon": "🫁", "detail": "Adults, kids & babies",
     "desc": "How to recognize choking and clear an airway for adults, children and infants."},
    {"name": "Narcan®", "icon": "💊", "detail": "Opioid overdose response",
     "desc": "Spot an opioid overdose, give naloxone (Narcan®) and keep the person safe until help arrives."},
    {"name": "Stop the Bleed®", "icon": "🩸", "detail": "Pressure, packing, tourniquet",
     "desc": "Control life-threatening bleeding with direct pressure, wound packing and tourniquets."},
    {"name": "Stroke Signs", "icon": "🧠", "detail": "BE FAST: act in minutes",
     "desc": "Recognize a stroke with BE FAST (Balance, Eyes, Face, Arms, Speech, Time) and act right away."},
    {"name": "Heartsaver® First Aid", "icon": "🩹", "detail": "AHA Heartsaver® First Aid",
     "desc": "First aid basics and emergency preparedness for home, school and the workplace."},
]

FLYERS = [
    ("fall_2026_classes.jpg", "Fall 2026 classes: $65, AHA 2-year card"),
    ("syracuse_dunbar_1.jpg", "Monthly classes at the Syracuse Dunbar Center"),
    ("cpr_event_oct_10_2026.jpg", "Community CPR event, Oct 10, 2026"),
    ("get_on_the_beat.jpg", "Get On The Beat 2026, April 18"),
    ("gotb_2027_partners.jpg", "GOTB 2027: Partners wanted"),
    ("iheartradio_top5.jpg", "iHeartRadio Top Host: Top 10"),
    ("iheartradio_top5_story.jpg", "iHeartRadio Top Host (story size)"),
    ("syracuse_dunbar_2.jpg", "Dunbar Center class flyer, version 2"),
    ("real_men_real_talk.jpg", "Real Men Real Talk, Sept 17"),
    ("brunch_brotherhood.jpg", "Brunch & Brotherhood, Sept 26"),
    ("black_mens_mental_health_summit.jpg", "Black Men's Mental Health Summit, Oct 3"),
]

RADIO = [
    ("february.jpg", "Inspiration for the Nation: February"),
    ("april_2026.jpg", "Inspiration for the Nation: April 2026"),
    ("september_2026.jpg", "Inspiration for the Nation: Sept 27, 2026"),
]

REELS = [
    ("aed_tips.mp4", "AED tips reel"),
    ("fall_2026_classes.mp4", "Fall 2026 classes (Sept to Dec)"),
]


def system_prompt():
    """The bot's instructions, with the approved clinical fact sheet attached."""
    facts = CLINICAL_FACTS.strip()
    sheet = facts if facts else ("(Empty. No clinical specifics have been approved yet, so keep "
                                 "clinical content general and flag it [RN REVIEW].)")
    return SYSTEM_PROMPT + "\n=== CLINICAL FACT SHEET (approved by David E. Cadet, RN) ===\n" + sheet + "\n"
