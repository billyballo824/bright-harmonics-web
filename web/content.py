"""Single source of truth for copy and media.

Every page is generated from this file. Text lives under ``COPY[lang]``;
the two language trees deliberately mirror each other, so adding a section
means adding it to both.
"""

# --------------------------------------------------------------------------- #
# Brand / contact
# --------------------------------------------------------------------------- #

SITE = {
    "name": "Bright Harmonics",
    "claim": "Live Music. Distinctive Moments.",
    "email": "management@brightharmonics.com",
    "phone": "0176 803 00 631",
    "phone_href": "+4917680300631",
    "instagram": "https://www.instagram.com/bright_harmonics/",
    "instagram_handle": "@bright_harmonics",
    "base_url": "https://brightharmonics.com",
    "region": "Hamburg & Norddeutschland",
    "street": "Stammannstraße 32",
    "city": "22303 Hamburg",
    "country": "Deutschland",
    "tax_id": "43/054/06029",
}

# Web3Forms access key for the contact form. Create one (free) at
# https://web3forms.com by entering management@brightharmonics.com —
# the key arrives by email and is safe to publish here.
WEB3FORMS_KEY = ""

# --------------------------------------------------------------------------- #
# Navigation
# --------------------------------------------------------------------------- #

NAV = {
    "de": [
        ("Start", "/"),
        ("Über uns", "/ueber-uns/"),
        ("Leistungen", "/leistungen/"),
        ("Galerie", "/galerie/"),
        ("Kontakt", "/kontakt/"),
    ],
    "en": [
        ("Home", "/en/"),
        ("About", "/en/about/"),
        ("Services", "/en/services/"),
        ("Gallery", "/en/gallery/"),
        ("Contact", "/en/contact/"),
    ],
}

LEGAL_LINKS = {
    "de": [("Impressum", "/impressum/"), ("Datenschutz", "/datenschutz/")],
    "en": [("Imprint", "/en/imprint/"), ("Privacy", "/en/privacy/")],
}

# --------------------------------------------------------------------------- #
# Images
# --------------------------------------------------------------------------- #
# ``src``  absolute path on disk, processed at build time into WebP sets.
# ``cat``  gallery filter: live | studio | rehearsal
# ``hero`` used as the top-of-page image.

IMG = r"C:\Users\antua\Dropbox\Shared Folders\Deniz - Antonio\Bright Harmonics"
IMG_D = r"D:\Music\Bright Harmonics"

IMAGES = [
    {
        "slug": "studio-duo",
        "src": IMG + r"\Bright Harmonics_Studio_Foto_Privat.jpg",
        "cat": "studio",
        "alt": {
            "de": "Bright Harmonics im Studio",
            "en": "Bright Harmonics in the studio",
        },
    },
    {
        "slug": "tiziana",
        "src": IMG + r"\Deniz Tiziana Eigen.jpg",
        "cat": "portrait",
        "alt": {
            "de": "Tiziana Eigen, Sängerin von Bright Harmonics",
            "en": "Tiziana Eigen, singer of Bright Harmonics",
        },
    },
    {
        "slug": "antonio",
        "src": IMG + r"\Antonio De Rosis.jpg",
        "cat": "portrait",
        "alt": {
            "de": "Antonio De Rosis, Gitarrist von Bright Harmonics",
            "en": "Antonio De Rosis, guitarist of Bright Harmonics",
        },
    },
    {
        "slug": "rehearsal-1",
        "src": IMG_D + r"\Rehearsals\07 June 2026\Photos & Videos\Edited\reh_07.06 (68).jpg",
        "cat": "rehearsal",
        "alt": {
            "de": "Bright Harmonics bei der Probe",
            "en": "Bright Harmonics at rehearsal",
        },
    },
    {
        "slug": "rehearsal-2",
        "src": IMG_D + r"\Rehearsals\07 June 2026\Photos & Videos\Edited\reh_07.06 (93).jpg",
        "cat": "rehearsal",
        "alt": {
            "de": "Probe im Juni: Gitarre und Gesang",
            "en": "June rehearsal: guitar and vocals",
        },
    },
    {
        "slug": "rehearsal-3",
        "src": IMG_D + r"\Rehearsals\07 June 2026\Photos & Videos\Edited\reh_07.06 (126).jpg",
        "cat": "rehearsal",
        "alt": {
            "de": "Tiziana bei der Probe",
            "en": "Tiziana at rehearsal",
        },
    },
    {
        "slug": "winefest-1",
        "src": IMG_D + r"\Wine Festival Barmsted 2026\M50\JPEGs\winefest26_(3).JPG",
        "cat": "live",
        "alt": {
            "de": "Bright Harmonics auf dem Weinfest Barmstedt 2026",
            "en": "Bright Harmonics at the Barmstedt wine festival 2026",
        },
    },
    {
        "slug": "bei-der-probe",
        "src": IMG + r"\bei der probe.png",
        "cat": "rehearsal",
        "alt": {
            "de": "Tiziana und Antonio bei der Probe",
            "en": "Tiziana and Antonio at rehearsal",
        },
    },
    {
        "slug": "live-duo",
        "src": IMG + r"\Bright Harmonics_Live_Foto_Privat.jpg",
        "cat": "live",
        "alt": {
            "de": "Tiziana und Antonio von Bright Harmonics live auf der Bühne",
            "en": "Tiziana and Antonio of Bright Harmonics performing live",
        },
    },
]

