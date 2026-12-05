"""HTML rendering: shared shell, components and the individual pages."""
from __future__ import annotations

import os
from html import escape

from . import content

SITE = content.SITE

PATHS = {
    "home": {"de": "/", "en": "/en/"},
    "about": {"de": "/ueber-uns/", "en": "/en/about/"},
    "services": {"de": "/leistungen/", "en": "/en/services/"},
    "gallery": {"de": "/galerie/", "en": "/en/gallery/"},
    "contact": {"de": "/kontakt/", "en": "/en/contact/"},
    "imprint": {"de": "/impressum/", "en": "/en/imprint/"},
    "privacy": {"de": "/datenschutz/", "en": "/en/privacy/"},
}

ALT_LANG = {"de": "en", "en": "de"}

NAV_KEYS = ["home", "about", "services", "gallery", "contact"]
LEGAL_KEYS = ["imprint", "privacy"]

ARROW = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" class="icon">'
    '<path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" '
    'stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
)
PLAY = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" class="icon">'
    '<path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
)
CLOSE = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" class="icon">'
    '<path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" '
    'stroke-width="1.2" stroke-linecap="round"/></svg>'
)
INSTAGRAM = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" class="icon">'
    '<rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    '<circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    '<circle cx="17.2" cy="6.8" r="1.1" fill="currentColor"/></svg>'
)
MAIL = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" class="icon">'
    '<rect x="3" y="5.5" width="18" height="13" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    '<path d="M3.6 6.4L12 13l8.4-6.6" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'
)
PHONE = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" class="icon">'
    '<path d="M6.6 3.5h2.6l1.4 3.9-1.9 1.4a12.4 12.4 0 0 0 6.5 6.5l1.4-1.9 3.9 1.4v2.6a2 2 0 0 1-2.2 2A17.5 17.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2z" '
    'fill="none" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"/></svg>'
)


# --------------------------------------------------------------------------- #
# URL helpers
# --------------------------------------------------------------------------- #

def url_for(page: str, lang: str) -> str:
    return PATHS[page][lang]


def absolute(path: str) -> str:
    return SITE["base_url"].rstrip("/") + path


# --------------------------------------------------------------------------- #
# Image component
# --------------------------------------------------------------------------- #

def picture(media: dict, slug: str, alt_lang: str, sizes: str = "100vw",
            cls: str = "", loading: str = "lazy", priority: bool = False) -> str:
    img = media["images"][slug]
    variants = img["variants"]
    srcset = ", ".join(f"/assets/img/{slug}-{v['w']}.webp {v['w']}w" for v in variants)
    largest = variants[-1]
    alt = img["alt"][alt_lang]
    attrs = [
        f'src="/assets/img/{slug}-{largest["w"]}.webp"',
        f'srcset="{srcset}"',
        f'sizes="{sizes}"',
        f'width="{largest["w"]}"',
        f'height="{largest["h"]}"',
        f'alt="{escape(alt)}"',
        f'loading="{loading}"',
        'decoding="async"',
    ]
    if priority:
        attrs.append('fetchpriority="high"')
    if cls:
        attrs.append(f'class="{cls}"')
    return "<img " + " ".join(attrs) + ">"


def bg_style(media: dict, slug: str) -> str:
    img = media["images"][slug]
    v = img["variants"][min(1, len(img["variants"]) - 1)]
    return f'background-image:url(/assets/img/{slug}-{v["w"]}.webp)'


# --------------------------------------------------------------------------- #
# Shell
# --------------------------------------------------------------------------- #

def srcset(media: dict, slug: str) -> str:
    return ", ".join(
        "/assets/img/%s-%d.webp %dw" % (slug, v["w"], v["w"])
        for v in media["images"][slug]["variants"]
    )


def hero_picture(media: dict, lang: str, desktop_slug: str, mobile_slug: str) -> str:
    """Hero art direction: portrait crop on phones, landscape on wider screens."""
    desk = media["images"][desktop_slug]
    mob = media["images"][mobile_slug]
    big = desk["variants"][-1]
    return (
        "<picture>"
        f'<source media="(max-width: 700px)" srcset="{srcset(media, mobile_slug)}" '
        f'sizes="100vw" width="{mob["variants"][-1]["w"]}" height="{mob["variants"][-1]["h"]}">'
        f'<img class="hero-img" src="/assets/img/{desktop_slug}-{big["w"]}.webp" '
        f'srcset="{srcset(media, desktop_slug)}" sizes="100vw" '
        f'width="{big["w"]}" height="{big["h"]}" '
        f'alt="{escape(desk["alt"][lang])}" loading="eager" decoding="async" fetchpriority="high">'
        "</picture>"
    )


