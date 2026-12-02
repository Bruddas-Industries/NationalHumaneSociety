"""
National Humane Society — copy and data carried over from the live site.

Everything in this file was taken from nationalhumanesociety.org (the current
Webflow site) on 2026-10-08. build.py owns layout and navigation; this file
owns the facts. If the client changes a price, a date, a rule or a prize,
change it here and re-run `python build.py`.
"""

# ---------------------------------------------------------------------------
# Organization facts
# ---------------------------------------------------------------------------
# Not shown anywhere on the site (CJ, 2026-10-15). Kept on record for tax
# receipts and donor emails in the WordPress build.
EIN = "58-2399783"
ADDRESS_LINES = ["National Humane Society", "406 Suburban DR #364", "Newark, DE 19711"]
ORDER_LINE = "844-807-4052"
CUSTOMER_SERVICE = "877-285-0710"
# The current site's second customer service number: the FAQ gives it next to
# 877-285-0710, and the Donate form's note gives it on its own.
CUSTOMER_SERVICE_LOCAL = "302-369-6532"
EMAIL = "info@nationalhumanesociety.org"
SOCIAL = [
    ("Instagram", "https://www.instagram.com/nationalhumane/"),
    ("LinkedIn", "https://www.linkedin.com/company/national-humane"),
    ("Facebook", "https://www.facebook.com/nationalhumane"),
    ("X", "https://twitter.com/NationalHumane"),
]

# prize-tesla-y.jpg is from Wikimedia Commons (cropped): "26 Tesla Model Y Long
#   Range" by HJUdall, CC0, https://commons.wikimedia.org/wiki/File:26_Tesla_Model_Y_Long_Range.jpg
# prize-lucid-gravity.jpg is the current site's photo again (client, 2026-11-10).
LIVE_SITE = "https://www.nationalhumanesociety.org"

# ---------------------------------------------------------------------------
# Sweepstakes facts
# ---------------------------------------------------------------------------
# The Sweepstakes and Raffle Plus drawings are held every six months, so this
# date moves twice a year. It is the only place the date is written: the hero,
# the entry forms, the Rules and the FAQ all read it from here.
DRAWING_DATE = "December 31, 2026"

# (tickets, bonus tickets, sweepstakes price, raffle plus price, most popular?)
# Client, call with CJ (2026-11-17): each bundle is paid tickets plus bonus
# tickets, and Raffle Plus costs $100 more than Sweepstakes for the same bundle.
# Most Popular is the middle bundle (3 tickets + 2,500 bonus), the one with the
# 2,500 tickets that was Most Popular before.
TICKET_TIERS = [
    (1, 50, 25, 125, False),
    (3, 2500, 75, 175, True),
    (10, 6000, 250, 350, False),
]

# Every car a winner can choose: the same list on both entry forms, in the
# Sweepstakes and Raffle Plus page galleries and in the prize lineup.
# Source: the live entry forms, confirmed by CJ on 2026-10-15 as the correct
# prize list, with the Rivian (R1T, R1S) and the Lucid (Gravity, Air) each
# offered as two models instead of one. (The Ford F-150 Lightning on the live
# EV page is not a prize; CJ.)
# Grouped by make here; the live forms list them in no particular order.
# (label as shown on the forms, thumbnail, prize page)
CAR_PRIZES = [
    ("Porsche 911 Carrera Cabriolet", "prize-porsche-911.webp", "new-porsche-sweepstakes.html"),
    ("Electric Porsche Taycan", "prize-porsche-taycan.jpg", "new-porsche-sweepstakes.html"),
    ("Macan S", "prize-porsche-macan.webp", "new-porsche-sweepstakes.html"),
    ("1965 Porsche", "prize-porsche-1965.jpg", "1965-porsche-sweepstakes.html"),
    ("Corvette", "prize-corvette-new.jpg", "new-corvette-sweepstakes.html"),
    ("Corvette E-Ray", "prize-corvette-eray.webp", "new-corvette-sweepstakes.html"),
    ("Classic 1967 Corvette", "prize-corvette-classic.jpg", "classic-corvette-sweepstakes.html"),
    ("Tesla Y", "prize-tesla-y.jpg", "tesla-sweepstakes.html"),
    ("Rivian R1T", "prize-rivian.jpg", "ev-sweepstakes.html"),
    ("Rivian R1S", "prize-rivian-r1s.avif", "ev-sweepstakes.html"),
    ("Lucid Gravity", "prize-lucid-gravity.jpg", "lucid.html"),
    ("Lucid Air", "prize-lucid-air.webp", "lucid.html"),
    ("Cadillac Escalade", "prize-cadillac-escalade.avif", "cadillac-sweepstakes.html"),
]

# Sweepstakes: one car or the cash. (label, thumbnail or None for cash)
SWEEPSTAKES_PRIZE_OPTIONS = [(label, image) for label, image, _page in CAR_PRIZES] + [
    ("$50,000 Cash", None),
]

# Raffle Plus: any two cars, or one car and $50,000, or $100,000 on its own.
# (label, thumbnail or None for cash, kind)
# kind: "car", "cash" ($50,000, pairs with one car) or "all" ($100,000, on its own)
RAFFLE_PLUS_PRIZE_OPTIONS = [(label, image, "car") for label, image, _page in CAR_PRIZES] + [
    ("$50,000 Cash", None, "cash"),
    ("$100,000 Cash", None, "all"),
]

AD_SOURCES = ["Postcard", "Email", "Instagram", "Facebook", "Google Ad",
              "Google Search", "Other (Enter in comment)"]

# One entry per prize page on the live site. Headlines are the live ones,
# except the Rivian and Lucid pages, which both said "Win a new EV" (CJ,
# 2026-10-18).
# slug, card label, headline, sub-headline, tagline, card image, cars
# car = (name, model-year note, image, [(spec label, value), ...])
PRIZES = [
    ("new-porsche-sweepstakes.html", "Porsche", "Win a new Porsche",
     "911 Carrera Cabriolet, Taycan, Macan", "Accept No Substitute.",
     "prize-porsche-911.webp", [
        ("Porsche 911 Cabriolet", "2027 Model", "prize-porsche-911.webp", [
            ("Engine", "DOHC 24-valve flat-6, aluminum block and heads, direct fuel injection"),
            ("Transmission", "6-speed manual, 7-speed dual-clutch automatic"),
            ("Horsepower", "388 hp @ 8400 rpm"),
            ("Torque", "334 lb-ft @ 6100 rpm"),
            ("Top speed", "181 mph"),
            ("Acceleration", "60 mph: 3.9 sec"),
        ]),
        ("Porsche Taycan S", "2027 Model", "prize-porsche-taycan.jpg", [
            ("Electric motor", "560 kW, Overboost Power with Launch Control"),
            ("Transmission", "2-speed transmission on the rear axle"),
            ("Horsepower", "402 hp, Overboost Power with Launch Control"),
            ("Torque", "254 lb-ft (max. torque with Launch Control)"),
            ("Top speed", "143 mph"),
            ("Acceleration", "0–60 mph with Launch Control 5.1 s"),
        ]),
        ("Porsche Macan", "2027 Model", "prize-porsche-macan.webp", [
            ("Engine", "2.0-liter turbocharged 4-cylinder engine"),
            ("Transmission", "7-speed Porsche Doppelkupplung (PDK) transmission"),
            ("Horsepower", "261 hp"),
            ("Torque", "295 lb-ft"),
            ("Acceleration", "0–60 mph: 4.3 s"),
        ]),
     ]),
    ("1965-porsche-sweepstakes.html", "1965 Porsche", "Win a 1965 Porsche",
     "356C", "", "prize-porsche-1965.jpg", [
        ("1965 Porsche 356C", "", "prize-porsche-1965.jpg", [
            ("Engine", "Displacement 1582 cc | 96.5 cu in. | 1.6 L"),
            ("Transmission", "4 Manual"),
            ("Horsepower", "74 BHP (54.464 KW) @ 5200 RPM"),
            ("Torque", "88 Ft-Lbs (119 NM) @ 3600 RPM"),
            ("Top speed", "106.898 mph"),
            ("Acceleration", "0–60 mph 13.5 seconds"),
        ]),
     ]),
    ("new-corvette-sweepstakes.html", "Corvette", "Win a new Corvette",
     "Stingray, EV E-Ray", "Ultimate Thrill", "prize-corvette-new.jpg", [
        ("Corvette Stingray", "2027 Model", "prize-corvette-new.jpg", [
            ("Engine", "6.2-liter V8"),
            ("Transmission", "8-speed dual-clutch automatic"),
            ("Horsepower", "525 hp"),
            ("Torque", "520 lb-ft"),
            ("Top speed", "194 mph"),
            ("Acceleration", "0–60 in 3.3 seconds"),
        ]),
        ("EV Corvette E-Ray", "2027 Model", "prize-corvette-eray.webp", [
            ("Engine", "6.2-liter V8"),
            ("Transmission", "8-speed automatic transmission"),
            ("Horsepower", "655 hp"),
            ("Torque", "470 lb-ft"),
            ("Top speed", "184 mph"),
            ("Acceleration", "0–60 in 2.5 seconds"),
        ]),
     ]),
    ("classic-corvette-sweepstakes.html", "Classic Corvette", "Win a Classic Corvette",
     "1967 Stingray", "", "prize-corvette-classic.jpg", [
        ("Classic Corvette 1967 Stingray", "", "prize-corvette-classic.jpg", [
            ("Engine", "16-valve V-8 427 cu in (6994 cc)"),
            ("Transmission", "4-speed manual"),
            ("Horsepower", "435 HP @ 5800 RPM"),
            ("Torque", "460 LB-FT @ 4000 RPM"),
            ("Top speed", "142 mph"),
            ("Acceleration", "0–60 mph 4.7 seconds"),
        ]),
     ]),
    ("tesla-sweepstakes.html", "Tesla", "Win a new Tesla Y",
     "", "", "prize-tesla-y.jpg", [
        ("Tesla Y (Long Range)", "2027 Model", "prize-tesla-y.jpg", [
            ("Engine", "Electric Dual Motor All-Wheel Drive, range 330 mi"),
            ("Transmission", "Single-speed"),
            ("Horsepower", "456 HP"),
            ("Torque", "247 lb·ft (335 N·m)"),
            ("Top speed", "155 mph"),
            ("Acceleration", "0–60 mph 3.5 seconds"),
        ]),
     ]),
    ("ev-sweepstakes.html", "Rivian", "Win a new Rivian",
     "Rivian", "", "prize-rivian.jpg", [
        ("Rivian R1T", "2027 Model", "prize-rivian.jpg", [
            ("Range", "260 to 314 mi battery-only"),
            ("Towing capacity", "11,000 lbs"),
            ("Battery charge", "13h at 220V"),
            ("Horsepower", "600 to 835 hp"),
        ]),
        ("Rivian R1S", "2027 Model", "prize-rivian-r1s.avif", [
            ("Range", "270 miles"),
            ("0–60", "4.5 sec"),
            ("Horsepower", "553 hp"),
        ]),
     ]),
    ("lucid.html", "Lucid", "Win a new Lucid",
     "Lucid", "", "prize-lucid-gravity.jpg", [
        ("Lucid Gravity", "2027 Model", "prize-lucid-gravity.jpg", [
            ("Range", "up to 450 mi"),
            ("0–60", "3.4 sec"),
            ("Horsepower", "828 hp"),
        ]),
        ("Lucid Air", "2027 Model", "prize-lucid-air.webp", [
            ("Range", "up to 420 miles"),
            ("0–60", "4.5 sec"),
            ("Horsepower", "430 hp"),
        ]),
     ]),
    ("cadillac-sweepstakes.html", "Cadillac", "Win a new Cadillac",
     "", "Accept No Substitute.", "prize-cadillac-escalade.avif", [
        ("Cadillac Escalade", "2027 Model", "prize-cadillac-escalade.avif", [
            ("Engine", "6.2L V8 with premium gasoline"),
            ("Horsepower", "420 hp"),
            ("Torque", "460 lb-ft with premium gasoline"),
            ("Towing capacity", "8100 lbs max available on 2WD models"),
        ]),
     ]),
]