HERO_SLUG = "live-duo"
HERO_MOBILE_SLUG = "studio-duo"

# --------------------------------------------------------------------------- #
# Video & audio
# --------------------------------------------------------------------------- #

VIDEO_DIR = IMG_D + r"\Wine Festival Barmsted 2026"

VIDEOS = [
    {
        "slug": "showreel",
        "src": VIDEO_DIR + r"\Bright_Harmonics_Showreel.mp4",
        "start": None,
        "duration": None,
        "poster_at": 8,
        "title": "Showreel 2026",
        "meta": {"de": "3:14 · Weinfest Barmstedt", "en": "3:14 · Barmstedt wine festival"},
        "feature": True,
    },
    {
        "slug": "valerie",
        "src": VIDEO_DIR + r"\M50\Edited Videos\Valerie.mp4",
        "start": 52,
        "duration": 30,
        "poster_at": 3,
        "title": "Valerie",
        "meta": {"de": "Live · Weinfest Barmstedt 2026", "en": "Live · Barmstedt wine festival 2026"},
    },
    {
        "slug": "hotel-california",
        "src": VIDEO_DIR + r"\M50\Edited Videos\Hotel California.mp4",
        "start": 62,
        "duration": 30,
        "poster_at": 4,
        "title": "Hotel California",
        "meta": {"de": "Live · Weinfest Barmstedt 2026", "en": "Live · Barmstedt wine festival 2026"},
    },
    {
        "slug": "photograph",
        "src": VIDEO_DIR + r"\M50\Edited Videos\Photograph.mp4",
        "start": 70,
        "duration": 30,
        "poster_at": 5,
        "title": "Photograph",
        "meta": {"de": "Live · Weinfest Barmstedt 2026", "en": "Live · Barmstedt wine festival 2026"},
    },
    {
        "slug": "te-amo",
        "src": IMG_D + r"\Rehearsals\12 Oct 2026\Edited\Te amo.mp4",
        "start": 30,
        "duration": 30,
        "poster_at": 12,
        "title": "Te Amo",
        "meta": {"de": "Probe · Oktober 2026", "en": "Rehearsal · October 2026"},
    },
    {
        "slug": "a-thousand-years",
        "src": IMG_D + r"\Rehearsals\07 June 2026\Photos & Videos\Videos\Final Cuts\A thousands years_1.mp4",
        "start": None,
        "duration": None,
        "poster_at": 12,
        "title": "A Thousand Years",
        "meta": {"de": "Probe · Juni 2026", "en": "Rehearsal · June 2026"},
    },
]

AUDIO = [
    {
        "slug": "memories-of-the-sunset",
        "src": r"D:\Music\Reaper Media\Reaper Projects\Deniz\Memories of the sunset\Mixes\Memories of the sunset.mp3",
        "title": "Memories of the Sunset",
        "meta": {"de": "Original · 2025", "en": "Original · 2025"},
        "cover": "studio-duo",
        "encode": None,  # already a clean 128 kb/s mp3
    },
    {
        "slug": "rose-colored-glasses",
        "src": r"D:\Music\Reaper Media\Reaper Projects\Deniz\Rose Colored Glasses\Final Outputs\Rose Colored Glasses.wav",
        "title": "Rose Colored Glasses",
        "meta": {"de": "Original · 2025", "en": "Original · 2025"},
        "cover": "live-duo",
        "encode": "192k",
    },
]