def head(lang: str, page: str, media: dict, preload_slug: str | None = None) -> str:
    copy = content.COPY[lang]
    meta = copy["meta"][page]
    path = url_for(page, lang)
    canonical = absolute(path)
    other = ALT_LANG[lang]
    other_path = absolute(url_for(page, other))
    og_image = absolute("/assets/og-image.jpg")
    desktop = lang

    links = [
        f'<link rel="canonical" href="{canonical}">',
        f'<link rel="alternate" hreflang="{lang}" href="{canonical}">',
        f'<link rel="alternate" hreflang="{other}" href="{other_path}">',
        f'<link rel="alternate" hreflang="x-default" href="{absolute(url_for(page, "de"))}">',
        '<link rel="icon" href="/assets/favicon/favicon-32.png" sizes="32x32">',
        '<link rel="apple-touch-icon" href="/assets/favicon/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        '<link rel="preload" href="/static/fonts/cormorant-garamond-300.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/static/fonts/jost-300.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="/static/fonts/fonts.css">',
        '<link rel="stylesheet" href="/static/css/style.css">',
        '<noscript><style>.reveal{opacity:1!important;transform:none!important}</style></noscript>',
    ]
    if preload_slug:
        img = media["images"][preload_slug]
        v = img["variants"][-1]
        links.append(
            f'<link rel="preload" as="image" href="/assets/img/{preload_slug}-{v["w"]}.webp" '
            f'imagesrcset="{srcset(media, preload_slug)}" imagesizes="100vw" fetchpriority="high">'
        )
        if preload_slug == content.HERO_SLUG:
            mob = media["images"][content.HERO_MOBILE_SLUG]
            mv = mob["variants"][-1]
            links.append(
                f'<link rel="preload" as="image" href="/assets/img/{content.HERO_MOBILE_SLUG}-{mv["w"]}.webp" '
                f'imagesrcset="{srcset(media, content.HERO_MOBILE_SLUG)}" imagesizes="100vw" '
                f'media="(max-width: 700px)" fetchpriority="high">'
            )

    jsonld = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"MusicGroup","name":"Bright Harmonics",
"description":"{copy["meta"]["home"]["desc"]}",
"url":"{absolute("/")}","image":"{og_image}","logo":"{absolute("/assets/favicon/icon-512.png")}",
"email":"{SITE["email"]}","sameAs":["{SITE["instagram"]}"],
"areaServed":{{"@type":"Country","name":"Germany"}},
"member":[{{"@type":"Person","name":"Tiziana Eigen","jobTitle":"Vocals"}},{{"@type":"Person","name":"Antonio De Rosis","jobTitle":"Guitar"}}]}}
</script>'''

    return f'''<!doctype html>
<html lang="{copy["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(meta["title"])}</title>
<meta name="description" content="{escape(meta["desc"])}">
<meta name="theme-color" content="#faf7f4">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bright Harmonics">
<meta property="og:locale" content="{copy["locale"]}">
<meta property="og:title" content="{escape(meta["title"])}">
<meta property="og:description" content="{escape(meta["desc"])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(meta["title"])}">
<meta name="twitter:description" content="{escape(meta["desc"])}">
<meta name="twitter:image" content="{og_image}">
<meta name="robots" content="index,follow">
{chr(10).join(links)}
{jsonld}
<script>document.documentElement.className += " js";</script>
</head>
<body class="page-{page} lang-{desktop}">'''


def header(lang: str, page: str) -> str:
    copy = content.COPY[lang]
    other = ALT_LANG[lang]
    items = []
    for key in NAV_KEYS:
        current = ' aria-current="page"' if key == page else ""
        items.append(f'<li><a href="{url_for(key, lang)}"{current}>{copy_menu(lang, key)}</a></li>')
    nav = "".join(items)
    return f'''
<a class="skip-link" href="#main">{copy["skip"]}</a>
<header class="site-header" data-header>
  <div class="wrap header-inner">
    <a class="brand" href="{url_for("home", lang)}" aria-label="Bright Harmonics">
      <span class="brand-name">Bright Harmonics</span>
    </a>
    <nav class="nav" id="nav" aria-label="{copy["nav_label"]}">
      <ul>{nav}</ul>
      <div class="nav-foot">
        <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>
      </div>
    </nav>
    <div class="header-actions">
      <a class="lang" href="{url_for(page, other)}" hreflang="{other}" lang="{other}" aria-label="{copy["lang_switch_label"]}">{copy["lang_switch"]}</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav" data-menu>
        <span class="menu-toggle-label">{copy["menu"]}</span>
        <span class="menu-toggle-bars" aria-hidden="true"><i></i><i></i></span>
      </button>
    </div>
  </div>
</header>
'''


def copy_menu(lang: str, key: str) -> str:
    labels = {
        "de": {"home": "Start", "about": "Über uns", "services": "Leistungen", "gallery": "Galerie", "contact": "Kontakt"},
        "en": {"home": "Home", "about": "About", "services": "Services", "gallery": "Gallery", "contact": "Contact"},
    }
    return labels[lang][key]


def footer(lang: str) -> str:
    copy = content.COPY[lang]
    nav = "".join(
        f'<li><a href="{url_for(key, lang)}">{copy_menu(lang, key)}</a></li>' for key in NAV_KEYS
    )
    legal = "".join(
        f'<li><a href="{url_for(key, lang)}">{escape(legal_label(lang, key))}</a></li>' for key in LEGAL_KEYS
    )
    year = 2026
    return f'''
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <p class="footer-wordmark">Bright Harmonics</p>
      <p class="footer-tagline">{copy["footer"]["tagline"]}</p>
      <a class="footer-mail" href="mailto:{SITE["email"]}">{SITE["email"]}</a>
    </div>
    <nav class="footer-col" aria-label="{copy["nav_label"]}">
      <p class="footer-title">{copy["footer"]["contact_title"]}</p>
      <ul>{nav}</ul>
    </nav>
    <div class="footer-col">
      <p class="footer-title">{copy["footer"]["follow"]}</p>
      <a class="footer-social" href="{SITE["instagram"]}" target="_blank" rel="noopener">{INSTAGRAM}<span>{SITE["instagram_handle"]}</span></a>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>© {year} Bright Harmonics. {copy["footer"]["rights"]}</p>
    <ul class="footer-legal">{legal}</ul>
  </div>