# In the order published on /sweepstakes-rules, plus the 18+ age rule from the
# FAQ (added at CJ's request, 2026-10-18). Wording is verbatim except two
# "it's" -> "its" fixes (CJ, 2026-10-19). The published rule 1 (ticket prices
# and payment methods) is removed at the client's request (call with CJ,
# 2026-10-29). Cash amounts drop the cents, as everywhere else on the site (CJ,
# 2026-11-01).
RULES = [
    "Winner will be announced at time and place of drawing.",
    "All entries to \"the presenter\" will remain property of the presenter.",
    "All tickets will be sent within 48 hours via email or USPS.",
    "By entering, entrants release the \"presenter\" and its members, agents, employees and other related entities from any and all liabilities with respect to the prize.",
    "By entering winners consent to promotional use of their names and likeness without additional compensation.",
    "Need not be present to win.",
    "All decisions and interpretations of the rules and regulations are of the National Humane Society and its judgment is final.",
    "The event is subject to all federal rules, local laws and regulations and is void where prohibited by law.",
    "Entrants must be 18 years of age or older.",
    "All employees of the sponsoring organization and their families are not eligible to win.",
    "The winner of the prize must enter into contract within 30 days of selection of the winner and agree to execute all the documents necessary to effect the intent of these rules and accomplish the transfer of title.",
    "Payment of all applicable federal, state and local taxes, fees and surcharges, tags and registrations fees are the responsibility of the winner, who must provide proof of insurance to take delivery.",
    "Failure of the winner to claim the prize within 30 days will result in forfeiture of the prize.",
    "If the winner bought a Raffle Plus ticket they have their choice of any 2 cars or 1 car and the cash prize. Without Raffle Plus the winner has a choice of either any one car, or $50,000 cash. If the cash prize is selected it will be paid in 3 installments, 60 days apart.",
    "The prize is not transferable.",
    "In the case of a dispute or a disqualification the decision of the \"presenter\" shall be deemed final, conclusive and not subject to review.",
    "NHS officials reserve the right to amend any of the rules including the postponement of the drawing at any time and are not subject to review.",
    "By entering or accepting a prize winners agree to be bound by these official rules.",
    "If a prize is not generally available at programs end, a substitution of equal value will be made at the sponsors sole discretion.",
    "If a minimum number of tickets are not sold the prize becomes a cash amount of the net proceeds to be determined by the National Humane Society.",
    "The NHS reserves the right to refuse anyone from participating in any of its drawings that they deem detrimental to the drawing or the charity.",
    f'Drawing date <strong class="faq-date">{DRAWING_DATE}</strong>.',
    "No purchase is necessary. Please send a self-addressed stamped envelope to NHS 406 Suburban Dr #364 Newark, DE 19711.",
]

# (question, answer html) from /faq. Two answers on the live page still carry a
# 2025 drawing date and a different mailing address; those are swapped for the
# values used everywhere else on the site and called out in a review note.
FAQ = [
    ("How old do I have to be to purchase a Sweepstakes or Raffle Plus ticket?",
     "<p>You must be 18 years or older to purchase a ticket for our Sweepstakes or Raffle Plus.</p>"),
    ("How do I purchase a Sweepstakes or Raffle Plus ticket?",
     "<p>Sweepstakes and Raffle Plus tickets are on sale on our website. Place an order online, send a check to 406 Suburban DR #364, Newark, DE 19711 or call our order line at 844-807-4052.</p>"
     f'<p>The winning ticket will be drawn on <strong class="faq-date">{DRAWING_DATE}</strong>.</p>'),
    ("Can I buy a ticket as a gift for or on behalf of someone else?",
     "<p>Yes! To purchase an entry for someone else, simply use their name and contact information when completing your purchase.</p>"),
    ("How can I get a copy of my ticket?",
     "<p>Your ticket numbers will be emailed or mailed to you within 48 hours of your purchase.</p>"),
    ("How will the winners be informed?",
     "<p>The lucky prize winner will receive a phone call directly from us immediately following the drawings. In the event that we cannot reach winners by phone, we will email them.</p>"),
    ("Do I have to be present for the drawing in order to win?",
     "<p>No, winners do not need to be present to win.</p>"),
    ("What is the value of the prizes?",
     "<p>Varies depending on the car or cash prize selected.</p>"),
    ("When are the drawings?",
     f'<p>The winning ticket will be drawn on <strong class="faq-date">{DRAWING_DATE}</strong>.</p>'),
    ("What percentage of the money raised goes to charity?",
     "<p>100% of your donation goes to the National Humane Society, a 501(c)(3) organization.</p>"
     "<p>All of the donations benefit animal shelters, Spay and Neuter programs to help reduce the large number of unwanted animals born in the US each year, Veterinarian bills for pet owners and other animal related aspects of our charitable mission.</p>"
     "<p>A few of the groups that have benefited from donations are: Second Chance Animal Rescue Society, The Humane Society of the United States, American Society for the Prevention of Cruelty to Animals, San Francisco Humane Society, Jacksonville Humane Society among many others.</p>"),
    ("Is there a limit on how many people can enter?",
     "<p>Yes. Only 1,000 participants can purchase tickets for each drawing.</p>"),
    ("Who provides the prizes?",
     "<p>Cars are provided by Winner Automobile Group of Delaware and Porsche of Delaware.</p>"),
    ("If I still have questions about the National Humane Society's Sweepstakes or Raffle Plus, who do I contact?",
     "<p>Send an e-mail to <a href=\"mailto:info@nationalhumanesociety.org\">info@nationalhumanesociety.org</a> or call us at 877-285-0710 or 302-369-6532 and we will gladly clear up any questions you may have!</p>"),
]

# (name, state, image file or None) in the order shown on /previous-winners.
WINNERS = [
    ("Timothy M", "IL", None),
    ("William O", "VT", None),
    ("Lloyd G", "HI", "winner-lloyd.png"),
    ("Mike T", "CA", None),
    ("Anthony J", "MI", None),
    ("D Johnson", "WA", None),
    ("Henry C", "AL", "winner-henry.png"),
    ("Tony L", "FL", "winner-nhs-pic.jpg"),
    ("Matthew B", "MI", "winner-gonzo.jpg"),
    ("Don R", "AK", None),
    ("Vicki S", "IN", "winner-vicki.jpg"),
    ("Brent M", "Canada", "winner-brent.jpg"),
    ("David M", "WA", "winner-michaels.jpg"),
    ("Anne O", "Canada", "winner-anne.jpg"),
    ("Jim F", "CA", "winner-forsythe.jpg"),
    ("Leon J", "NJ", "winner-leon.jpg"),
    ("Anthony M", "NJ", "winner-malone.jpg"),
    ("Andy J", "MA", "winner-jenkins.jpg"),
    ("Harlin B", "SD", "winner-bachmann.jpg"),
    ("Don H", "TN", "winner-harting.jpg"),
    ("Geri C", "WV", "winner-ginger.jpg"),
    ("Emily B", "NY", "winner-berger.jpg"),
    ("Michael F", "TN", "winner-fleming.jpg"),
    ("Gerald P", "WI", "winner-gerald.jpg"),
    ("Tom O", "CO", "winner-tolson.jpg"),
    ("Tim S", "AR", "winner-stanley.jpg"),
]

