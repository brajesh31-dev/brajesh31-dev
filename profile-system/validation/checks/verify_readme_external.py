"""Bounded, read-only availability probe of the README's public web references.

A successful HTTP response is not proof of image correctness or future availability.
Third-party errors are reported, not hidden or automatically deleted.
"""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import json
import os
import re

from validate_readme_integration import Inventory, ROOT

def check(item):
    url, image = item
    try:
        req = Request(url, headers={"User-Agent": "Profile-README-Verification/1.0",
                                    "Accept": "image/*,*/*;q=0.8" if image else "*/*"})
        with urlopen(req, timeout=12) as response:
            content_type = response.headers.get_content_type()
            prefix = response.read(4096)
            image_ok = not image or content_type.startswith("image/") or (
                content_type == "application/octet-stream" and (
                    prefix.startswith((b"GIF87a", b"GIF89a", b"\x89PNG", b"\xff\xd8\xff")) or b"<svg" in prefix))
            return {"url": url, "image": image, "http": response.status,
                    "content_type": content_type, "result": "ok" if image_ok else "unexpected-image-content"}
    except HTTPError as error:
        return {"url": url, "image": image, "http": error.code, "result": "http-error"}
    except Exception as error:
        return {"url": url, "image": image, "result": "network-error", "detail": str(error)[:180]}

def main():
    doc = (ROOT / "README.md").read_text(encoding="utf-8")
    inv = Inventory()
    inv.feed(doc)
    urls = set(inv.references)
    # Include ordinary Markdown link/image destinations in addition to HTML.
    urls.update(unescape(x) for x in re.findall(r"\]\((https?://[^\s)]+)\)", doc))
    image_urls = set(inv.images)
    candidates = sorted((u, u in image_urls) for u in urls if urlsplit(u).scheme in ("http", "https"))
    # A deliberately bounded public probe; no credentials or repository tokens are attached.
    with ThreadPoolExecutor(max_workers=12) as pool:
        results = list(pool.map(check, candidates))
    summary = Counter(x["result"] for x in results)
    report = {"scope": "One bounded GET per unique HTTP(S) reference; transient and protected services may fail.",
              "total": len(results), "summary": dict(summary), "results": results}
    directory = Path(os.environ.get("RUNNER_TEMP", str(ROOT))) / "profile-browser-evidence"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "external-links.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"total": len(results), "summary": dict(summary),
                      "findings": [x for x in results if x["result"] != "ok"]}, indent=2))

if __name__ == "__main__":
    main()