</footer>
'''


def legal_label(lang: str, key: str) -> str:
    return {
        "de": {"imprint": "Impressum", "privacy": "Datenschutz"},
        "en": {"imprint": "Imprint", "privacy": "Privacy"},
    }[lang][key]


def shell(lang: str, page: str, media: dict, body: str, preload_slug: str | None = None) -> str:
    return (
        head(lang, page, media, preload_slug)
        + header(lang, page)
        + '<main id="main">'
        + body
        + "</main>"
        + footer(lang)
        + lightbox()
        + f'<script src="/static/js/main.js" defer></script>\n</body>\n</html>'
    )


def not_found(media: dict) -> str:
    """Static 404 served by GitHub Pages for unknown paths (no canonical, noindex)."""
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Seite nicht gefunden — Bright Harmonics</title>
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="#faf7f4">
<link rel="icon" href="/assets/favicon/favicon-32.png" sizes="32x32">
<link rel="stylesheet" href="/static/fonts/fonts.css">
<link rel="stylesheet" href="/static/css/style.css">
</head>
<body class="page-home lang-de">
{header("de", "home")}
<main id="main">
<section class="page-hero">
  <div class="wrap page-hero-inner reveal">
    <p class="eyebrow">404</p>
    <h1 class="page-title">Diese Seite gibt es nicht.</h1>
    <p class="page-lede">Vielleicht wurde sie verschoben. Zurück zur <a href="/">Startseite</a> — or go to the <a href="/en/">English home page</a>.</p>
    <p><a class="btn btn-solid" href="/">Zur Startseite {ARROW}</a></p>
  </div>
</section>
</main>
{footer("de")}
<script src="/static/js/main.js" defer></script>
</body>
</html>'''


def lightbox() -> str:
    return '''
<div class="lightbox" data-lightbox hidden>
  <div class="lightbox-backdrop" data-lightbox-close></div>
  <div class="lightbox-inner" role="dialog" aria-modal="true" aria-label="Media">
    <button class="lightbox-close" type="button" data-lightbox-close aria-label="Schließen">''' + CLOSE + '''</button>
    <button class="lightbox-prev" type="button" data-lightbox-prev aria-label="Zurück">''' + ARROW.replace('class="icon"', 'class="icon icon-flip"') + '''</button>
    <figure class="lightbox-stage" data-lightbox-stage></figure>
    <button class="lightbox-next" type="button" data-lightbox-next aria-label="Weiter">''' + ARROW + '''</button>
    <p class="lightbox-count" data-lightbox-count></p>
  </div>
</div>
'''


# --------------------------------------------------------------------------- #
# Shared sections
# --------------------------------------------------------------------------- #

def section_head(eyebrow: str, title: str, lede: str = "", align: str = "left") -> str:
    lede_html = f'<p class="lede">{lede}</p>' if lede else ""
    eyebrow_html = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f'''
<div class="section-head align-{align} reveal">
  {eyebrow_html}
  <h2 class="section-title">{title}</h2>
  {lede_html}
</div>'''


def booking_band(lang: str) -> str:
    copy = content.COPY[lang]["home"]
    return f'''
<section class="band">
  <div class="wrap band-inner reveal">
    <p class="eyebrow light">{content.COPY[lang]["contact"]["eyebrow"]}</p>
    <h2>{copy["booking_title"]}</h2>
    <p class="band-body">{copy["booking_body"]}</p>
    <a class="btn btn-ivory" href="{url_for("contact", lang)}">{copy["booking_cta"]} {ARROW}</a>
  </div>
</section>'''


# --------------------------------------------------------------------------- #
# Home
# --------------------------------------------------------------------------- #