# "COVID-19 & Your Pets" from the live homepage. (question, answer)
COVID_QA = [
    ("Should I test my pet for COVID-19?",
     "None of the national veterinarian groups recommend companion animals be routinely tested for COVID-19."),
    ("Can pets transmit COVID-19 to people?",
     "Currently, there is no evidence that animals can transmit this virus to people. Animal-to-human transmission events are believed to be rare."),
    ("If my pet is sick and I think it is COVID-19, what should I do?",
     "If your pet gets sick after contact with a person with COVID-19, do not take it to your veterinarian; call your vet to determine what the next steps should be for your pet's treatment and care."),
]

# ---------------------------------------------------------------------------
# Donations
# ---------------------------------------------------------------------------
# The same for monthly and one-time gifts (CJ, 2026-11-01; one-time topped out
# at $250 on the current site).
DONATE_AMOUNTS = [10, 25, 50, 100, 500]

# Logos shown on /donations-helping-animals ("recently given money to").
PARTNER_LOGOS = [
    ("partner-jhs.png", "Jacksonville Humane Society"),
    ("partner-nmar.jpeg", "North Mississippi Animal Rescue"),
    ("partner-hssm.webp", "Humane Society of South Mississippi"),
    ("partner-rescueme.gif", "Rescue Me"),
]

# (title, image or None, signature, paragraphs) from /donations-helping-animals.
# Extra photos and a website for a story, keyed by its title. The photos are
# the six that sat between the S.C.A.R.S. story and Hank's on the current
# page; the story's own photo stays first.
STORY_EXTRAS = {
    "Second Chance Animal Refuge Society": {
        "photos": ["story-scars-1.jpg", "story-scars-2.jpg", "story-scars-3.jpg",
                   "story-scars-4.jpg", "story-scars-5.jpg", "story-scars-6.jpg"],
        "website": ("https://www.scarsusa.com/", "Visit S.C.A.R.S."),
    },
}

STORIES = [
    ("Haven", "story-haven.png", "Eryn", [
        "Haven had a rough start to life but it immediately improved when A Dozen Roses Animal Rescue pulled her from a bad situation. I work at a busy veterinary clinic and remember the day they walked through the door with this sad looking 7 week old puppy. It was clear from looking at her that she was going to lose her eye. It’s unclear how it happened but she sustained trauma or severe infection to the point that her eye had ruptured and it couldn’t be saved. Surgery was a success and although her eye was gone, she would be a lot less painful.",
        "Unfortunately, it was also discovered that Haven had a severe heart murmur. A murmur that is almost as bad as it gets. She was given a very short life expectancy. Days, weeks, maybe a few months if she was lucky. She wasn’t adoptable and she was going to break someone’s heart in a short amount of time and I decided it may as well be mine. Haven joined my family that day and she has made it to 7 months old. She has defied all odds so far.",
        "She recently had a cardiac work up done, which involved an ultrasound to see exactly where the problem with her heart lies. Haven has something called severe Pulmonic Stenosis. Pulmonic Stenosis is a congenital heart defect of the semilunar valve that is between the right ventricle of the heart and the pulmonary artery (the vessel that takes blood to the lungs). The leaflets of this valve are thickened and/or partially fused together and restricting blood flow. Because of this, Haven shows signs of exercise intolerance and will occasionally faint when she exerts herself.",
        "As bad as this all sounds, I was over the moon to find out that there is hope for Haven. PS is operable and her quality and quantity of life can be greatly improved with a procedure called a Balloon Valvuloplasty. This procedure would need to be done at The Atlantic Veterinary College in Prince Edward Island, Canada and it would be a 3 day long event from start to finish. This life saving surgery is going to cost roughly $7,000-$10,000.",
        "A Dozen Roses Animal Rescue and I are asking for your help to get Haven this life saving surgery. We can’t do this alone. Asking for help is usually out of the question for me but this is beyond my capabilities. Please help me save Haven. She is so strong and so smart. Anyone who meets her instantly loves her. Haven has made my life better for being in it and I would give anything to see her live the long and healthy life she deserves. Haven is the dog I never knew I truly needed until she was here and I can’t imagine a life without her.",
        "Thank you from the bottom of my heart for reading.",
    ]),
    ("Cupcake", None, "Carla, May and Family", [
        "To whom it may concern, I am asking for financial assistance for a hardship that my family and I have endured. We had a family member pass away in June. Due to this there was no one to care and love Cupcake. My sister drove to go pickup Cupcake and bring her home to me. We knew that Cupcake had previously been diagnosed and had been treated for kidney stones. We had a special brand of food to continue to treat her for the kidney stones. At this time, we did not realize that there was a possibility for her to have kidney stones.",
        "On November 11, Cupcake did not seem herself, I contacted Eudora Animal hospital here in the town that I live in to see how much it would cost. They recommended that I sign up for care credit and they would see her. So I took her to the vet, to have her checked out. They ran x-rays and took blood and per the x-rays it indicated that she had a kidney stone blockage which was preventing her from urinating. The doctor indicated that she had four other stones as well and said that she would probably not survive a surgery and that the surgery could run up to $8000 which at this time I did not have. He also indicated with her age that she might not survive the surgery as well, since there were kidney damage due to the kidney stones.",
        "I brought her home, so that my family could say goodbye and we took her to Mission veterinary emergency in Mission Kansas to put her down. I have included with this email a picture of Cupcake's bill. I am asking you for financial assistance with this bill to help pay for Cupcake's doctor appointments and putting her down. Any assistance that you can offer is much appreciated by me and my family.",
        "Thank you for your time and consideration.",
    ]),
    ("Second Chance Animal Refuge Society", "story-scars.jpg",
     "Maureen Cummins · Second Chance Animal Refuge Society (S.C.A.R.S.)", [
        "We are a licensed no kill shelter in rural Kansas, (S.C.A.R.S.) and can never thank the National Humane Society enough for their continued generosity. Over the years, their financial support has allowed us to literally save hundreds of dogs who were abandoned, abused or severely starved.",
        "Last month we rescued five dogs who were living under the Sardou Bridge in Topeka, Ks. It is a rough area of town, and dogs roam the banks in search of food. We were able to catch five and they have been here for a month. Two are larger brown pit bull mixes and have gained 20 lbs each. Two are smaller and have gained 10 lbs each. The last was a 3 month of fawn brindle female pittie who was riddled with a variety of worms. It took several weeks of parasite treatment from our vet to bring these under control but Baby is gaining weight and now happy and healthy.",
        "These are a small sampling of the dogs who will receive full medical care due to the support by the National Humane Society....our heroes.",
    ]),
    # The current site gives no author for Hank's story (CJ, 2026-10-21)
    ("Hank", "story-hank.jpg", "Anonymous", [
        "Saturday morn rolled around, we were all busy as bees, when the car pulled up the driveway and the couple got out, holding a stuffed bag full of towels to donate. I immediately recognized them as people who had volunteered a few years back.",
        "They came through the gate and we began chatting as the husband reached down petting every dog. He happened to glance up and I noticed something held his attention and I looked over to where he was staring. \"Is that a Great Dane\" he asked me looking at Hank who was in the big kennel having his breakfast.",
        "My mind went back to the day two years ago when my phone rang. \"There is a purebred Great Dane being starved and beaten and owner is willing to surrender if I can find a place for a giant breed.\" How could I say no? I told her to bring him over and I would figure it out.",
        "That was the beginning of months of pure hard labor on my part, and he hung in there with me. His skeletal body broke my heart and his backbone stuck out and every rib was visible. This was not going to be an overnight fix.",
        "And so I began fixing what had been broken. Each day I fed him several times, made him stay quiet for an hour and then let him exercise in varying amounts. And each day he became stronger. His ribs disappeared, his face was no longer skeletal, and he made more and more laps around the pond every day.",
        "Slowly I began to see the dog he was meant to be. He was a light champagne faun color with black around his face. His legs were incredibly long and people commented on how regal he was.",
        "I loved him. He followed me everywhere and so we went to the pond every day and he frolicked in the pasture. Could I ever part with this wonderful dog?",
        "I answered Tim. Actually he is a purebred Dane and only a year and a half old. He is just so very tall!",
        "Tim and his wife spent time with Hank in between putting up a new flag, washing out the kennels and doing so many jobs demanding attention.",
        "And then the question I had dreaded...is he up for adoption. Was he? Could I let him go since he sleeps next to our bed and we had traveled a long road together. But then I knew he needed his very own home where he could live out his years. Hank would have a Great Dane sister and children to love him..his dream come true.",
        "I put a collar on him, got his records, helped load him up and kissed his face. He was leaving me which I never thought I would do. But Terry is gone and I am flying solo. I simply cannot keep them all and this is such a young dog, he deserves his own place.",
        "And once again, I watched as the car turned in our driveway, Hank looked at me confused, and I bravely waved at him and blew a kiss. \"I love you\" I called out. Let me know if you are not happy and I will there in a heartbeat.",
        "And so once again, the car drove away holding a beloved friend of mine. So that was it. I loved him. It snuck up on me as the months flew by and meanwhile the universe was making plans of its own.",
        "So, I let him go. He was headed out to meet his new family and thus begin a new chapter of his life.",
        "Oh Hank...may your days be filled with love and joy. May you never know hunger, or the feel of an angry hand, again. May you smell the flowers in the pasture in the spring, and sniff the new fallen snow in winter. And run with the wind now that you are strong.",
        "The world is yours......",
    ]),
]

