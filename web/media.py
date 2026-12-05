"""Build-time media pipeline: images -> WebP, video -> web H.264, audio -> mp3.

Everything is cached: a file is only re-encoded when its source is newer than
the output. Use ``python -m site.media images|video|audio`` to run one stage.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

from . import content

try:
    import imageio_ffmpeg

    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except Exception:  # pragma: no cover - only used for video/audio
    FFMPEG = None

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
IMG_OUT = os.path.join(DIST, "assets", "img")
VID_OUT = os.path.join(DIST, "assets", "video")
AUD_OUT = os.path.join(DIST, "assets", "audio")
META = os.path.join(DIST, "assets", "media.json")

WIDTHS = [480, 768, 1080, 1440, 1920, 2400]
QUALITY = 82

IVORY = (250, 247, 244)


def _newer(src: str, out: str) -> bool:
    return os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src)


def _ff(args: list[str]) -> None:
    if not FFMPEG:
        raise RuntimeError("ffmpeg is not available (pip install imageio-ffmpeg)")
    proc = subprocess.run(
        [FFMPEG, "-hide_banner", "-loglevel", "error", "-y", *args],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {proc.stderr.strip()[:500]}")


def _probe(path: str) -> dict:
    if not FFMPEG:
        raise RuntimeError("ffmpeg is not available")
    out = subprocess.run([FFMPEG, "-i", path], capture_output=True, text=True).stderr
    dur = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", out)
    seconds = (
        int(dur.group(1)) * 3600 + int(dur.group(2)) * 60 + float(dur.group(3))
        if dur
        else 0
    )
    vid = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", out)
    return {
        "duration": round(seconds, 1),
        "width": int(vid.group(1)) if vid else 0,
        "height": int(vid.group(2)) if vid else 0,
    }


# --------------------------------------------------------------------------- #
# Images
# --------------------------------------------------------------------------- #

def _process_image(entry: dict) -> dict:
    src = entry["src"]
    slug = entry["slug"]
    im = Image.open(src)
    im = im.convert("RGB")
    # Portrait shots are tall; cap at 1600 on the long edge to keep files sane.
    max_w = max(WIDTHS)
    widths = sorted({w for w in WIDTHS if w <= im.width} | {im.width})
    variants = []
    for w in widths:
        if w > im.width:
            continue
        out = os.path.join(IMG_OUT, f"{slug}-{w}.webp")
        h = round(im.height * w / im.width)
        if not _newer(src, out):
            resized = im.resize((w, h), Image.LANCZOS)
            resized.save(out, "WEBP", quality=QUALITY, method=6)
        variants.append({"w": w, "h": h})
    if not variants:
        w = im.width
        out = os.path.join(IMG_OUT, f"{slug}-{w}.webp")
        if not _newer(src, out):
            im.save(out, "WEBP", quality=QUALITY, method=6)
        variants.append({"w": w, "h": im.height})

    return {
        "slug": slug,
        "variants": variants,
        "w": im.width,
        "h": im.height,
        "cat": entry.get("cat", "live"),
        "alt": entry["alt"],
        "portrait": im.height > im.width,
    }


def process_images() -> dict:
    os.makedirs(IMG_OUT, exist_ok=True)
    result = {}
    for entry in content.IMAGES:
        result[entry["slug"]] = _process_image(entry)
    _favicons()
    _brand_logo()
    _og_image(result)
    return result


def _square_logo(size: int) -> Image.Image:
    src = os.path.join(content.IMG_D, "Logo-Bright_Harmonics_transp.png")
    logo = Image.open(src).convert("RGBA")
    logo = logo.crop(logo.split()[3].getbbox())
    canvas = Image.new("RGBA", (max(logo.size),) * 2, (0, 0, 0, 0))
    canvas.paste(logo, ((canvas.width - logo.width) // 2, (canvas.height - logo.height) // 2))
    return canvas.resize((size, size), Image.LANCZOS)


def _brand_logo() -> None:
    out = os.path.join(IMG_OUT, "brand-logo.webp")
    if os.path.exists(out):
        return
    mark = Image.open(os.path.join(content.IMG_D, "Logo-Bright_Harmonics_transp.png")).convert("RGBA")
    mark = mark.crop(mark.split()[3].getbbox())
    height = 520
    width = round(mark.width * height / mark.height)
    mark.resize((width, height), Image.LANCZOS).save(out, "WEBP", quality=92, method=6)


def _favicons() -> None:
    out = os.path.join(DIST, "assets", "favicon")
    os.makedirs(out, exist_ok=True)
    for size, name in [(32, "favicon-32.png"), (180, "apple-touch-icon.png"), (512, "icon-512.png")]:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            bg = Image.new("RGBA", (size, size), IVORY + (255,))
            mark = _square_logo(round(size * 0.82))
            bg.paste(mark, ((size - mark.width) // 2, (size - mark.height) // 2), mark)
            bg.convert("RGB").save(path, "PNG")


def _font(size: int, bold: bool = False):
    names = ["georgia.ttf"] if not bold else ["georgiab.ttf"]
    for n in names:
        p = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", n)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _og_image(images: dict) -> None:
    out = os.path.join(DIST, "assets", "og-image.jpg")
    if os.path.exists(out):
        return
    hero = Image.open(content.IMAGES[0]["src"]).convert("RGB")
    target = (1200, 630)
    scale = max(target[0] / hero.width, target[1] / hero.height)
    hero = hero.resize((round(hero.width * scale), round(hero.height * scale)), Image.LANCZOS)
    left = (hero.width - target[0]) // 2
    top = (hero.height - target[1]) // 2
    hero = hero.crop((left, top, left + target[0], top + target[1]))

    shade = Image.new("RGBA", target, (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    d.rectangle([0, 430, 1200, 630], fill=(20, 16, 14, 190))
    hero = Image.alpha_composite(hero.convert("RGBA"), shade)

    d = ImageDraw.Draw(hero)
    font = _font(46)
    d.text((64, 500), "BRIGHT HARMONICS", font=font, fill=(250, 247, 244))
    small = _font(22)
    d.text((66, 566), "LIVE MUSIC. DISTINCTIVE MOMENTS.", font=small, fill=(240, 192, 204))
    hero.convert("RGB").save(out, "JPEG", quality=86, optimize=True)


# --------------------------------------------------------------------------- #
# Video
# --------------------------------------------------------------------------- #

def process_videos() -> dict:
    os.makedirs(VID_OUT, exist_ok=True)
    result = {}
    for entry in content.VIDEOS:
        slug = entry["slug"]
        dst = os.path.join(VID_OUT, f"{slug}.mp4")
        poster = os.path.join(VID_OUT, f"{slug}.jpg")

        if entry.get("duration"):
            ss = ["-ss", str(entry["start"])]
            t = ["-t", str(entry["duration"])]
        else:
            ss, t = [], []

        src_info = _probe(entry["src"])
        portrait = src_info["height"] > src_info["width"]

        if not _newer(entry["src"], dst):
            args = [*ss, "-i", entry["src"], *t]
            if portrait:
                # Vertical clip: keep the whole frame, fill the 16:9 card with
                # a blurred, enlarged copy of itself instead of cropping faces.
                args += [
                    "-filter_complex",
                    "split=2[bg][fg];"
                    "[bg]scale=1280:720:force_original_aspect_ratio=increase,"
                    "crop=1280:720,gblur=sigma=30[bg2];"
                    "[fg]scale=-2:720[fg2];"
                    "[bg2][fg2]overlay=(W-w)/2:(H-h)/2,setsar=1[out]",
                    "-map", "[out]", "-map", "0:a:0?",
                ]
            else:
                args += ["-vf", "scale=-2:720"]
            args += [
                "-c:v", "libx264", "-preset", "medium", "-crf", "26",
                "-profile:v", "high", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-ac", "2",
                "-movflags", "+faststart",
                dst,
            ]
            _ff(args)
        if not _newer(entry["src"], poster):
            at = entry.get("poster_at", 3)
            _ff(["-ss", str(at), "-i", dst, "-frames:v", "1",
                 "-q:v", "3", poster])

        info = _probe(dst)
        result[slug] = {
            "slug": slug,
            "file": f"assets/video/{slug}.mp4",
            "poster": f"assets/video/{slug}.jpg",
            "width": info["width"] or 1280,
            "height": info["height"] or 720,
            "duration": info["duration"],
            "title": entry["title"],
            "meta": entry["meta"],
            "feature": entry.get("feature", False),
        }
    return result


# --------------------------------------------------------------------------- #
# Audio
# --------------------------------------------------------------------------- #

def process_audio() -> dict:
    os.makedirs(AUD_OUT, exist_ok=True)
    result = {}
    for entry in content.AUDIO:
        slug = entry["slug"]
        dst = os.path.join(AUD_OUT, f"{slug}.mp3")
        if not _newer(entry["src"], dst):
            if entry.get("encode"):
                _ff(["-i", entry["src"], "-c:a", "libmp3lame", "-b:a", entry["encode"], dst])
            else:
                with open(entry["src"], "rb") as src, open(dst, "wb") as out:
                    out.write(src.read())
        info = _probe(dst)
        result[slug] = {
            "slug": slug,
            "file": f"assets/audio/{slug}.mp3",
            "title": entry["title"],
            "meta": entry["meta"],
            "cover": entry["cover"],
            "duration": info["duration"],
        }
    return result


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #

def ensure_all(stages=("images", "video", "audio")) -> dict:
    os.makedirs(DIST, exist_ok=True)
    data = {}
    if os.path.exists(META):
        try:
            data = json.load(open(META, encoding="utf-8"))
        except Exception:
            data = {}

    if "images" in stages:
        data["images"] = process_images()
    if "video" in stages:
        data["videos"] = process_videos()
    if "audio" in stages:
        data["audio"] = process_audio()

    with open(META, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False)
    return data


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "images"
    stages = tuple(stage.split(","))
    out = ensure_all(stages)
    for k, v in out.items():
        print(f"{k}: {len(v)}")