def page_home(media: dict, lang: str) -> str:
    c = content.COPY[lang]
    h = c["home"]
    hero = c["hero"]

    teaser = "".join(
        f'''
    <a class="card reveal" href="{url_for("services", lang)}">
      <div class="card-media">{picture(media, item["img"], lang, "(max-width: 760px) 100vw, 33vw")}</div>
      <h3 class="card-title">{item["title"]}</h3>
      <p class="card-text">{item["text"]}</p>
      <span class="card-link">{c["home"]["card_link"]} {ARROW}</span>
    </a>'''
        for item in c["services_teaser"]
    )

    gallery_slugs = ["winefest-1", "rehearsal-2", "studio-duo", "live-duo", "rehearsal-1", "rehearsal-grey"]
    strip = "".join(
        f'<a class="strip-item reveal" href="{url_for("gallery", lang)}">{picture(media, slug, lang, "(max-width: 760px) 50vw, 25vw")}</a>'
        for slug in gallery_slugs
    )

    tracks = "".join(
        f'''<div class="track" data-track data-src="/assets/audio/{a["slug"]}.mp3">
          <button class="track-play" type="button" data-play aria-label="{c["gallery"]["play"]} {escape(a["title"])}">{PLAY}</button>
          <div class="track-meta"><p class="track-title">{escape(a["title"])}</p><p class="track-sub">{a["meta"][lang]}</p></div>
          <div class="track-bar"><span data-progress></span></div>
          <span class="track-time" data-time>0:00</span>
        </div>'''
        for a in media["audio"].values()
    )

    showreel = media["videos"]["showreel"]

    body = f'''
<section class="hero" aria-label="Bright Harmonics">
  <div class="hero-media">{hero_picture(media, lang, content.HERO_SLUG, content.HERO_MOBILE_SLUG)}</div>
  <div class="hero-veil"></div>
  <div class="wrap hero-inner">
    <p class="hero-kicker">{hero["kicker"]}</p>
    <h1 class="hero-title"><span class="sr-only">Bright Harmonics — </span>Live Music.<br><em>Distinctive Moments.</em></h1>
    <p class="hero-lede">{hero["lede"]}</p>
    <div class="hero-actions">
      <a class="btn btn-solid" href="{url_for("contact", lang)}">{hero["cta_primary"]} {ARROW}</a>
      <a class="btn btn-ghost" href="#musik">{hero["cta_secondary"]}</a>
    </div>
  </div>
  <div class="hero-scroll"><span>{hero["scroll"]}</span><i></i></div>
</section>

<section class="intro">
  <div class="wrap intro-inner reveal">
    <img class="brand-seal" src="/assets/img/brand-logo.webp" alt="" width="520" height="520" loading="lazy" decoding="async">
    <p class="eyebrow">{h["intro_eyebrow"]}</p>
    <h2 class="statement">{h["intro_title"]}</h2>
    <p class="intro-body">{h["intro_body"]}</p>
    <a class="link-arrow" href="{url_for("about", lang)}">{h["intro_link"]} {ARROW}</a>
  </div>
</section>

<section class="services-teaser">
  <div class="wrap">
    {section_head(h["services_eyebrow"], h["services_title"])}
    <div class="cards">{teaser}</div>
    <p class="section-foot reveal"><a class="link-arrow" href="{url_for("services", lang)}">{h["services_link"]} {ARROW}</a></p>
  </div>
</section>

<section class="split">
  <div class="wrap split-inner">
    <div class="split-media reveal">{picture(media, "studio-duo", lang, "(max-width: 860px) 100vw, 46vw")}</div>
    <div class="split-text reveal">
      <p class="eyebrow">{c["about"]["eyebrow"]}</p>
      <h2 class="section-title">{c["about"]["title"]}</h2>
      <p>{c["about"]["lede"]}</p>
      <p>{c["about"]["p2"]}</p>
      <a class="link-arrow" href="{url_for("about", lang)}">{h["intro_link"]} {ARROW}</a>
    </div>
  </div>
</section>

<section class="gallery-strip">
  <div class="wrap">
    {section_head(h["gallery_eyebrow"], h["gallery_title"])}
  </div>
  <div class="strip">{strip}</div>
  <div class="wrap"><p class="section-foot reveal"><a class="link-arrow" href="{url_for("gallery", lang)}">{h["gallery_link"]} {ARROW}</a></p></div>
</section>

<section class="music" id="musik">
  <div class="wrap">
    {section_head(h["music_eyebrow"], h["music_title"], h["music_body"])}
    <div class="music-grid">
      <button class="video-tile reveal" type="button"
        data-video="/{showreel["file"]}" data-poster="/{showreel["poster"]}" data-title="{escape(showreel["title"])}">
        <img src="/{showreel["poster"]}" alt="" width="{showreel["width"]}" height="{showreel["height"]}" loading="lazy" decoding="async">
        <span class="video-play">{PLAY}</span>
        <span class="video-label"><strong>{h["showreel"]}</strong><em>{showreel["meta"][lang]}</em></span>
      </button>
      <div class="tracks reveal">
        <p class="tracks-title">{h["tracks_title"]}</p>
        {tracks}
      </div>
    </div>
  </div>
</section>

<section class="quote">
  <div class="wrap quote-inner reveal">
    <p class="quote-mark" aria-hidden="true">“</p>
    <blockquote>{h["quote"]}</blockquote>
    <p class="quote-by">{h["quote_by"]}</p>
  </div>
</section>
''' + booking_band(lang)

    return shell(lang, "home", media, body, preload_slug=content.HERO_SLUG)


# --------------------------------------------------------------------------- #
# About
# --------------------------------------------------------------------------- #

def page_about(media: dict, lang: str) -> str:
    c = content.COPY[lang]
    a = c["about"]

    values = "".join(
        f'''<div class="value reveal"><h3>{v[0]}</h3><p>{v[1]}</p></div>'''
        for v in a["values"]
    )

    body = f'''
<section class="page-hero">
  <div class="wrap page-hero-inner reveal">
    <p class="eyebrow">{a["eyebrow"]}</p>
    <h1 class="page-title">{a["title"]}</h1>
    <p class="page-lede">{a["lede"]}</p>
  </div>
</section>

<section class="prose-section">
  <div class="wrap prose-grid">
    <div class="prose reveal">
      <p>{a["p1"]}</p>
      <p>{a["p2"]}</p>
      <p class="languages">{a["languages"]}</p>
    </div>
    <div class="prose-media reveal">{picture(media, "live-duo", lang, "(max-width: 860px) 100vw, 42vw")}</div>
  </div>
</section>

<section class="members">
  <div class="wrap">
    <h2 class="section-title reveal">{a["members_title"]}</h2>

    <article class="member reveal">
      <div class="member-media">{picture(media, "tiziana", lang, "(max-width: 760px) 100vw, 36vw")}</div>
      <div class="member-body">
        <p class="eyebrow">{a["tiziana_role"]}</p>
        <h3 class="member-name">Tiziana</h3>
        <p>{a["tiziana_bio"]}</p>
        <blockquote class="member-quote">“{a["tiziana_quote"]}”</blockquote>
      </div>
    </article>

    <article class="member member-reverse reveal">
      <div class="member-media">{picture(media, "antonio", lang, "(max-width: 760px) 100vw, 36vw")}</div>
      <div class="member-body">
        <p class="eyebrow">{a["antonio_role"]}</p>
        <h3 class="member-name">Antonio</h3>
        <p>{a["antonio_bio"]}</p>
        <blockquote class="member-quote">“{a["antonio_quote"]}”</blockquote>
      </div>
    </article>
    <p class="credit reveal">{a["credits"]}</p>
  </div>
</section>

<section class="values">
  <div class="wrap">
    <h2 class="section-title reveal">{a["values_title"]}</h2>
    <div class="values-grid">{values}</div>
  </div>
</section>
''' + booking_band(lang)

    return shell(lang, "about", media, body)