# ---------------------------------------------------------------------------
# Pet Tips (/animal-info, "Pet Tips" tab) — the full article from the current
# site (2026-10-21). Wording is the current site's, with obvious spacing and
# split-word typos fixed ("in corporation", "as mall", "bottle necked",
# missing spaces after commas, "pick update" -> "pickup date"), and "ten
# high-impact ways" -> "six" to match the list (CJ, 2026-10-21). The six links
# to outside sites are kept as references (PET_TIPS_SOURCES, CJ 2026-10-21).
# ---------------------------------------------------------------------------
PET_TIPS_INTRO_TITLE = "How to Support Shelter Pets with Time, Space, and Money"
PET_TIPS_INTRO = (
    "Busy parents juggling work and family, apartment renters with pet limits, and animal lovers on tight "
    "budgets often carry the same quiet worry: caring about shelter and rescue pets feels meaningful, but the "
    "“right” way to help can feel out of reach. That tension is real, community support for animals is built "
    "by many people doing what they can, not a few people doing everything. Volunteering for animal shelters, "
    "pet fostering programs, and animal welfare advocacy aren’t reserved for experts or people with perfect "
    "circumstances. With a clear sense of what fits a real life, small commitments can ripple into lifesaving impact."
)
PET_TIPS_THREE_WAYS_TITLE = "Understanding the Three Ways to Help Shelter Pets"
# (way, the article's own sentence for it)
PET_TIPS_THREE_WAYS = [
    ("Time", "Hands-on volunteering roles that keep daily care running."),
    ("Space", "Fostering, even short term, so an animal can rest outside the kennel."),
    ("Money", "Donations, supplies, or sponsor style gifts that fill the gaps."),
]
PET_TIPS_THREE_WAYS_TEXT = [
    "Helping shelter and rescue pets usually falls into three lanes: giving time, giving space, or giving money. "
    "Time means hands-on volunteering roles that keep daily care running; engaging with local communities captures "
    "the spirit of showing up where help is needed. Space means fostering, even short term, so an animal can rest "
    "outside the kennel. Money means donations, supplies, or sponsor style gifts that fill the gaps.",
    "This matters because shelters need a mix of support to stay steady when life gets expensive. When pet products "
    "increased, even small donations can stretch further than you think. Choosing one lane keeps you consistent "
    "instead of burnt out.",
    "Picture a week where your schedule is packed and your lease is strict. You might donate a bag of food or cover "
    "one vaccination instead of fostering. A friend with more flexibility might walk dogs on Saturdays, while someone "
    "else fosters a shy cat for two weeks. When support gets organized, nonprofit structure can protect the work and "
    "unlock bigger funding.",
]
PET_TIPS_NONPROFIT_TITLE = "Build a Bigger Rescue Mission with Nonprofit Basics"
PET_TIPS_NONPROFIT = [
    "Once you know whether your best “give” is time, space, or money, you may realize you want to pull those pieces "
    "together into something more sustained. Some people take that next step by starting a grassroots rescue "
    "initiative or a small foster network, coordinating a few homes, sharing transport runs, and helping pets move "
    "out of the shelter and into stability. When those efforts begin to grow, founders sometimes choose to "
    "incorporate as a nonprofit organization so they can raise funds more reliably, accept donations, and expand "
    "what they’re able to offer. Because incorporation comes with real paperwork and requirements, it can help to "
    "lean on nonprofit formation support to navigate the process without losing momentum on the work that matters "
    "most: helping animals.",
    "If a full nonprofit isn’t your path (yet), the next section offers six high-impact ways to make a difference "
    "this month, starting right where you are.",
]
PET_TIPS_ACTIONS_TITLE = "High-Impact Ways to Help This Month"
PET_TIPS_ACTIONS_INTRO = (
    "If you’ve ever wished you could do <em>something</em> for shelter pets but didn’t know what would matter most, "
    "this is your menu. Pick one or two actions for this month, then build a rhythm you can actually sustain."
)
PET_TIPS_ACTIONS = [
    ("Try fostering with a clear, short plan",
     "Ask a rescue for a “two-week decompression” or “weekend break” foster, short stays still create real animal "
     "fostering benefits by freeing kennel space and giving pets a calmer environment to show their true personality. "
     "Get specifics up front: who covers vet care, what food is provided, and what happens if the match isn’t right. "
     "If you bring a dog home, set them up for success with gradual introductions so the transition doesn’t "
     "overwhelm them, or you."),
    ("Volunteer where the shelter is actually bottlenecked",
     "Don’t just ask “Do you need help?” Ask, “What task would reduce staff load the most this week?” Many shelters "
     "need dog walkers who can follow handling notes, cat enrichment teams, laundry and dish crews, adoption-day "
     "greeters, and photo/video helpers. Commit to a realistic schedule like one 2-hour shift weekly for a month so "
     "staff can plan around you."),
    ("Make one strategic, boring donation that keeps doors open",
     "Flashy items are fun, but predictable operating support is often what stabilizes care. Because nearly 80% of "
     "shelters report that they are underfunded, consider setting up a modest recurring gift and earmarking it for "
     "medical funds, spay/neuter, behavior support, or transport. If you’re plugged into a small community rescue "
     "working toward nonprofit status, this is also where good bookkeeping and restricted funds can protect trust."),
    ("Run a “wish-list only” pet supply drive in a tight time box",
     "Choose one location (workplace, gym, school pickup line) and one week. Ask the shelter for its current top 5 "
     "items and post them clearly, then add a drop-off bin and a pickup date so it doesn’t drag on. Offer to sort and "
     "label donations by category (food, cleaning, enrichment) so staff can use them immediately."),
    ("Be the admin support rescues rarely have",
     "A few hours of behind-the-scenes help can unlock adoptions and donations. Offer to write two pet bios, respond "
     "to messages for a set time window, update a spreadsheet of supplies, or organize foster paperwork. If a rescue "
     "is formalizing into a nonprofit, your consistency here, clean records, receipts, simple budgets, directly "
     "supports long-term legitimacy."),
    ("Show up for one rescue event and bring a plan, not just enthusiasm",
     "Pick a single adoption event or fundraiser and ask what would increase conversions: setting up crates, managing "
     "a meet-and-greet flow, taking quick photos, or collecting adoption applications. Bring simple supplies like "
     "clipboards, pens, and water bowls, and volunteer to do a 30-minute “closing shift” so staff isn’t packing alone. "
     "One well-run event can mean multiple animals placed, and fewer returns."),
]
PET_TIPS_FAQ_TITLE = "Shelter Pet Support: Common Questions Answered"
PET_TIPS_FAQ = [
    ("What if I foster and the pet doesn’t fit my home or schedule?",
     "That happens, and a good rescue expects it. Ask about a trial period, backup fosters, and what “returning” "
     "looks like before you say yes. Set a simple reset plan for yourself too: quiet space, predictable routine, and "
     "one point of contact for questions."),
    ("How much time do I need to volunteer without burning out?",
     "Consistency matters more than big hours. Offer one shift you can repeat for 3 to 4 weeks and pick a task with "
     "clear start and stop times, like laundry, kennel prep, or adoption event check-in. If your life gets hectic, "
     "give early notice so staff can adjust."),
    ("Can I help if I can’t handle big dogs or I have mobility limits?",
     "Yes. Many shelters need photo sorting, bio writing, supply inventory, transport coordination, and front-desk "
     "support. Tell them what you can do safely and ask for the most urgent behind-the-scenes job."),
    ("Why do small monthly donations matter more than one big drop-off?",
     "Predictable gifts help shelters plan meds, food orders, and staffing. Since 3% of all donations go to animal "
     "and environment causes, even a modest recurring amount can fill a real gap."),
    ("What should I know about shelter policies before I foster or volunteer?",
     "Expect rules about ID, age limits, closed-toe shoes, and training for handling or bite-risk notes. Ask what "
     "expenses are covered, when you should call for medical concerns, and what steps are required for "
     "meet-and-greets."),
]
# The article's links to outside sites, in the order they appear. Each link
# text appears once in the copy above; build.py turns it into a reference.
# (link text as in the article, url)
PET_TIPS_SOURCES = [
    ("engaging with local communities",
     "https://www.edpropt.org/post/community-engagement-volunteering-ways-to-connect-with-locals-in-portugal"),
    ("pet products increased",
     "https://www.post-gazette.com/news/state/2022/08/14/pittsburgh-area-pet-shelters-struggling-with-higher-admissions-fewer-adoptions/stories/202208110013"),
    ("nonprofit formation support", "https://www.zenbusiness.com/nonprofit-corp/"),
    ("gradual introductions", "https://petfolk.com/petfolklore/bringing-shelter-dogs-home"),
    ("nearly 80% of shelters report that they are underfunded",
     "https://www.twitchycoffeeco.com/post/support-animal-shelters-start-making-a-positive-impact"),
    ("3% of all donations", "https://faunalytics.org/giving-to-animals-new-data-who-how/"),
]
PET_TIPS_CLOSING_TITLE = "Build Lasting Support Habits That Strengthen Shelter Pet Outcomes"
PET_TIPS_CLOSING = (
    "Caring about shelter pets is easy; sustaining help through busy weeks, limited space, and tight budgets is the "
    "hard part. The steadier path is the mindset this guide has emphasized: choose realistic, repeatable support that "
    "fits life, and let that consistency become ongoing animal advocacy through simple community engagement for pets. "
    "Over time, those long-term support strategies ease pressure on shelters, reduce burnout, and create more stable "
    "placements, real, sustained rescue impact. Consistency, not perfection, is what keeps shelter pets supported."
)

