"""Validate and encode the public GitHub avatar without forwarding credentials."""

import base64
import hashlib
import io
import re
from urllib.parse import urlsplit
from urllib.request import Request, build_opener

from generators.analytics.header_sources import NoRedirect

LIMIT = 2_000_000
DENSITY = " .`:-=+*csS#%@"


def validated_url(url):
    parts = urlsplit(url)
    if (parts.scheme != "https" or parts.netloc != "avatars.githubusercontent.com"
            or not re.fullmatch(r"/u/[0-9]+", parts.path)):
        raise ValueError("avatar_url")
    return f"https://{parts.netloc}{parts.path}?s=320"


def download(url):
    source = validated_url(url)
    with build_opener(NoRedirect).open(Request(source, headers={"User-Agent": "profile-avatar"}), timeout=12) as response:
        if response.headers.get_content_type() not in {"image/png", "image/jpeg", "image/webp"}:
            raise ValueError("avatar_content_type")
        return response.read(LIMIT + 1)


def encode(raw, url):
    from PIL import Image, ImageOps

    if len(raw) > LIMIT:
        raise ValueError("avatar_size")
    with Image.open(io.BytesIO(raw)) as source:
        if source.format not in {"PNG", "JPEG", "WEBP"} or not all(1 <= n <= 2048 for n in source.size):
            raise ValueError("avatar_format_or_dimensions")
        image = ImageOps.exif_transpose(source).convert("RGB")
        image.thumbnail((160, 160), Image.Resampling.LANCZOS)
        pixels = ImageOps.autocontrast(image.convert("L").resize((57, 32), Image.Resampling.LANCZOS), cutoff=1)
        rows = ["".join(DENSITY[pixels.getpixel((x, y)) * (len(DENSITY) - 1) // 255]
                        for x in range(57)) for y in range(32)]
        blob = io.BytesIO()
        image.save(blob, format="JPEG", quality=83, optimize=True)
    return {"source": url, "sha256": hashlib.sha256(raw).hexdigest(),
            "image": base64.b64encode(blob.getvalue()).decode("ascii"), "rows": rows}


def refresh(url, previous, fetch=download):
    if not url:
        return previous
    try:
        raw = fetch(url)
        if previous and previous["sha256"] == hashlib.sha256(raw).hexdigest() and previous["source"] == url:
            return previous
        return encode(raw, url)
    except (OSError, ValueError, ImportError):
        print("GitHub avatar refresh unavailable; retained the cached image when present.")
        return previous