# --------------------------------------------------------------------------- #
# Services
# --------------------------------------------------------------------------- #

def page_services(media: dict, lang: str) -> str:
    c = content.COPY[lang]
    s = c["services"]

    cards = "".join(
        f'''
    <article class="service reveal">
      <div class="service-media">{picture(media, card["img"], lang, "(max-width: 860px) 100vw, 50vw")}</div>
      <div class="service-body">
        <h3 class="service-title">{card["title"]}</h3>
        <p>{card["text"]}</p>
        <ul class="ticks">{"".join(f"<li>{b}</li>" for b in card["bullets"])}</ul>
      </div>
    </article>'''
        for card in s["cards"]
    )

    included = "".join(f"<li>{i}</li>" for i in s["included"])
    process = "".join(
        f'''<div class="step reveal"><span class="step-no">0{i + 1}</span><h3>{p[0]}</h3><p>{p[1]}</p></div>'''
        for i, p in enumerate(s["process"])
    )

    body = f'''
<section class="page-hero">
  <div class="wrap page-hero-inner reveal">
    <p class="eyebrow">{s["eyebrow"]}</p>
    <h1 class="page-title">{s["title"]}</h1>
    <p class="page-lede">{s["lede"]}</p>
  </div>
</section>

<section class="service-list">
  <div class="wrap">{cards}</div>
</section>

<section class="included">
  <div class="wrap included-inner">
    <div class="reveal">
      <h2 class="section-title">{s["included_title"]}</h2>
    </div>
    <ul class="included-list reveal">{included}</ul>
  </div>
</section>

<section class="process">
  <div class="wrap">
    <h2 class="section-title reveal">{s["process_title"]}</h2>
    <div class="steps">{process}</div>
  </div>
</section>

<section class="pricing">
  <div class="wrap pricing-inner reveal">
    <h2>{s["pricing_title"]}</h2>
    <p>{s["pricing_body"]}</p>
    <a class="btn btn-solid" href="{url_for("contact", lang)}">{s["pricing_cta"]} {ARROW}</a>
  </div>
</section>
'''
    return shell(lang, "services", media, body)


# --------------------------------------------------------------------------- #
# Gallery
# --------------------------------------------------------------------------- #

def page_gallery(media: dict, lang: str) -> str:
    c = content.COPY[lang]
    g = c["gallery"]
    imgs = [media["images"][i["slug"]] for i in content.IMAGES]

    filters = "".join(
        f'<button type="button" class="chip{" is-active" if key == "all" else ""}" data-filter="{key}">{label}</button>'
        for key, label in g["filters"]
    )

    items = []
    for img in imgs:
        items.append(
            f'''<button class="g-item reveal cat-{img["cat"]}" type="button"
              data-src="/assets/img/{img["slug"]}-{img["variants"][-1]["w"]}.webp"
              data-caption="{escape(img["alt"][lang])}" data-kind="image">
              {picture(media, img["slug"], lang, "(max-width: 700px) 100vw, (max-width: 1100px) 50vw, 33vw")}
            </button>'''
        )

    clips = [v for v in media["videos"].values() if not v["feature"]]
    clip_cards = "".join(
        f'''<button class="video-card reveal" type="button" data-video="/{v["file"]}" data-poster="/{v["poster"]}" data-title="{escape(v["title"])}">
          <img src="/{v["poster"]}" alt="{escape(v["title"])} — Bright Harmonics" width="{v["width"]}" height="{v["height"]}" loading="lazy" decoding="async">
          <span class="video-play small">{PLAY}</span>
          <span class="video-card-meta"><strong>{escape(v["title"])}</strong><em>{v["meta"][lang]}</em></span>
        </button>'''
        for v in clips
    )
    show = media["videos"]["showreel"]

    body = f'''
<section class="page-hero">
  <div class="wrap page-hero-inner reveal">
    <p class="eyebrow">{g["eyebrow"]}</p>
    <h1 class="page-title">{g["title"]}</h1>
    <p class="page-lede">{g["lede"]}</p>
  </div>
</section>

<section class="gallery">
  <div class="wrap">
    <div class="filters reveal" role="group" aria-label="Filter">{filters}</div>
    <div class="gallery-grid" data-gallery>{''.join(items)}</div>
  </div>
</section>

<section class="video-section">
  <div class="wrap">
    {section_head("", g["video_title"], g["video_lede"])}
    <button class="wide-video reveal" type="button" data-video="/{show["file"]}" data-poster="/{show["poster"]}" data-title="{escape(show["title"])}">
      <img src="/{show["poster"]}" alt="" width="{show["width"]}" height="{show["height"]}" loading="lazy" decoding="async">
      <span class="video-play">{PLAY}</span>
      <span class="wide-video-label"><strong>{g["showreel"]}</strong><em>{show["meta"][lang]}</em></span>
    </button>
    <div class="video-grid">{clip_cards}</div>
  </div>
</section>
''' + booking_band(lang)

    return shell(lang, "gallery", media, body)