# ---------------------------------------------------------------------------
# Animal programs — veterinary care assistance directory (/animal-programs)
# ---------------------------------------------------------------------------
VET_GENERAL = [
    ("The Pet Fund", "https://www.thepetfund.com/"),
    ("Brown Dog Foundation", "https://www.browndogfoundation.org/home"),
    ("National Canine Cancer Foundation", "https://wearethecure.org/"),
]
VET_BREED = [
    ("CorgiAid", "http://www.corgiaid.org/"),
    ("Labrador Lifeline", "http://www.labradorlifeline.org/"),
    ("Westimed (West Highland White Terriers)", "http://www.westiemed.org/"),
]
VET_WORKING_DOG = [
    ("Helping Harley Cancer Treatment Grant", "http://grants.landofpuregold.com/"),
]
# state -> [(name, url, note html)]
VET_STATES = [
    ("California", [
        ("Voice for the Animals Foundation, Helping Friends Program", "https://www.vftafoundation.org/", ""),
        ("SHARE Marin Humane Society", "https://www.marinhumane.org/", ""),
        ("PAWS Los Angeles", "http://www.pawsla.org/", ""),
        ("PAWS (Pets Are Wonderful Support), Shanti Project", "https://www.shanti.org/programs-services/pets-are-wonderful-support/", ""),
    ]),
    ("Colorado", [("True Companions", "https://truecompanions.org/", "")]),
    ("District of Columbia", [("PETS-DC", "http://www.petsdc.org/", "")]),
    ("Georgia", [("PALS - Pets Are Loving Support", "http://www.palsatlanta.org/", "")]),
    ("Massachusetts", [
        ("Massachusetts SPCA", "https://www.mspca.org/",
         "Provides financial assistance for pet owners receiving services at one of its three medical centers:"),
        ("The Sampson Fund", "https://www.sampsonfund.org",
         "The fund is to benefit companion animals of Cape Cod and the adjacent islands of Nantucket and Martha's Vineyard."),
    ]),
    ("Michigan", [
        ("Michigan Humane Society", "http://www.michiganhumane.org/",
         "Michigan Humane Society maintains three veterinary clinics:"),
    ]),
    ("Nevada", [("Shakespeare Animal", "http://www.shakespeareanimalfund.org/", "")]),
    ("New York", [
        ("NY S.A.V.E Inc.", "https://www.nysave.org/", ""),
        ("Humane Society of Lollypop Farm", "https://www.lollypop.org/", ""),
    ]),
    ("Rhode Island", [("RIVMA Companion Animal Foundation", "https://ripets.org/", "")]),
    ("Texas", [("SPCA of Texas", "https://spca.org/", "")]),
    ("Washington", [("Pet Project: Seattle-King County Humane Society", "https://www.seattlehumane.org/", "")]),
]

# Clinic addresses listed under an organization on the current page.
# organization name -> [(clinic, street, city/state/zip, phone)]
VET_CLINICS = {
    "Massachusetts SPCA": [
        ("Angell Memorial Animal Hospital-Boston", "350 South Huntington Ave.", "Boston, MA 02130", "617-522-7282"),
        ("Angell Animal Medical Center-Nantucket", "21 Crooked Lane", "Nantucket, MA 02554", "508-228-1491"),
        ("Angell Animal Medical Center-Western New England", "171 Union St.", "Springfield, MA 01105", "413-785-1221"),
    ],
    "Michigan Humane Society": [
        ("MHS Detroit Center for Animal Care", "7401 Chrysler Drive", "Detroit, MI 48211", "313-872-0004"),
        ("MHS Rochester Hills Center for Animal Care", "3600 W. Auburn Road", "Rochester Hills, MI 48309", "248-852-7424"),
        ("MHS Berman Center for Animal Care", "900 N. Newburgh Road", "Westland, MI 48185", "734-721-4195"),
    ],
}
STATE_ABBR = {
    "California": "CA", "Colorado": "CO", "Connecticut": "CT", "District of Columbia": "DC", "Georgia": "GA",
    "Massachusetts": "MA", "Michigan": "MI", "Nevada": "NV", "New York": "NY", "Rhode Island": "RI",
    "Texas": "TX", "Washington": "WA",
}
SPAY_LINK = ("List of animal shelters and rescue organizations by state",
             "https://www.animalleague.org/get-involved/spay-usa/")
CDC_LINK = ("For more information visit the CDC Healthy Pets page", "https://www.cdc.gov/healthypets/")
# "Here is a list" -> "Below is a list" (CJ, 2026-10-26)
VET_HELP_INTRO = ("Below is a list of organizations that provide financial assistance to pet owners who are having "
                  "trouble affording veterinary care. Keep in mind that each organization is independent, and "
                  "therefore, have their own set of rules and guidelines as to how they distribute assistance. This "
                  "means you will have to look into each one individually to determine if you qualify for assistance.")

# ---------------------------------------------------------------------------
# Animal info (/animal-info and /foods-to-avoid)
# ---------------------------------------------------------------------------
# Titles listed under "Information on Dogs & Cats". Only the last one links
# anywhere on the live site.
# The five articles on the current "Cats & Dogs" tab. The first four open, on
# the current site, as pop-ups of scanned article pages (found 2026-10-21; the
# scans credit their source sites, e.g. vetdepot.com). The fifth is a page.
# (title, topic label, cover colour, scanned pages or None, page link or None)
CATS_DOGS_ARTICLES = [
    ("Annual Veterinary Exams and Preventive Care", "Vet care", "teal",
     ["article-vet-1.jpg", "article-vet-2.jpg"], None),
    ("Basic Emergency First Aid for Pets", "First aid", "coral",
     ["article-firstaid-1.jpg", "article-firstaid-2.jpg", "article-firstaid-3.jpg", "article-firstaid-4.jpg"], None),
    ("Heartworm: The Quiet Killer", "Health", "orange", ["article-heartworm-1.jpg"], None),
    ("What To Do If Your Dog Is Lost", "Lost pets", "blue", ["article-lostdog-1.jpg"], None),
    ("\"People Foods\" to Avoid Feeding Your Pets", "Nutrition", "navy", None, "foods-to-avoid.html"),
]
# "dogs and cats" -> "cats and dogs" to match the page title (CJ, 2026-10-22)
CATS_DOGS_INTRO = ("Please read these very informative articles on topics ranging from the problems with the "
                   "overpopulation of cats and dogs to useful techniques for caring for your cats and dogs.")

# Foods to Avoid: wording as on the current page, with the poison line's
# number written with dashes and "recumbancy" -> "recumbency" (2026-10-21).
FOODS_INTRO = ("If you suspect your pet has eaten any of the following foods, please note the amount "
               "ingested and contact your veterinarian or the ASPCA Animal Poison Control Center at "
               "888-426-4435.")
FOODS_POISON_PHONE = "888-426-4435"
FOODS_SOURCE = ("People Foods to Avoid Feeding Your Pets",
                "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets")
FOODS_TO_AVOID = [
    ("Chocolate, Coffee, Caffeine", "These products all contain substances called methylxanthines, which can cause vomiting and diarrhea, panting, excessive thirst and urination, hyperactivity, abnormal heart rhythm, tremors, seizures and even death. The darker the chocolate, the more dangerous it is to your pet."),
    ("Alcohol", "Alcoholic beverages and food products containing alcohol can cause vomiting, diarrhea, decreased coordination, central nervous system depression, difficulty breathing, tremors, abnormal blood acidity, coma and death."),
    ("Avocado", "The leaves, fruit, seeds and bark of avocados can cause vomiting and diarrhea in dogs. Birds and rodents are especially sensitive to avocado poisoning, and can develop congestion, difficulty breathing and fluid accumulation around the heart. Some ingestions may even be fatal."),
    ("Grapes &amp; Raisins", "Although the toxic substance within grapes and raisins is unknown, these fruits can cause kidney failure. In pets who already have certain health problems, signs may be more dramatic."),
    ("Macadamia Nuts", "Macadamia nuts have caused weakness, depression, vomiting, tremors and hyperthermia in dogs. Signs usually appear within 12 hours of ingestion and last approximately 12 to 48 hours."),
    ("Milk", "Because pets do not possess significant amounts of lactase (the enzyme that breaks down lactose in milk), milk and other milk-based products cause them diarrhea or other digestive upset."),
    ("Onions, Garlic, Chives", "These vegetables and herbs can cause gastrointestinal irritation and could lead to red blood cell damage. Although cats are more susceptible, dogs are also at risk if a large enough amount is consumed. Toxicity is normally diagnosed through history, clinical signs and microscopic confirmation of Heinz bodies. An occasional low dose, such as what might be found in pet foods or treats, likely will not cause a problem, but we recommend that you do NOT give your pets large quantities of these foods."),
    ("Raw/Undercooked Meat, Eggs and Bones", "Raw meat and raw eggs can contain bacteria such as Salmonella and E. coli that can be harmful to pets. In addition, raw eggs contain an enzyme called avidin that decreases the absorption of biotin (a B vitamin), which can lead to skin and coat problems. Feeding your pet raw bones may seem like a natural and healthy option that might occur if your pet lived in the wild. However, this can be very dangerous for a domestic pet, who might choke on bones, or sustain a grave injury should the bone splinter and become lodged in or puncture your pet’s digestive tract."),
    ("Salt", "Large amounts of salt can produce excessive thirst and urination, or even sodium ion poisoning in pets. Signs that your pet may have eaten too many salty foods include vomiting, diarrhea, depression, tremors, elevated body temperature, seizures and even death. In other words, keep those salty chips to yourself!"),
    ("Xylitol", "Xylitol is used as a sweetener in many products, including gum, candy, baked goods and toothpaste. It can cause insulin release in most species, which can lead to liver failure. The increase in insulin leads to hypoglycemia (lowered sugar levels). Initial signs of toxicosis include vomiting, lethargy and loss of coordination. Signs can progress to recumbency and seizures. Elevated liver enzymes and liver failure can be seen within a few days."),
    ("Yeast Dough", "Yeast dough can rise and cause gas to accumulate in your pet’s digestive system. This can be painful and can cause the stomach or intestines to rupture. Because the risk diminishes after the dough is cooked and the yeast has fully risen, pets can have small bits of bread as treats. However, these treats should not constitute more than 5 percent to 10 percent of your pet’s daily caloric intake."),
]

