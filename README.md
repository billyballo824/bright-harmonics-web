# Bright Harmonics — website

Static marketing site for the acoustic duo **Bright Harmonics**
(Tiziana Eigen & Antonio De Rosis), Hamburg.

Live: <https://brightharmonics.com> · Instagram: [@bright_harmonics](https://www.instagram.com/bright_harmonics/)

---

## What this is

A hand-built static site: no framework, no database, no cookies, no external
requests. Pages are generated from a Python content file, media is compressed
at build time, and the result in `dist/` is deployed as-is.

- German is the default language, English lives under `/en/`.
- 5 content pages + imprint + privacy policy.
- Gallery with lightbox and filters, self-hosted video/audio players.
- Contact form handled by Netlify Forms (no backend).

## Requirements

- Python 3.12+
- `pip install pillow imageio-ffmpeg` (ffmpeg is used for video/audio only)

Fonts are already downloaded into `static/fonts/`. The script in
`tools/fetch_fonts.py` can refresh them.

## Build

```bash
python build.py          # full build (images, video, audio, HTML)
python build.py --fast   # HTML only, reuses cached media
```

Output goes to `dist/`. Every asset is cached by modification time, so repeat
builds are fast.

Local preview:

```bash
cd dist
python -m http.server 8080
# http://localhost:8080
```

## Editing content

Almost everything lives in `web/content.py`:

| Section | What it controls |
| --- | --- |
| `SITE` | email, Instagram, base URL |
| `NAV`, `LEGAL_LINKS` | navigation |
| `IMAGES`, `VIDEOS`, `AUDIO` | source files on disk + alt text |
| `COPY["de"]`, `COPY["en"]` | all page copy, meta titles/descriptions |

Adding a photo: append an entry to `IMAGES` and reference its `slug` from a page
template. Adding a section: `COPY[lang]` + the matching builder in
`web/render.py`.

## Structure

```
build.py             orchestrator
web/content.py       copy + media manifest  ← main editing surface
web/render.py        HTML shell, components, page builders
web/media.py         image / video / audio pipeline
static/css/style.css design system
static/js/main.js    nav, lightbox, audio player, form
static/fonts/        self-hosted Cormorant Garamond + Jost
dist/                generated site (committed for zero-config deploys)
```

## Deployment

Netlify, publishing `dist/` with no build command (`netlify.toml` included).
The domain stays on Namecheap BasicDNS so the existing
`management@brightharmonics.com` mailbox keeps working — only the apex `A`
record and the `www` `CNAME` point at Netlify.

## Legal

`/impressum/` and `/datenschutz/` contain placeholder fields (highlighted in the
page source with `class="todo"`) that must be filled in before launch.
The privacy text is a template, not legal advice.