# --------------------------------------------------------------------------- #
# Contact
# --------------------------------------------------------------------------- #

def page_contact(media: dict, lang: str) -> str:
    c = content.COPY[lang]
    k = c["contact"]
    f = k["form"]
    options = "".join(f'<option>{o}</option>' for o in f["event_options"])
    privacy = url_for("privacy", lang)
    consent = f["consent"]
    if "Datenschutzerklärung" in consent:
        consent = consent.replace(
            "Datenschutzerklärung", f'<a href="{privacy}">Datenschutzerklärung</a>'
        )
    elif "privacy policy" in consent:
        consent = consent.replace(
            "privacy policy", f'<a href="{privacy}">privacy policy</a>'
        )

    body = f'''
<section class="page-hero">
  <div class="wrap page-hero-inner reveal">
    <p class="eyebrow">{k["eyebrow"]}</p>
    <h1 class="page-title">{k["title"]}</h1>
    <p class="page-lede">{k["lede"]}</p>
  </div>
</section>

<section class="contact">
  <div class="wrap contact-grid">
    <form class="contact-form reveal" method="POST" action="https://api.web3forms.com/submit"
          data-form data-success="{escape(f["success"])}" data-error="{escape(f["error"])}">
      <input type="hidden" name="access_key" value="{content.WEB3FORMS_KEY}">
      <input type="hidden" name="subject" value="Anfrage über brightharmonics.com — {k["eyebrow"]}">
      <input type="hidden" name="from_name" value="Bright Harmonics Website">
      <input type="hidden" name="redirect" value="{absolute(url_for("contact", lang))}">
      <input type="checkbox" name="botcheck" class="honeypot" tabindex="-1" autocomplete="off">

      <div class="field-row">
        <label class="field"><span>{f["name"]}</span><input type="text" name="name" autocomplete="name" required></label>
        <label class="field"><span>{f["email"]}</span><input type="email" name="email" autocomplete="email" required></label>
      </div>
      <div class="field-row">
        <label class="field"><span>{f["phone"]}</span><input type="tel" name="phone" autocomplete="tel"></label>
        <label class="field"><span>{f["event"]}</span><select name="event"><option value="">—</option>{options}</select></label>
      </div>
      <div class="field-row">
        <label class="field"><span>{f["date"]}</span><input type="date" name="date"></label>
        <label class="field"><span>{f["location"]}</span><input type="text" name="location"></label>
      </div>
      <label class="field"><span>{f["message"]}</span><textarea name="message" rows="5" required></textarea></label>
      <label class="check"><input type="checkbox" name="consent" required><span>{consent}</span></label>
      <button class="btn btn-solid" type="submit">{f["submit"]} {ARROW}</button>
      <p class="form-note" data-form-note tabindex="-1" hidden></p>
    </form>

    <aside class="contact-aside reveal">
      <div class="aside-block">
        <p class="eyebrow">{k["direct_title"]}</p>
        <a class="aside-link" href="mailto:{SITE["email"]}">{MAIL}<span>{SITE["email"]}</span></a>
        <a class="aside-link" href="tel:{SITE["phone_href"]}">{PHONE}<span>{SITE["phone"]}</span></a>
        <a class="aside-link" href="{SITE["instagram"]}" target="_blank" rel="noopener">{INSTAGRAM}<span>{SITE["instagram_handle"]}</span></a>
      </div>
      <div class="aside-block">
        <p class="aside-note">{k["response"]}</p>
        <p class="aside-note muted">{k["note"]}</p>
      </div>
    </aside>
  </div>
</section>
'''
    return shell(lang, "contact", media, body)


# --------------------------------------------------------------------------- #
# Legal
# --------------------------------------------------------------------------- #