# --------------------------------------------------------------------------- #
# Copy
# --------------------------------------------------------------------------- #

COPY = {}

COPY["de"] = {
    "html_lang": "de",
    "locale": "de_DE",
    "skip": "Zum Inhalt springen",
    "menu": "Menü",
    "close": "Schließen",
    "nav_label": "Hauptnavigation",
    "lang_switch": "EN",
    "lang_switch_label": "Switch to English",

    "meta": {
        "home": {
            "title": "Bright Harmonics — Akustik-Duo für Hochzeiten & Events",
            "desc": "Bright Harmonics ist ein Akustik-Duo aus Hamburg: Tiziana (Gesang) und Antonio (Gitarre) gestalten die Musik für Hochzeiten, Empfänge, Galas und Firmenfeiern.",
        },
        "about": {
            "title": "Über uns — Bright Harmonics",
            "desc": "Tiziana und Antonio: zwei Musiker, zwei Wege, ein Duo. Die Geschichte hinter Bright Harmonics.",
        },
        "services": {
            "title": "Leistungen — Bright Harmonics",
            "desc": "Live-Musik für Hochzeiten, private Feiern, Corporate Events und Galas. Eigene PA, flexibles Setup, Repertoire auf Deutsch, Englisch und Spanisch.",
        },
        "gallery": {
            "title": "Galerie — Bright Harmonics",
            "desc": "Bilder und Videos von Bright Harmonics: live, im Studio und in der Probe.",
        },
        "contact": {
            "title": "Kontakt & Booking — Bright Harmonics",
            "desc": "Anfrage für euer Event: Hochzeit, Feier oder Firmenveranstaltung. Bright Harmonics antwortet in der Regel innerhalb von 24 Stunden.",
        },
        "imprint": {"title": "Impressum — Bright Harmonics", "desc": "Impressum und Anbieterkennzeichnung."},
        "privacy": {"title": "Datenschutz — Bright Harmonics", "desc": "Informationen zur Verarbeitung personenbezogener Daten."},
    },

    "hero": {
        "kicker": "Akustik-Duo · Hamburg",
        "claim": "Live Music. Distinctive Moments.",
        "lede": "Handgemachte Musik für Hochzeiten, Empfänge und besondere Abende — mit Stimme, Gitarre und einem Gespür für den richtigen Moment.",
        "cta_primary": "Termin anfragen",
        "cta_secondary": "Musik hören",
        "scroll": "Entdecken",
        "img_alt": "Bright Harmonics live",
    },

    "home": {
        "intro_eyebrow": "Willkommen",
        "intro_title": "Wir spielen nicht einfach Songs. Wir gestalten den Klang eines Abends.",
        "intro_body": "Tiziana und Antonio sind Bright Harmonics — ein Akustik-Duo, das Vertrautes neu erzählt. Ob zeremoniell, intim oder ausgelassen: Wir passen Klang, Dynamik und Repertoire an den Charakter eures Events an.",
        "intro_link": "Mehr über uns",
        "services_eyebrow": "Leistungen",
        "services_title": "Musik für den Anlass, nicht für die Bühne.",
        "services_link": "Alle Leistungen",
        "card_link": "Mehr erfahren",
        "gallery_eyebrow": "Galerie",
        "gallery_title": "Momente, die bleiben.",
        "gallery_link": "Alle Bilder ansehen",
        "music_eyebrow": "Hören & Sehen",
        "music_title": "Aus dem Weingut, aus dem Studio, aus dem Moment.",
        "music_body": "Ein Ausschnitt aus unseren Auftritten — und zwei eigene Songs, die wir für Bright Harmonics geschrieben haben.",
        "showreel": "Showreel ansehen",
        "tracks_title": "Eigene Songs",
        "quote": "Anspruchsvolle Live-Musik, musikalische Authentizität und besondere Momente — mit einem Sound, der sich harmonisch in jedes Event einfügt und dennoch in Erinnerung bleibt.",
        "quote_by": "Bright Harmonics",
        "booking_title": "Erzählt uns von eurem Abend.",
        "booking_body": "Wir melden uns mit einem persönlichen Angebot — in der Regel innerhalb von 24 Stunden.",
        "booking_cta": "Anfrage senden",
    },

    "services_teaser": [
        {
            "title": "Hochzeiten",
            "text": "Von der Trauung bis zur ersten Tanzrunde — der musikalische rote Faden für euren Tag.",
            "img": "bei-der-probe",
        },
        {
            "title": "Private Feiern",
            "text": "Geburtstage, Jubiläen und Gartenfeste. Musik, die sich dem Abend anpasst, statt ihn zu übertönen.",
            "img": "rehearsal-2",
        },
        {
            "title": "Corporate & Galas",
            "text": "Empfänge, Dinners und Firmenjubiläen. Elegant, professionell, passend zu eurer Marke.",
            "img": "live-duo",
        },
    ],

    "about": {
        "eyebrow": "Über uns",
        "title": "Zwei Musiker, ein Gespür für den Moment.",
        "lede": "Bright Harmonics entstand aus der Freude, Musik direkt zu teilen — ohne Umwege, ohne Kulisse, mit Stimme und Gitarre.",
        "p1": "Tiziana und Antonio kennen die Bühne aus ganz verschiedenen Richtungen: klassische Gesangsausbildung, Singer-Songwriter-Konzerte in Los Angeles, Gitarrenstudium in Italien, Rock-, Folk- und Funkbands. Bei Bright Harmonics treffen diese Wege aufeinander.",
        "p2": "Was uns verbindet, ist dieselbe Idee: Musik soll nicht lauter sein als der Abend, sondern schöner. Deshalb hören wir zu, bevor wir spielen — und stimmen Repertoire, Lautstärke und Ablauf auf euch ab.",
        "members_title": "Die Stimmen",
        "tiziana_role": "Gesang & Songwriting",
        "tiziana_bio": "Tiziana ist Sängerin und Songwriterin. Ihre Reise begann in Hamburg mit klassischem Gesangsunterricht und Chorauftritten, führte über Open-Mic-Abende in Los Angeles — wo sie innerhalb einer Woche einen Auftritt im legendären Pig ’N Whistle in Hollywood erhielt — und mündete in ihre eigene Musik, die auf allen großen Streaming-Plattformen zu hören ist. Bei Bright Harmonics verbindet sie erzählerische Tiefe mit einer Bühnenpräsenz, die sofort Nähe schafft.",
        "tiziana_quote": "Ich bin Geschichtenerzählerin. Ich schreibe über das Leben und teile meine Sicht.",
        "antonio_role": "Gitarre, Komposition & Produktion",
        "antonio_bio": "Antonio begann in Italien mit klassischem Gitarrenstudium und fand über Rock-, Folk- und Akustikbands zur E-Gitarre. Heute ist er Komponist, Produzent und Gitarrist — er entwickelt eigene Songs vom ersten melodischen Einfall bis zum fertigen Mix und begleitet andere Künstler im Studio. 2025 gründete er Bright Harmonics mit Tiziana; seit 2026 ist er zudem Leadgitarrist der Hamburger Funk-Rock-Band Burning Peaches.",
        "antonio_quote": "Ein Instrument, viele Stimmen. Ich suche den Klang, der den Song trägt.",
        "credits": "Porträtfotografie: Martin Bauendahl",
        "values_title": "Was uns wichtig ist",
        "values": [
            ["Atmosphäre vor Lautstärke", "Wir dosieren Dynamik und Klang so, dass Gespräche möglich bleiben und der Moment trotzdem trägt."],
            ["Handgemacht", "Keine Playbacks, keine Konserve. Stimme, Gitarre und zwei Musiker, die zuhören."],
            ["Flexibel", "Von der Trauung im kleinen Kreis bis zur Gala mit großer Bühne — mit eigener PA oder in eure Technik integriert."],
            ["Dreisprachig", "Deutsch, Englisch, Spanisch — für Gäste, die von überall kommen."],
        ],
        "languages": "Deutsch · English · Español",
        "cta": "Lernt uns kennen",
    },

    "services": {
        "eyebrow": "Leistungen",
        "title": "Was wir für euren Anlass tun.",
        "lede": "Jedes Event ist anders. Deshalb gibt es bei uns kein Programm von der Stange, sondern einen musikalischen Rahmen, der zu euch passt.",
        "cards": [
            {
                "title": "Hochzeiten",
                "text": "Von der Trauung über den Empfang bis zur ersten Tanzrunde: Wir begleiten euren Tag musikalisch — leise, wo es intim wird, und mitreißend, wenn gefeiert wird.",
                "bullets": [
                    "Trauungs- und Empfangslieder nach Wunsch",
                    "Hintergrundmusik für Sektempfang und Dinner",
                    "Begleitung des ersten Tanzes",
                    "Absprache mit Trauredner:in und Location",
                ],
                "img": "bei-der-probe",
            },
            {
                "title": "Private Feiern",
                "text": "Geburtstage, Jubiläen, Gartenfeste und Sommerabende. Musik, die sich dem Abend anpasst, statt ihn zu übertönen.",
                "bullets": [
                    "Repertoire nach Stimmung und Gästekreis",
                    "Akustisch oder mit E-Gitarre",
                    "Eigene PA für kleine bis mittlere Bühnen",
                    "Moderierte Übergänge auf Wunsch",
                ],
                "img": "rehearsal-3",
            },
            {
                "title": "Corporate & Galas",
                "text": "Empfänge, Firmenjubiläen, Dinners und Preisverleihungen. Elegant, professionell und mit einem Sound, der zu eurer Marke passt.",
                "bullets": [
                    "Dezente Hintergrundmusik bis zum Showact",
                    "Abstimmung mit Agentur und Veranstaltungstechnik",
                    "Professioneller Auf- und Abbau",
                    "Transparente Angebote, ordentliche Rechnungen",
                ],
                "img": "live-duo",
            },
            {
                "title": "Saison & Anlass",
                "text": "Sommerliche Open-Air-Abende, festliche Weihnachtsfeiern, internationale Gäste. Unser Repertoire ist flexibel — und passt sich dem Kalender an.",
                "bullets": [
                    "Weihnachts- und Winterrepertoire",
                    "Deutsch, Englisch, Spanisch",
                    "Eigene Kompositionen im Programm",
                    "Anreise im Umkreis von Hamburg",
                ],
                "img": "rehearsal-1",
            },
        ],
        "included_title": "Immer dabei",
        "included": [
            "Eigene hochwertige PA-Anlage für kleine bis mittlere Bühnen",
            "Flexible Besetzung: Akustik- oder E-Gitarre",
            "Repertoire in drei Sprachen",
            "Eigene Kompositionen im Programm",
            "Elegantes Erscheinungsbild und professionelle Vorbereitung",
            "Einbindung in vorhandene Veranstaltungstechnik",
        ],
        "process_title": "So arbeiten wir",
        "process": [
            ["Kennenlernen", "Ihr erzählt uns von eurem Anlass, euren Gästen und dem, was euch wichtig ist."],
            ["Planen", "Wir stimmen Repertoire, Ablauf und Technik ab und schicken euch ein individuelles Angebot."],
            ["Spielen", "Wir kommen vorbereitet, bauen auf und sind da, wenn es zählt."],
        ],
        "pricing_title": "Preise auf Anfrage",
        "pricing_body": "Jedes Event ist anders — deshalb nennen wir keine Pauschale. Erzählt uns von eurem Abend, wir erstellen euch ein passendes Angebot.",
        "pricing_cta": "Angebot anfragen",
    },

    "gallery": {
        "eyebrow": "Galerie",
        "title": "Augenblicke.",
        "lede": "Live, im Studio, in der Probe — ein paar Momente aus dem, was wir tun.",
        "filters": [["all", "Alle"], ["live", "Live"], ["studio", "Studio"], ["rehearsal", "Probe"], ["portrait", "Porträts"]],
        "video_title": "Bewegtbild",
        "video_lede": "Ausschnitte aus unseren Auftritten — und unser Showreel.",
        "showreel": "Showreel 2026",
        "play": "Abspielen",
        "view": "Ansehen",
    },

    "contact": {
        "eyebrow": "Kontakt",
        "title": "Erzählt uns von eurem Abend.",
        "lede": "Datum, Ort, Anlass — und alles, was euch wichtig ist. Wir antworten in der Regel innerhalb von 24 Stunden.",
        "form": {
            "name": "Name",
            "email": "E-Mail",
            "phone": "Telefon (optional)",
            "event": "Anlass",
            "event_options": ["Hochzeit", "Private Feier", "Corporate / Gala", "Sonstiges"],
            "date": "Datum (optional)",
            "location": "Ort / Location (optional)",
            "message": "Eure Nachricht",
            "consent": "Ich bin damit einverstanden, dass meine Angaben zur Bearbeitung meiner Anfrage gespeichert werden. Details in der Datenschutzerklärung.",
            "submit": "Anfrage senden",
            "success": "Danke für eure Nachricht. Wir melden uns in Kürze.",
            "error": "Die Nachricht konnte nicht gesendet werden. Bitte schreibt uns direkt an management@brightharmonics.com oder ruft an: 0176 803 00 631.",
            "required": "Pflichtfeld",
        },
        "direct_title": "Direkt",
        "email_label": "E-Mail",
        "phone_label": "Telefon",
        "ig_label": "Instagram",
        "note": "Für kurzfristige Anfragen erreicht ihr uns am schnellsten per Instagram oder Telefon.",
        "response": "Antwort in der Regel innerhalb von 24 Stunden.",
    },

    "footer": {
        "tagline": "Akustik-Duo für Hochzeiten, Feiern und besondere Abende.",
        "contact_title": "Kontakt",
        "follow": "Folgen",
        "rights": "Alle Rechte vorbehalten.",
        "credits": "Fotografie: Martin Bauendahl · Antonio De Rosis",
        "made": "Website von Bright Harmonics",
    },

    "legal": {
        "imprint_title": "Impressum",
        "imprint_updated": "Stand: Dezember 2026",
        "privacy_title": "Datenschutzerklärung",
        "privacy_updated": "Stand: Dezember 2026",
    },
}