# Hurricanes & Your Pets: wording as on the current site. "Dogs and Cats" is
# written "Cats and Dogs" to match the rest of the site (CJ, 2026-10-22).
HURRICANE_INTRO = ("Stock up on nonperishables well ahead of time, add perishable items at the last minute, "
                   "and have everything ready to go at a moment's notice. Keep everything accessible, stored "
                   "in sturdy containers (duffel bags, covered trash containers, etc.) that can be carried easily.")
# The two websites named in the first "Major Dos" item, shown as references.
# Written without "www." so the long name doesn't leave a gap when it wraps.
# petsallowed-hotels.com no longer exists; BringFido replaces it (client,
# call with CJ, 2026-11-24).
HURRICANE_SOURCES = [
    ("petswelcome.com", "https://www.petswelcome.com/"),
    ("bringfido.com", "https://www.bringfido.com/lodging/"),
]
HURRICANE_KIT_INTRO = "Place the following items in a waterproof container so you're ready to go if you need to evacuate."
HURRICANE_AFTER = ("Planning and preparation will help you weather the disaster, but your home may be a very "
                   "different place afterward, whether you have taken shelter at home or elsewhere, be patient "
                   "with your pets after a disaster. Try to get them back into their normal routines as soon as "
                   "possible, and be ready for behavioral problems that may result from the stress of the "
                   "situation. If behavioral problems persist, or if your pet seems to be having any health "
                   "problems, talk to your veterinarian.")
HURRICANE_KIT = [
    ("Cats and Dogs", [
        "Your veterinarian's contact name and phone number", "Copies of pet vaccination records",
        "Medications", "Extra collar", "Food and water bowls", "Bottled water", "Toys", "Treats",
        "Paper towels", "Plastic baggies for picking up pet waste", "Muzzle, if necessary",
        "First aid kit", "Current photo of your pet",
        "5-day supply of pet food and can opener if you need one", "Kitty litter",
        "Small travel kitty litter box",
    ]),
    ("Snake", ["Several pillowcases for transporting", "Heating pad", "Water bowl"]),
    ("Small mammals (in small carriers)", ["Bedding material", "Food", "Food bowl and water bottle"]),
    ("Birds (in carrier with perch inside)", ["Food", "Water mister"]),
]
HURRICANE_DONTS = [
    "Don't leave your pet behind.",
    "Don't rely on the city to evacuate or care for your pet.",
    "Don't leave your pet tied up outside to a tree or a fence. They can't escape water, wind, or falling items or they'll die trying to escape.",
    "Don't leave your pet indoors; floods from tidal surges can trap your animal in a house.",
    "Don't plan to leave your pet anywhere within the hurricane strike zone.",
    "Don't leave your pet at a boarding facility in the strike zone. There's no guarantee they have an evacuation plan.",
]
HURRICANE_DOS = [
    "Choose an evacuation destination in advance of an evacuation order. Consider pet-friendly hotels, family, friends, and boarding facilities outside of the danger area. Pet friendly hotels can be found by visiting two websites petswelcome.com or bringfido.com. If you don't have a computer, you can also visit a local library or the LA/SPCA.",
    "Call or check the website of the Louisiana Department of Agriculture &amp; Forestry or the LA/SPCA to find out where pet-friendly shelters may be located. These should be used as a last resort; they fill quickly on a first-come, first-served basis. You will be required to care for your pet so staying close-by the pet-friendly shelter is required.",
    "Check your pet's boarding facility's evacuation plans before going on vacation. Many veterinarians were forced to leave their clients' pets behind when Hurricane Katrina threatened New Orleans. Some people who boarded their pets while on vacation were unable to get back and their pets died. Make sure your boarding facility has a plan in advance in case you are unable to come home to retrieve your pet.",
    "Keep a hurricane-ready pack for your pet so you can pick up and go without forgetting important items.",
]
HURRICANE_MUST_HAVES = [
    ("Pet Travel Carrier", [
        "Get a portable secure and covered pet carrier in advance (carriers immediately sell out when evacuation orders are called). The carrier should be large enough so that your pet can completely turn around.",
        "Mark your name, address, and phone number on the carrier and that of an alternate contact outside the strike zone.",
    ]),
    ("Proper Identification", [
        "Get a properly fitted collar with up-to-date rabies and identification tags. Add a phone number that will allow you to be reached outside the disaster zone.",
        "Microchip your pet. A microchip ensures that your pet is identified in case his/her collar/tag is lost. Make sure your address is up-to-date with the microchipping company.",
    ]),
    ("Health Records &amp; Medication", [
        "All boarding facilities and veterinarian offices require proof of immunization before accepting animals. They will not risk the health and safety of the animals on-site regardless of how much pleading you do.",
    ]),
]

# Delaware Residents: the current page's two paragraphs, split into three
# cards and a partners line. Wording unchanged.
# (card title, icon key, text)
DELAWARE_FACTS = [
    ("Based in Delaware", "pin",
     "NHS is a nonprofit organization incorporated in Delaware that provides funding to animal shelters "
     "nationally, not just in Delaware."),
    ("Helping in all 50 states", "globe",
     "NHS solicits and sells raffles to a national market and provides funding to local non-profits to help "
     "animal over population in any of the 50 states."),
    ("Delaware support stays local", "heart",
     "Delaware supporters will be used for the benefit of Delaware non profits whose mission is related to "
     "animal care, shelters or programs to fight animal over population."),
]
# Was "In the past NHS has given to Delaware Humane Society and Faithful
# Friends."; reworded (CJ, 2026-10-22) since the cards below name them.
DELAWARE_PARTNERS_LINE = "Over the years, NHS has proudly given to these Delaware animal shelters."
# (name, cover colour, website or None, phone or None, note or None).
# Client (call with CJ, 2026-12-01): "Delaware Humane Association", linked to
# Humane Animal Partners, which it merged into in 2022, with their phone.
DELAWARE_PARTNERS = [
    ("Delaware Humane Association", "teal",
     ("https://humaneanimalpartners.org/", "Visit Humane Animal Partners"), "302-571-0111",
     "Now part of Humane Animal Partners"),
    ("Faithful Friends", "orange", ("https://faithfulfriends.us/", "Visit Faithful Friends"), None, None),
]

# Wills & Estates: wording as on the current page (with the clean-ups noted
# in the page's client note). The short card titles are new labels.
WILLS_CHARITY = "We are a 501(c)(3) tax-exempt charity."
# Shown on this page only (CJ, 2026-10-26); the current page writes it "58 -2399783".
WILLS_TAX_ID = "58-2399783"
WILLS_INTRO = ("Assigning the National Humane Society in your will or trust is a helpful way for our organization "
               "to continue serving animals in need. Several programs and services we offer and sponsor have been "
               "supported by individuals including the National Humane Society in their wills.")
# (card title, icon key, text)
WILLS_WAYS = [
    ("A specific amount", "dollar",
     "By setting a specific dollar amount or asset in your will to the National Humane Society"),
    ("A percentage", "percent", "Set a percentage of your estate assigned to the National Humane Society"),
    ("What remains", "layers",
     "Designate the remaining of your estate that remains after all bequests to family and/or loved ones"),
]
# The sample bequest; each None is a blank, labelled below.
WILLS_BEQUEST = ["I give and bequeath to The National Humane Society, a non-profit organization, addressed "
                 "presently located at ", "address", ", in the sum of ", "amount", ", or ", "percentage",
                 " of my estate, which will be used for the accomplishment of its general purposes."]
WILLS_TRUST_ITEMS = [("Cash gifts", "cash"), ("Personal property", "gift"), ("Real Estate", "home"),
                     ("Securities", "chart")]
WILLS_FORMS = [
    ("Unrestricted", "heart",
     "For unrestricted general purposes. The National Humane Society will use these resources without specific direction."),
    ("A specific request", "target", "A specific request (the gift is used to sponsor a specific program)"),
]
WILLS_RETIREMENT = [
    ("Charitable gifts by assigning a beneficiary",
     "The National Humane Society can be named as a beneficiary or contingent beneficiary from your retirement "
     "account. If the account is left to a charity, there are no income taxes subject to the organization. For "
     "questions and assistance, contact your retirement plan\u2019s administrator."),
    ("Charitable gifts through a trust",
     "A trust can be named for your retirement plan during the event of excess or unused assets. Further, the "
     "trust can issue income to other beneficiaries or heirs for a period of time. After the time has passed, the "
     "trust\u2019s assets will fund the assigned charity."),
]
WILLS_LIFE_INTRO = ("A life insurance policy is often forgotten as a way to give back to charity like the National "
                    "Humane Society. As this policy is similar to beneficiaries in a will, there are many ways to "
                    "issue a charitable gift.")
# (short title, text)
WILLS_LIFE_OPTIONS = [
    ("Add a beneficiary",
     "Adding a beneficiary or beneficiaries is quite simple. Contact your life insurance provider so they can help "
     "add in the charity, such as the National Humane Society, to the policy."),
    ("Create a new policy",
     "Create a new policy with the National Humane Society named as the primary beneficiary. Here, you will make "
     "premium payments to your insurance company or pay on behalf of the National Humane Society. This type of gift "
     "does qualify as an income tax deduction."),
    ("Give a paid-up policy",
     "Give your paid-up policy and assign the National Humane Society as the new owner. Once the transfer is "
     "complete, the National Humane Society can receive the full amount immediately or receive the benefit at a "
     "later time. The original policy holder will receive an income tax deduction depending on the value of the "
     "policy."),
]
WILLS_DISCLAIMER = ("The information posted on this page is to provide a general understanding and help guide the "
                    "reader. For serious inquiries, please consult with your attorney, tax advisor, or business "
                    "manager. This information is not to be viewed as financial, legal, tax or advice.")