def page_imprint(media: dict, lang: str) -> str:
    c = content.COPY[lang]
    t = c["legal"]
    if lang == "de":
        content_html = f'''
<p class="eyebrow">Rechtliches</p>
<h1 class="page-title">{t["imprint_title"]}</h1>
<p class="legal-sub">{t["imprint_updated"]}</p>
<div class="legal-body">
  <h2>Angaben gemäß § 5 DDG</h2>
  <p>Bright Harmonics<br>Deniz Tiziana Eigen &amp; Antonio De Rosis<br>
  {SITE["street"]}<br>{SITE["city"]}<br>{SITE["country"]}</p>
  <h2>Kontakt</h2>
  <p>Telefon: <a href="tel:{SITE["phone_href"]}">{SITE["phone"]}</a><br>
  E-Mail: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p>
  <h2>Steuernummer</h2>
  <p>Steuernummer: {SITE["tax_id"]}</p>
  <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
  <p>Deniz Tiziana Eigen &amp; Antonio De Rosis<br>{SITE["street"]}, {SITE["city"]}</p>
  <h2>Streitschlichtung</h2>
  <p>Wir sind nicht verpflichtet und nicht bereit, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
  <h2>Haftung für Inhalte</h2>
  <p>Als Diensteanbieter sind wir gemäß § 7 Abs. 1 DDG für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. Nach §§ 8 bis 10 DDG sind wir als Diensteanbieter jedoch nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen.</p>
  <h2>Haftung für Links</h2>
  <p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Deshalb können wir für diese fremden Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich.</p>
  <h2>Urheberrecht</h2>
  <p>Die durch die Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen Urheberrecht. Fotos und Videos dürfen ohne ausdrückliche Zustimmung nicht verwendet werden.</p>
</div>'''
    else:
        content_html = f'''
<p class="eyebrow">Legal</p>
<h1 class="page-title">{t["imprint_title"]}</h1>
<p class="legal-sub">{t["imprint_updated"]}</p>
<div class="legal-body">
  <h2>Provider information</h2>
  <p>Bright Harmonics<br>Deniz Tiziana Eigen &amp; Antonio De Rosis<br>
  Stammannstrasse 32<br>22303 Hamburg<br>Germany</p>
  <h2>Contact</h2>
  <p>Phone: <a href="tel:{SITE["phone_href"]}">{SITE["phone"]}</a><br>
  Email: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p>
  <h2>Tax number</h2>
  <p>Tax number: {SITE["tax_id"]}</p>
  <h2>Responsible for content</h2>
  <p>Deniz Tiziana Eigen &amp; Antonio De Rosis<br>Stammannstrasse 32, 22303 Hamburg</p>
  <h2>Online dispute resolution</h2>
  <p>We are neither obliged nor willing to take part in dispute resolution proceedings before a consumer arbitration board.</p>
  <h2>Liability for content</h2>
  <p>As a service provider we are responsible for our own content on these pages in accordance with general law. We are not obliged to monitor transmitted or stored third-party information or to investigate circumstances that indicate unlawful activity.</p>
  <h2>Liability for links</h2>
  <p>Our website contains links to external third-party websites whose content we cannot influence. Therefore we cannot assume any liability for this external content. The respective provider or operator is always responsible for the content of the linked pages.</p>
  <h2>Copyright</h2>
  <p>The content and works created by the site operators on these pages are subject to German copyright law. Photos and videos may not be used without express permission.</p>
</div>'''
    body = '<section class="legal"><div class="wrap legal-wrap reveal">' + content_html + '</div></section>'
    return shell(lang, "imprint", media, body)


