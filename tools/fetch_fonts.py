"""Download the latin subsets of the site fonts and write a local @font-face stylesheet."""
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "static", "fonts")
UA = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    )
}
URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400"
    "&family=Jost:wght@300;400;500&display=swap"
)


def main() -> None:
    os.makedirs(FONT_DIR, exist_ok=True)
    css = urllib.request.urlopen(urllib.request.Request(URL, headers=UA)).read().decode()
    rules = []
    downloaded = 0

    for block in re.findall(r"@font-face\s*\{[^}]*\}", css):
        rng = re.search(r"unicode-range:\s*([^;]+);", block)
        if not rng or "U+0000-00FF" not in rng.group(1):
            continue

        family = re.search(r"font-family:\s*'([^']+)'", block).group(1)
        style = re.search(r"font-style:\s*(\w+)", block).group(1)
        weight = re.search(r"font-weight:\s*(\d+)", block).group(1)
        src = re.search(r"url\((https://[^)]+\.woff2)\)", block).group(1)

        slug = family.lower().replace(" ", "-")
        name = f"{slug}-{weight}{'-italic' if style == 'italic' else ''}.woff2"
        path = os.path.join(FONT_DIR, name)
        if not os.path.exists(path):
            urllib.request.urlretrieve(src, path)
            downloaded += 1

        rules.append(
            "@font-face{font-family:'%s';font-style:%s;font-weight:%s;"
            "font-display:swap;src:url('../fonts/%s') format('woff2');}"
            % (family, style, weight, name)
        )

    with open(os.path.join(FONT_DIR, "fonts.css"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(rules))

    print(f"fonts: {len(rules)} faces, {downloaded} newly downloaded")


if __name__ == "__main__":
    main()