# ---------------------------------------------------------------------------
# Educational Messages (/blog) — every post on the live site (81 on
# 2026-10-20), newest first, with the live slug and a category. The categories
# were assigned for the prototype from each title (one per post) and drive the
# card headers and the filters; adjust them freely. They become WordPress post
# categories when the posts are migrated.
# Note: the live site has "Meatless Mondays Matter" twice, as two posts.
# ---------------------------------------------------------------------------
# (title, live slug, category)
BLOG_POSTS = [
    ("How to Support Shelter Pets with Time, Space, and Money", "how-to-support-shelter-pets-with-time-space-and-money", "Giving"),
    ("Adopt, Don't Shop: A Heartfelt Plea for the Millions of Homeless Animals", "adopt-dont-shop-a-heartfelt-plea-for-the-millions-of-homeless-animals", "Adoption"),
    ("Senior Shelter Pets Deserve Golden Years Too - Why Adopting an Older Dog or Cat Is Incredibly Rewarding in 2026", "senior-shelter-pets-deserve-golden-years-too---why-adopting-an-older-dog-or-cat-is-incredibly-rewarding-in-2026", "Senior Pets"),
    ("Before & After: Heartwarming Shelter Animal Transformation Stories – Real Rescues That Prove Hope Wins in 2026", "before-after-heartwarming-shelter-animal-transformation-stories---real-rescues-that-prove-hope-wins-in-2026", "Adoption"),
    ("How to Spot Animal Abuse & Report It Safely – A Guide to Protecting Animals Nationwide in 2026", "how-to-spot-animal-abuse-report-it-safely---a-guide-to-protecting-animals-nationwide-in-2026", "Animal Welfare"),
    ("Volunteer Heroes: Real Stories from the Front Lines of National Animal Rescue – Why Your Time Matters in 2026", "volunteer-heroes-real-stories-from-the-front-lines-of-national-animal-rescue---why-your-time-matters-in-2026", "Fostering & Volunteering"),
    ("Spay & Neuter: The Simple Surgery Stopping Shelter Overcrowding Nationwide – Why It Matters in 2026", "spay-neuter-the-simple-surgery-stopping-shelter-overcrowding-nationwide---why-it-matters-in-2026", "Spay & Neuter"),
    ("Fostering 101: How You Can Save a Shelter Animal Without Permanent Adoption - A Complete Guide for 2026", "fostering-101-how-you-can-save-a-shelter-animal-without-permanent-adoption---a-complete-guide-for-2026", "Fostering & Volunteering"),
    ("7 Common Myths About Shelter Animals Debunked - Facts to Help You Adopt Confidently in 2026", "7-common-myths-about-shelter-animals-debunked---facts-to-help-you-adopt-confidently-in-2026", "Adoption"),
    ("How Your $10 Monthly Donation Really Helps Shelter Animals", "how-your-10-monthly-donation-really-helps-shelter-animals", "Giving"),
    ("Why Adopting a Shelter Animal Saves More Lives Than You Think", "why-adopting-a-shelter-animal-saves-more-lives-than-you-think", "Adoption"),
    ("Animal Shelters vs. Rescue Organizations: What’s the Difference?", "animal-shelters-vs-rescue-organizations-whats-the-difference", "Adoption"),
    ("How to Find the Best Animal Shelter Near You", "how-to-find-the-best-animal-shelter-near-you", "Adoption"),
    ("How to Volunteer at a Local Animal Shelter", "how-to-volunteer-at-a-local-animal-shelter", "Fostering & Volunteering"),
    ("Pet Training 101: Essential Tips for a Well-Behaved Companion", "pet-training-101-essential-tips-for-a-well-behaved-companion", "Pet Care"),
    ("Pet Influencers: Animals Who Inspire and Make a Difference", "pet-influencers-animals-who-inspire-and-make-a-difference", "Pet Care"),
    ("Fostering Pets: How You Can Make a Difference", "fostering-pets-how-you-can-make-a-difference", "Fostering & Volunteering"),
    ("The Healing Power of Pets: How Animals Improve Mental Health", "the-healing-power-of-pets-how-animals-improve-mental-health", "Pet Care"),
    ("Matching Pet Names for Pairs: The Perfect Duo Names for Your Furry Friends", "matching-pet-names-for-pairs-the-perfect-duo-names-for-your-furry-friends", "Pet Care"),
    ("Unmasking Pet Myths: Separating Fact from Fiction", "unmasking-pet-myths-separating-fact-from-fiction", "Adoption"),
    ("Celebrity Pets & Their Unique Names: What Your Favorite Stars Call Their Furry Friends", "celebrity-pets-their-unique-names-what-your-favorite-stars-call-their-furry-friends", "Pet Care"),
    ("Understanding Pet Body Language: What Your Pet is Trying to Tell You", "understanding-pet-body-language-what-your-pet-is-trying-to-tell-you", "Pet Care"),
    ("The Coolest Cat Names: 100+ Unique, Classic, and Quirky Ideas", "the-coolest-cat-names-100-unique-classic-and-quirky-ideas", "Pet Care"),
    ("The Truth About Puppy Mills: Why Adoption is Always Better", "the-truth-about-puppy-mills-why-adoption-is-always-better", "Animal Welfare"),
    ("A Win-Win Opportunity: Drive Home a Dream Car While Helping Pets", "a-win-win-opportunity-drive-home-a-dream-car-while-helping-pets", "Giving"),
    ("Top 100 Coolest Dog Names: Unique, Trendy, and Classic Picks", "top-100-coolest-dog-names-unique-trendy-and-classic-picks", "Pet Care"),
    ("Understanding Pet Insurance: Is It Worth It?", "understanding-pet-insurance-is-it-worth-it", "Pet Care"),
    ("Drive Your Dream Car While Helping Animals in Need", "drive-your-dream-car-while-helping-animals-in-need", "Giving"),
    ("Showing Your Pets Some Love This Valentine’s Day", "showing-your-pets-some-love-this-valentines-day", "Pet Care"),
    ("Honoring Peanut: A Squirrel’s Legacy and the Fight for Compassionate Wildlife Care", "honoring-peanut-a-squirrels-legacy-and-the-fight-for-compassionate-wildlife-care", "Animal Welfare"),
    ("Building a Kinder World: How the National Humane Society Protects Animals in Need", "building-a-kinder-world-how-the-national-humane-society-protects-animals-in-need", "Giving"),
    ("New Year’s Resolutions for You and Your Pet", "new-years-resolutions-for-you-and-your-pet", "Pet Care"),
    ("Keeping Your Pets Safe During the Holiday Season", "keeping-your-pets-safe-during-the-holiday-season", "Pet Care"),
    ("The Importance of Spaying and Neutering Your Pets", "the-importance-of-spaying-and-neutering-your-pets", "Spay & Neuter"),
    ("The Benefits of Adopting Senior Pets", "the-benefits-of-adopting-senior-pets", "Senior Pets"),
    ("How to Prepare Your Home for a Rescue Pet", "how-to-prepare-your-home-for-a-rescue-pet", "Adoption"),
    ("Animal Cruelty: The Silent Crisis We Can No Longer Ignore", "animal-cruelty-the-silent-crisis-we-can-no-longer-ignore", "Animal Welfare"),
    ("How To Spot Animal Abuse", "how-to-spot-animal-abuse", "Animal Welfare"),
    ("Take A Stand Against Animal Cruelty", "take-a-stand-against-animal-cruelty", "Animal Welfare"),
    ("Things to Know Before You Start Volunteering With Dogs", "things-to-know-before-you-start-volunteering-with-dogs", "Fostering & Volunteering"),
    ("Pricing Equality: The Case for Ending Upcharges on Vegan Alternatives", "pricing-equality-the-case-for-ending-upcharges-on-vegan-alternatives", "Plant-Based Living"),
    ("How We Transform Lives", "how-we-transform-lives", "Giving"),
    ("Healing Paws: Navigating the Timeline for Adopting a New Pet After Loss", "healing-paws-navigating-the-timeline-for-adopting-a-new-pet-after-loss", "Adoption"),
    ("Adopt, Don't Shop: Choosing Compassion Over Convenience", "adopt-dont-shop-choosing-compassion-over-convenience", "Adoption"),
    ("Freedom Beyond Glass Walls: Why Ocean Animals Should Thrive in the Wild", "freedom-beyond-glass-walls-why-ocean-animals-should-thrive-in-the-wild", "Animal Welfare"),
    ("The Dangers of Exotic Pets: Why It's Best to Leave Them in the Wild", "the-dangers-of-exotic-pets-why-its-best-to-leave-them-in-the-wild", "Animal Welfare"),
    ("Why Horse-Drawn Carriages Belong in the Past", "why-horse-drawn-carriages-belong-in-the-past", "Animal Welfare"),
    ("Behind the Curtain: Examining the Reality of Animals in the Circus", "behind-the-curtain-examining-the-reality-of-animals-in-the-circus", "Animal Welfare"),
    ("Unveiling the Down Feather Industry: Ethical Concerns and Compassionate Alternatives", "unveiling-the-down-feather-industry-ethical-concerns-and-compassionate-alternatives", "Animal Welfare"),
    ("Compassion and Fashion: Why We Shouldn't Use Animals for Clothing", "compassion-and-fashion-why-we-shouldnt-use-animals-for-clothing", "Animal Welfare"),
    ("Making a Difference: How to Help Shelter Pets Find Their Forever Homes", "making-a-difference-how-to-help-shelter-pets-find-their-forever-homes", "Adoption"),
    ("Keeping Your Pets Cool in Summer: Essential Tips for a Happy and Healthy Companion", "keeping-your-pets-cool-in-summer-essential-tips-for-a-happy-and-healthy-companion", "Pet Care"),
    ("May Meatless Mondays Week 5: Create a Routine", "may-meatless-mondays-week-5-create-a-routine", "Plant-Based Living"),
    ("Senior Pet Saturdays: A Heartwarming Final Act", "senior-pet-saturdays-a-heartwarming-final-act", "Senior Pets"),
    ("May Meatless Monday Week 4: Helping the Environment", "may-meatless-monday-week-4-helping-the-environment", "Plant-Based Living"),
    ("Senior Pet Saturdays: Senior Pets for Seniors", "senior-pet-saturdays-senior-pets-for-seniors", "Senior Pets"),
    ("May Meatless Mondays Week 3: How to Make Meatless Monday a Success", "may-meatless-mondays-week-3-how-to-make-meatless-monday-a-success", "Plant-Based Living"),
    ("Senior Pet Saturdays: What You Need to Know", "senior-pet-saturdays-what-you-need-to-know", "Senior Pets"),
    ("May Meatless Mondays Week 2: But What Will I Eat?", "may-meatless-mondays-week-2-but-what-will-i-eat", "Plant-Based Living"),
    ("Senior Pet Saturdays: Be a Life-Changer", "senior-pet-saturdays-be-a-life-changer", "Senior Pets"),
    ("Using Animals for Human Gain", "using-animals-for-human-gain", "Animal Welfare"),
    ("May Meatless Mondays Week 1: An Introduction", "may-meatless-mondays-week-1-an-introduction", "Plant-Based Living"),
    ("Senior Pet Saturday: Older Pets Need You", "senior-pet-saturday-older-pets-need-you", "Senior Pets"),
    ("The Endangered Species List Continues to Grow", "the-endangered-species-list-continues-to-grow", "Animal Welfare"),
    ("Why You Should Join the Vegan Clothing Movement", "why-you-should-join-the-vegan-clothing-movement", "Plant-Based Living"),
    ("Puppy Protection Act", "puppy-protection-act", "Animal Welfare"),
    ("Cruelty-Free Makeup - The Way of the Future", "cruelty-free-makeup-the-way-of-the-future", "Plant-Based Living"),
    ("Overcrowding Kills", "overcrowding-kills", "Spay & Neuter"),
    ("How to Help the Helpless Animals", "how-to-help-the-helpless-animals", "Animal Welfare"),
    ("Senior Pet Saturday: Even More Love to Give", "senior-pet-saturday-even-more-love-to-give", "Senior Pets"),
    ("Mississippi Tornadoes: The Aftermath for Animal Shelters", "mississippi-tornadoes-the-aftermath-for-animal-shelters", "Animal Welfare"),
    ("Wildlife Sanctuary in Your Backyard for Spring", "wildlife-sanctuary-in-your-backyard-for-spring", "Animal Welfare"),
    ("Pot & Pets: is it safe?", "pot-pets-is-it-safe", "Pet Care"),
    ("Meatless Mondays Matter", "meatless-mondays-matter-2", "Plant-Based Living"),
    ("Meatless Mondays Matter", "meatless-mondays-matter", "Plant-Based Living"),
    ("Senior Pet Saturday: Why a Senior Pet May Be Right For You", "senior-pet-saturday-why-a-senior-pet-may-be-right-for-you", "Senior Pets"),
    ("Animals Deserve a More Humane World: You Can Help", "animals-deserve-a-more-humane-world-you-can-help", "Animal Welfare"),
    ("Second Winter is Here. Protect Your Pet's Paws", "second-winter-is-here-protect-your-pets-paws", "Pet Care"),
    ("How to Help the Animals in Turkey", "how-to-help-the-animals-in-turkey", "Animal Welfare"),
    ("The Importance of Spay and Neuter", "the-importance-of-spay-and-neuter", "Spay & Neuter"),
    ("Pet Adoption: A Journey of Love and Responsibility", "pet-adoption-a-journey-of-love-and-responsibility", "Adoption"),
]
# Category order on the filter bar, and each one's card colour. Eight
# categories, five brand colours: the "-deep" variants are darker shades so no
# two categories look the same.
BLOG_CATEGORIES = [
    ("Adoption", "coral"),
    ("Senior Pets", "orange"),
    ("Fostering & Volunteering", "blue"),
    ("Spay & Neuter", "teal"),
    ("Pet Care", "blue-deep"),
    ("Animal Welfare", "navy"),
    ("Plant-Based Living", "teal-deep"),
    ("Giving", "coral-deep"),
]
# The post reproduced on blog-post.html as the article template.
BLOG_SAMPLE_SLUG = "how-your-10-monthly-donation-really-helps-shelter-animals"