def page_privacy(media: dict, lang: str) -> str:
    c = content.COPY[lang]
    t = c["legal"]
    privacy_form = url_for("contact", lang)

    if lang == "de":
        blocks = f'''
<p class="eyebrow">Rechtliches</p>
<h1 class="page-title">{t["privacy_title"]}</h1>
<p class="legal-sub">{t["privacy_updated"]}</p>
<div class="legal-body">
  <h2>1. Verantwortlicher</h2>
  <p>Bright Harmonics, Deniz Tiziana Eigen &amp; Antonio De Rosis, {SITE["street"]}, {SITE["city"]}, E-Mail: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>, Telefon: <a href="tel:{SITE["phone_href"]}">{SITE["phone"]}</a>.</p>

  <h2>2. Grundsätze</h2>
  <p>Wir verarbeiten personenbezogene Daten nur, soweit dies für die Bereitstellung einer funktionsfähigen Website sowie unserer Inhalte und Leistungen erforderlich ist. Diese Website setzt keine Analyse- oder Marketing-Cookies ein und bindet keine Social-Media-Plugins ein.</p>

  <h2>3. Hosting</h2>
  <p>Diese Website wird über GitHub Pages bereitgestellt, einen Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA (ein Unternehmen der Microsoft-Gruppe). Beim Aufruf der Website verarbeitet GitHub technisch notwendige Verbindungsdaten (z. B. IP-Adresse, Datum und Uhrzeit des Zugriffs, aufgerufene Datei, Browsertyp, Referrer) in Server-Logfiles. Rechtsgrundlage ist unser berechtigtes Interesse an einem sicheren und stabilen Betrieb der Website (Art. 6 Abs. 1 lit. f DSGVO). GitHub ist unter dem EU-US Data Privacy Framework zertifiziert; Grundlage der Übermittlung sind die Standardvertragsklauseln der EU-Kommission.</p>

  <h2>4. Kontaktformular</h2>
  <p>Wenn ihr uns über das Kontaktformular schreibt, werden die von euch angegebenen Daten (Name, E-Mail-Adresse, optional Telefon, Anlass, Datum, Ort und Nachricht) an uns übermittelt und zum Zweck der Bearbeitung eurer Anfrage gespeichert. Für die technische Zustellung nutzen wir den Formulardienst Web3Forms (web3forms.com); die Angaben werden dabei über dessen Server geleitet und per E-Mail an uns weitergegeben. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Anbahnung eines Vertrags) bzw. Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Beantwortung von Anfragen). Die Daten löschen wir, sobald sie für die Bearbeitung nicht mehr erforderlich sind und keine gesetzlichen Aufbewahrungspflichten entgegenstehen.</p>

  <h2>5. Kontakt per E-Mail und Telefon</h2>
  <p>Bei einer Kontaktaufnahme per E-Mail oder Telefon werden die übermittelten Daten zum Zweck der Bearbeitung der Anfrage gespeichert (Art. 6 Abs. 1 lit. b bzw. lit. f DSGVO).</p>

  <h2>6. Schriftarten und Medien</h2>
  <p>Schriftarten, Bilder und Videos werden von unserem eigenen Server bzw. von GitHub Pages ausgeliefert. Es findet keine Verbindung zu Google Fonts oder vergleichbaren Diensten statt.</p>

  <h2>7. Instagram</h2>
  <p>Auf dieser Website befinden sich lediglich Links zu unserem Instagram-Profil. Beim Anklicken eines Links werdet ihr zu Instagram weitergeleitet; erst ab diesem Zeitpunkt gelten die Datenschutzbestimmungen von Meta. Es sind keine Instagram-Plugins eingebettet.</p>

  <h2>8. Eure Rechte</h2>
  <p>Ihr habt das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16 DSGVO), Löschung (Art. 17 DSGVO), Einschränkung der Verarbeitung (Art. 18 DSGVO), Datenübertragbarkeit (Art. 20 DSGVO) sowie Widerspruch gegen die Verarbeitung (Art. 21 DSGVO). Eine erteilte Einwilligung könnt ihr jederzeit widerrufen. Wendet euch dazu an <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>.</p>

  <h2>9. Beschwerderecht</h2>
  <p>Ihr habt das Recht, euch bei einer Datenschutz-Aufsichtsbehörde zu beschweren — insbesondere bei der Behörde, die für euren Wohnsitz oder für unseren Sitz zuständig ist.</p>

  <h2>10. SSL-Verschlüsselung</h2>
  <p>Diese Seite nutzt aus Sicherheitsgründen eine SSL-/TLS-Verschlüsselung. Eine verschlüsselte Verbindung erkennt ihr daran, dass die Adresszeile des Browsers von „http://“ auf „https://“ wechselt.</p>
</div>'''
    else:
        blocks = f'''
<p class="eyebrow">Legal</p>
<h1 class="page-title">{t["privacy_title"]}</h1>
<p class="legal-sub">{t["privacy_updated"]}</p>
<div class="legal-body">
  <h2>1. Controller</h2>
  <p>Bright Harmonics, Deniz Tiziana Eigen &amp; Antonio De Rosis, Stammannstrasse 32, 22303 Hamburg, Germany, email: <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>, phone: <a href="tel:{SITE["phone_href"]}">{SITE["phone"]}</a>.</p>

  <h2>2. Principles</h2>
  <p>We process personal data only to the extent necessary to provide a functional website and our content and services. This website sets no analytics or marketing cookies and embeds no social media plugins.</p>

  <h2>3. Hosting</h2>
  <p>This website is served via GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA (a Microsoft company). When you visit the site, GitHub processes technically necessary connection data (e.g. IP address, date and time of access, file requested, browser type, referrer) in server logs. The legal basis is our legitimate interest in secure and stable operation (Art. 6(1)(f) GDPR). GitHub is certified under the EU-US Data Privacy Framework; transfers are based on the European Commission’s standard contractual clauses.</p>

  <h2>4. Contact form</h2>
  <p>If you write to us via the contact form, the data you provide (name, email address, optional phone, occasion, date, place and message) is transmitted to us and stored to process your enquiry. For technical delivery we use the form service Web3Forms (web3forms.com); the details are routed through its servers and forwarded to us by email. The legal basis is Art. 6(1)(b) GDPR (pre-contractual measures) and Art. 6(1)(f) GDPR (legitimate interest in responding to enquiries). We delete the data once it is no longer required and no statutory retention obligations apply.</p>

  <h2>5. Contact by email and phone</h2>
  <p>If you contact us by email or phone, the data transmitted is stored to process the enquiry (Art. 6(1)(b) or (f) GDPR).</p>

  <h2>6. Fonts and media</h2>
  <p>Fonts, images and videos are served from our own server or by GitHub Pages. No connection is made to Google Fonts or comparable services.</p>

  <h2>7. Instagram</h2>
  <p>This website only contains links to our Instagram profile. When you click a link you are redirected to Instagram; from that point Meta’s privacy policy applies. No Instagram plugins are embedded.</p>

  <h2>8. Your rights</h2>
  <p>You have the right to information (Art. 15 GDPR), rectification (Art. 16 GDPR), erasure (Art. 17 GDPR), restriction of processing (Art. 18 GDPR), data portability (Art. 20 GDPR) and objection (Art. 21 GDPR). Consent given may be withdrawn at any time. Please contact <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>.</p>

  <h2>9. Right to complain</h2>
  <p>You have the right to lodge a complaint with a data protection supervisory authority — in particular the authority responsible for your place of residence or for our registered office.</p>

  <h2>10. SSL encryption</h2>
  <p>For security reasons this site uses SSL/TLS encryption. You can recognise an encrypted connection by the browser address bar changing from “http://” to “https://”.</p>
</div>'''
    body = '<section class="legal"><div class="wrap legal-wrap reveal">' + blocks + '</div></section>'
    return shell(lang, "privacy", media, body)


BUILDERS = {
    "home": page_home,
    "about": page_about,
    "services": page_services,
    "gallery": page_gallery,
    "contact": page_contact,
    "imprint": page_imprint,
    "privacy": page_privacy,
}
