"""Build the static site into dist/.

Usage:
    python build.py            # images + video + audio + html
    python build.py --fast     # skip video/audio transcoding (reuse cache)
"""
from __future__ import annotations

import os
import shutil
import sys

from web import content, media, render

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")


def clean_pages() -> None:
    for entry in os.listdir(DIST):
        path = os.path.join(DIST, entry)
        if entry in {"assets", "static"}:
            continue
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def write(path: str, text: str) -> None:
    full = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def build_pages(media_data: dict) -> int:
    count = 0
    for page, builder in render.BUILDERS.items():
        for lang in ("de", "en"):
            path = render.PATHS[page][lang]
            html = builder(media_data, lang)
            if path == "/":
                write("index.html", html)
            else:
                write(os.path.join(path.strip("/"), "index.html"), html)
            count += 1
    return count


def build_sitemap() -> None:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for page in render.BUILDERS:
        for lang in ("de", "en"):
            loc = render.absolute(render.PATHS[page][lang])
            lines.append("  <url>")
            lines.append(f"    <loc>{loc}</loc>")
            for alt in ("de", "en"):
                href = render.absolute(render.PATHS[page][alt])
                lines.append(
                    f'    <xhtml:link rel="alternate" hreflang="{alt}" href="{href}"/>'
                )
            lines.append('    <xhtml:link rel="alternate" hreflang="x-default" '
                         f'href="{render.absolute(render.PATHS[page]["de"])}"/>')
            lines.append("  </url>")
    lines.append("</urlset>")
    write("sitemap.xml", "\n".join(lines))


def build_root_files() -> None:
    write(
        "robots.txt",
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n"
        % content.SITE["base_url"].rstrip("/"),
    )
    write(
        "site.webmanifest",
        """{
  "name": "Bright Harmonics",
  "short_name": "Bright Harmonics",
  "description": "Live Music. Distinctive Moments.",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#faf7f4",
  "theme_color": "#faf7f4",
  "icons": [
    { "src": "/assets/favicon/favicon-32.png", "sizes": "32x32", "type": "image/png" },
    { "src": "/assets/favicon/apple-touch-icon.png", "sizes": "180x180", "type": "image/png" },
    { "src": "/assets/favicon/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
""",
    )
    write(
        "_headers",
        """/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/static/*
  Cache-Control: public, max-age=31536000, immutable

/*.html
  Cache-Control: public, max-age=0, must-revalidate
""",
    )


def build_repo_files() -> None:
    """Files Netlify reads from the repository root, not the publish dir."""
    with open(os.path.join(ROOT, "netlify.toml"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(
            """[build]
  publish = "dist"

[[headers]]
  for = "/*"
  [headers.values]
    X-Frame-Options = "SAMEORIGIN"
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"
    Permissions-Policy = "geolocation=(), microphone=(), camera=()"

[[headers]]
  for = "/assets/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"

[[headers]]
  for = "/static/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"
"""
        )
    with open(os.path.join(ROOT, ".gitignore"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("__pycache__/\n*.pyc\n.DS_Store\nnode_modules/\n.venv/\n")


def copy_static() -> None:
    src = os.path.join(ROOT, "static")
    dst = os.path.join(DIST, "static")
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main() -> None:
    fast = "--fast" in sys.argv
    os.makedirs(DIST, exist_ok=True)

    stages = ("images",) if fast else ("images", "video", "audio")
    print("• media …")
    data = media.ensure_all(stages)

    if "videos" not in data or "audio" not in data:
        raise SystemExit(
            "dist/assets/media.json is missing video/audio data. "
            "Run without --fast once to generate it."
        )

    print("• pages …")
    clean_pages()
    count = build_pages(data)
    build_sitemap()
    build_root_files()
    build_repo_files()
    copy_static()

    total = sum(
        os.path.getsize(os.path.join(dirpath, f))
        for dirpath, _, files in os.walk(DIST)
        for f in files
    )
    print(f"• done: {count} pages, {total / 1048576:.1f} MB in dist/")


if __name__ == "__main__":
    main()