# /videos-and-more: the featured Instagram post, and the "And More..!" wall
# of photos and videos in the live page's order (2026-10-20). The photos are
# images from the NHS Instagram, re-hosted in assets/img; the videos are Vimeo
# (vertical, 9:16). The live page gives none of them titles.
INSTAGRAM_HANDLE = "nationalhumane"
INSTAGRAM_FEATURED = "https://www.instagram.com/p/DX8EX5HvPh_/"
# ("photo", image file) or ("vimeo", video id)
# "And more" items that are also posts on @nationalhumane's Instagram, with
# the post's shortcode. Compared against ALL 1,006 posts (pulled through the
# Graph API on 2026-12-01; perceptual-hash ranking, then checked by eye):
# every one of the 18 items is an Instagram post. build.py hides these
# (HIDE_MORE_IG_DUPLICATES); with all of them hidden the section is dropped.
MORE_IN_IG_FEED = {
    "videos-more-01.jpg": "DLDnaHAp-mK",
    "1121408430": "DGo1pq8pgNO",      # "Every moment outside the cage"
    "videos-more-02.jpg": "DIM6R96pEun",
    "1121408406": "DDQhvRNpR9W",      # "Just need the time to adjust"
    "1121408389": "C18gvugtBnk",      # also posted again as DCaAI45yK1Z
    "1121408461": "DJxOyrdp6tw",      # "A little treat"
    "1121408444": "DIFFyGdpUJ3",      # "Showing love to the shelter's gentle giant"
    "videos-more-03.jpg": "DdXve8NxVt7",  # also DLoIj0opsR1
    "videos-more-04.jpg": "DKAXgTMJS7y",
    "1121408417": "DFT8rx4JN-v",      # "This is your sign to visit your local shelter"
    "videos-more-05.jpg": "DJDWX06pSSB",
    "videos-more-06.jpg": "DH4d3xkpef0",
    "1121408484": "DKYRXzGJTv5",      # "If you're looking for a sign to adopt"
    "videos-more-07.jpg": "DKQSL8KBGzm",
    "videos-more-08.jpg": "DFbesEHJ5De",
    "1121408501": "DLOYOtkphWf",      # "Not broken"
    "videos-more-09.jpg": "DHbazubpBNF",
    "videos-more-10.jpg": "DCPYoFNpx9G",
}

VIDEOS_AND_MORE = [
    ("photo", "videos-more-01.jpg"),
    ("vimeo", "1121408430"),
    ("photo", "videos-more-02.jpg"),
    ("vimeo", "1121408406"),
    ("vimeo", "1121408389"),
    ("vimeo", "1121408461"),
    ("vimeo", "1121408444"),
    ("photo", "videos-more-03.jpg"),
    ("photo", "videos-more-04.jpg"),
    ("vimeo", "1121408417"),
    ("photo", "videos-more-05.jpg"),
    ("photo", "videos-more-06.jpg"),
    ("vimeo", "1121408484"),
    ("photo", "videos-more-07.jpg"),
    ("photo", "videos-more-08.jpg"),
    ("vimeo", "1121408501"),
    ("photo", "videos-more-09.jpg"),
    ("photo", "videos-more-10.jpg"),
]

# ---------------------------------------------------------------------------
# Educational videos — the YouTube Shorts carousel under the home page hero
# ---------------------------------------------------------------------------
# The live home page fetches this playlist in the browser through the YouTube
# Data API, so new videos show up on their own. The prototype uses a snapshot
# of the playlist, refreshed 2026-10-20 (9 videos, newest first); the WordPress
# build should pull the playlist itself.
EDU_PLAYLIST_ID = "PLsIcOzw_C46xsdSpdIaopLjzA4n2hSebh"
EDU_PLAYLIST_URL = "https://www.youtube.com/playlist?list=" + EDU_PLAYLIST_ID
# Reworded from the playlist's own description on YouTube ("Meet Kapiolani -
# animal advocate with years of experience in shelter volunteering and animal
# rescue. With each video, she teaches us something new about the animal safety.")
EDU_PLAYLIST_INTRO = ("An animal advocate with years of experience in shelter volunteering and "
                      "animal rescue, Kapiolani teaches us something new about animal safety "
                      "in every video.")
# (YouTube video id, title) — titles as published, minus the all-caps and emoji.
EDU_VIDEOS = [
    ("OXtJ0dgRhHw", "We need your help to keep saving animals in need"),
    ("qTSJEdN_TYg", "Enter to win while saving animals in need"),
    ("vsFYHhMeMpo", "We donated a $1K shopping spree"),
    ("-l9j1tZLAjc", "The most emotional animal rescues have one thing in common"),
    ("2APCMlkKzIA", "Why can't you volunteer or foster?"),
    ("90Cf6X35cRU", "This 3-3-3 rule saves lives"),
    ("SFKD_TzzcRA", "Here's why senior shelter dogs love the deepest"),
    ("WALa7sAT5UI", "The biggest sign you should adopt a shelter pet"),
    ("6jUTEeyMllg", "7 million new shelter dogs and cats each year"),
]