COPY["en"] = {
    "html_lang": "en",
    "locale": "en_GB",
    "skip": "Skip to content",
    "menu": "Menu",
    "close": "Close",
    "nav_label": "Main navigation",
    "lang_switch": "DE",
    "lang_switch_label": "Auf Deutsch wechseln",

    "meta": {
        "home": {
            "title": "Bright Harmonics — Acoustic duo for weddings & events",
            "desc": "Bright Harmonics is an acoustic duo from Hamburg: Tiziana (vocals) and Antonio (guitar) create the music for weddings, receptions, galas and corporate events.",
        },
        "about": {
            "title": "About — Bright Harmonics",
            "desc": "Tiziana and Antonio: two musicians, two paths, one duo. The story behind Bright Harmonics.",
        },
        "services": {
            "title": "Services — Bright Harmonics",
            "desc": "Live music for weddings, private celebrations, corporate events and galas. Own PA, flexible setup, repertoire in German, English and Spanish.",
        },
        "gallery": {
            "title": "Gallery — Bright Harmonics",
            "desc": "Photos and videos of Bright Harmonics: live, in the studio and at rehearsal.",
        },
        "contact": {
            "title": "Contact & booking — Bright Harmonics",
            "desc": "Enquire about your event: wedding, celebration or corporate occasion. Bright Harmonics usually replies within 24 hours.",
        },
        "imprint": {"title": "Imprint — Bright Harmonics", "desc": "Legal notice and provider information."},
        "privacy": {"title": "Privacy — Bright Harmonics", "desc": "Information on how personal data is processed."},
    },

    "hero": {
        "kicker": "Acoustic duo · Hamburg",
        "claim": "Live Music. Distinctive Moments.",
        "lede": "Handmade music for weddings, receptions and memorable evenings — with voice, guitar and a feel for the right moment.",
        "cta_primary": "Enquire about a date",
        "cta_secondary": "Hear our music",
        "scroll": "Explore",
        "img_alt": "Bright Harmonics performing live",
    },

    "home": {
        "intro_eyebrow": "Welcome",
        "intro_title": "We don’t just play songs. We shape the sound of an evening.",
        "intro_body": "Tiziana and Antonio are Bright Harmonics — an acoustic duo that tells familiar songs in their own way. Ceremonial, intimate or full of energy: we adapt sound, dynamics and repertoire to the character of your event.",
        "intro_link": "More about us",
        "services_eyebrow": "Services",
        "services_title": "Music for the occasion, not for the stage.",
        "services_link": "All services",
        "card_link": "Learn more",
        "gallery_eyebrow": "Gallery",
        "gallery_title": "Moments that stay.",
        "gallery_link": "View all photos",
        "music_eyebrow": "Listen & watch",
        "music_title": "From the vineyard, from the studio, from the moment.",
        "music_body": "A glimpse of our live performances — and two original songs we wrote for Bright Harmonics.",
        "showreel": "Watch the showreel",
        "tracks_title": "Original songs",
        "quote": "Sophisticated live music, artistic authenticity and distinctive moments — a sound that blends effortlessly into every event while leaving a lasting impression.",
        "quote_by": "Bright Harmonics",
        "booking_title": "Tell us about your evening.",
        "booking_body": "We’ll come back to you with a personal offer — usually within 24 hours.",
        "booking_cta": "Send an enquiry",
    },

    "services_teaser": [
        {
            "title": "Weddings",
            "text": "From the ceremony to the first dance — a musical thread running through your day.",
            "img": "bei-der-probe",
        },
        {
            "title": "Private celebrations",
            "text": "Birthdays, anniversaries and garden parties. Music that adapts to the evening instead of drowning it out.",
            "img": "rehearsal-2",
        },
        {
            "title": "Corporate & galas",
            "text": "Receptions, dinners and company anniversaries. Elegant, professional, in tune with your brand.",
            "img": "live-duo",
        },
    ],

    "about": {
        "eyebrow": "About",
        "title": "Two musicians, one feel for the moment.",
        "lede": "Bright Harmonics grew out of the joy of sharing music directly — no detours, no backdrop, just voice and guitar.",
        "p1": "Tiziana and Antonio come to the stage from very different directions: classical vocal training, singer-songwriter shows in Los Angeles, guitar studies in Italy, rock, folk and funk bands. At Bright Harmonics those paths meet.",
        "p2": "What connects us is the same idea: music shouldn’t be louder than the evening, it should make it more beautiful. So we listen before we play — and tune repertoire, volume and flow to you.",
        "members_title": "The voices",
        "tiziana_role": "Vocals & songwriting",
        "tiziana_bio": "Tiziana is a singer and songwriter. Her journey began in Hamburg with classical singing lessons and choir performances, led through open-mic nights in Los Angeles — where she landed a set at the legendary Pig ’N Whistle in Hollywood within a week — and into her own music, available on all major streaming platforms. With Bright Harmonics she pairs narrative depth with a stage presence that creates instant closeness.",
        "tiziana_quote": "I am a storyteller. I write about life and share my perspective.",
        "antonio_role": "Guitar, composition & production",
        "antonio_bio": "Antonio began studying classical guitar in Italy and moved to electric guitar through rock, folk and acoustic bands. Today he is a composer, producer and guitarist — developing his own songs from the first melodic idea to the final mix, and helping other artists realise their visions in the studio. In 2025 he founded Bright Harmonics with Tiziana; since 2026 he has also been lead guitarist of the Hamburg funk-rock band Burning Peaches.",
        "antonio_quote": "One instrument, many voices. I look for the sound that carries the song.",
        "credits": "Portrait photography: Martin Bauendahl",
        "values_title": "What matters to us",
        "values": [
            ["Atmosphere over volume", "We shape dynamics and tone so that conversation stays possible while the moment still carries."],
            ["Handmade", "No playbacks, no backing tracks. Voice, guitar and two musicians who listen."],
            ["Flexible", "From an intimate ceremony to a gala on a large stage — with our own PA or integrated into your system."],
            ["Three languages", "German, English, Spanish — for guests who come from everywhere."],
        ],
        "languages": "Deutsch · English · Español",
        "cta": "Get to know us",
    },

    "services": {
        "eyebrow": "Services",
        "title": "What we do for your occasion.",
        "lede": "Every event is different. So instead of an off-the-shelf programme, we build a musical frame that fits you.",
        "cards": [
            {
                "title": "Weddings",
                "text": "From the ceremony through the reception to the first dance: we accompany your day musically — quiet where it becomes intimate, and rousing when the celebration takes over.",
                "bullets": [
                    "Ceremony and reception songs of your choice",
                    "Background music for drinks reception and dinner",
                    "Accompaniment for the first dance",
                    "Coordination with celebrant and venue",
                ],
                "img": "bei-der-probe",
            },
            {
                "title": "Private celebrations",
                "text": "Birthdays, anniversaries, garden parties and summer evenings. Music that adapts to the evening instead of drowning it out.",
                "bullets": [
                    "Repertoire matched to mood and guests",
                    "Acoustic or with electric guitar",
                    "Own PA for small to medium stages",
                    "Hosted transitions on request",
                ],
                "img": "rehearsal-3",
            },
            {
                "title": "Corporate & galas",
                "text": "Receptions, company anniversaries, dinners and award ceremonies. Elegant, professional and with a sound that suits your brand.",
                "bullets": [
                    "From discreet background music to a show act",
                    "Coordination with agencies and technical crews",
                    "Professional setup and teardown",
                    "Clear quotes and proper invoices",
                ],
                "img": "live-duo",
            },
            {
                "title": "Season & occasion",
                "text": "Summer open-air evenings, festive Christmas celebrations, international guests. Our repertoire is flexible — and follows the calendar.",
                "bullets": [
                    "Christmas and winter repertoire",
                    "German, English, Spanish",
                    "Original compositions in the set",
                    "Travel within the Hamburg region",
                ],
                "img": "rehearsal-1",
            },
        ],
        "included_title": "Always included",
        "included": [
            "Own high-quality PA for small to medium stages",
            "Flexible setup: acoustic or electric guitar",
            "Repertoire in three languages",
            "Original compositions in the programme",
            "Polished appearance and professional preparation",
            "Integration into existing venue equipment",
        ],
        "process_title": "How we work",
        "process": [
            ["Get to know each other", "You tell us about your occasion, your guests and what matters to you."],
            ["Plan", "We align repertoire, flow and technical setup, and send you an individual offer."],
            ["Perform", "We arrive prepared, set up and are there when it counts."],
        ],
        "pricing_title": "Prices on request",
        "pricing_body": "Every event is different — which is why we don’t quote a flat rate. Tell us about your evening and we’ll put together an offer that fits.",
        "pricing_cta": "Request an offer",
    },

    "gallery": {
        "eyebrow": "Gallery",
        "title": "Moments.",
        "lede": "Live, in the studio, at rehearsal — a few moments from what we do.",
        "filters": [["all", "All"], ["live", "Live"], ["studio", "Studio"], ["rehearsal", "Rehearsal"], ["portrait", "Portraits"]],
        "video_title": "Moving image",
        "video_lede": "Excerpts from our performances — and our showreel.",
        "showreel": "Showreel 2026",
        "play": "Play",
        "view": "Watch",
    },

    "contact": {
        "eyebrow": "Contact",
        "title": "Tell us about your evening.",
        "lede": "Date, place, occasion — and anything that matters to you. We usually reply within 24 hours.",
        "form": {
            "name": "Name",
            "email": "Email",
            "phone": "Phone (optional)",
            "event": "Occasion",
            "event_options": ["Wedding", "Private celebration", "Corporate / gala", "Other"],
            "date": "Date (optional)",
            "location": "Place / venue (optional)",
            "message": "Your message",
            "consent": "I agree that my details may be stored to process my enquiry. Details in the privacy policy.",
            "submit": "Send enquiry",
            "success": "Thank you for your message. We’ll be in touch shortly.",
            "error": "The message could not be sent. Please email management@brightharmonics.com or call +49 176 80300631.",
            "required": "Required",
        },
        "direct_title": "Direct",
        "email_label": "Email",
        "phone_label": "Phone",
        "ig_label": "Instagram",
        "note": "For short-notice enquiries, Instagram or a phone call is the fastest way to reach us.",
        "response": "Usually a reply within 24 hours.",
    },

    "footer": {
        "tagline": "Acoustic duo for weddings, celebrations and memorable evenings.",
        "contact_title": "Contact",
        "follow": "Follow",
        "rights": "All rights reserved.",
        "credits": "Photography: Martin Bauendahl · Antonio De Rosis",
        "made": "Website by Bright Harmonics",
    },

    "legal": {
        "imprint_title": "Imprint",
        "imprint_updated": "Last updated: December 2026",
        "privacy_title": "Privacy policy",
        "privacy_updated": "Last updated: December 2026",
    },
}
