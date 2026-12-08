"""Fail closed if a profile refresh breaks the integrated README layout.

External availability, branch-hosted resources and browser playback are separate
checks; this validator makes no claims about them.
"""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
ORDER = (
    "HEADER-E03", "ABOUT-E04", "ENGINEERING-E05", "FLAGSHIP-PROJECTS-E06",
    "PROJECT-UNIVERSE-E07", "CODING-ACTIVITY-E08", "LANGUAGE-ANALYTICS-E09",
    "GITHUB-INSIGHTS-E10", "CONTRIBUTION-UNIVERSE-E11",
    "ACHIEVEMENT-MILESTONES-E12", "TECHNICAL-EXPERTISE-E13",
    "ENGINEERING-JOURNAL-E14", "PUBLICATION-LIBRARY-E14.2",
    "RESEARCH-OBSERVATORY-E14.1", "HACKATHON-HALL-E14.3",
    "DEVELOPER-ODYSSEY-E15", "DEVELOPER-WORLD-E16",
    "DEVELOPER-PLAYGROUND-E17", "QUOTE-LOUNGE-E17.1",
    "VISITOR-GATEWAY-E18", "ENGINEERING-TOGETHER-E20",
)
BUTTON = "./assets/developer-world/universe-button.svg"
WEBSITE = "https://brajesh31-dev.github.io/brajesh31-dev/"


class Inventory(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.images = []
        self.references = []
        self.links = []
        self.anchor = None
        self.button_links = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.anchor = attrs.get("href")
            self.links.append(self.anchor)
        if tag == "img":
            src = attrs.get("src")
            if not src or "alt" not in attrs:
                self.errors.append("Image missing source or alt attribute")
            if src:
                self.images.append(src)
            if src == BUTTON:
                self.button_links.append(self.anchor)
        for key in ("src", "href"):
            if attrs.get(key):
                self.references.append(attrs[key])
        if attrs.get("srcset"):
            self.references.extend(candidate.strip().split()[0]
                                   for candidate in attrs["srcset"].split(",")
                                   if candidate.strip())

    def handle_endtag(self, tag):
        if tag == "a":
            self.anchor = None


def validate(document, root=ROOT):
    errors = []
    markers = re.findall(r"<!-- PROFILE-SYSTEM:([^>]+):(START|END) -->", document)
    if tuple(name for name, edge in markers if edge == "START") != ORDER:
        errors.append("Integrated section order or section inventory changed")
    stack = []
    for name, edge in markers:
        if edge == "START":
            stack.append(name)
        elif not stack or stack.pop() != name:
            errors.append(f"Mispaired section marker: {name}")
    if stack:
        errors.append("Unclosed section markers")
    for legacy in ("Developer Universe navigation", "Enter%20the%20Developer%20Universe",
                   "### What I Build"):
        if legacy in document:
            errors.append(f"Retired introduction content: {legacy}")
    inv = Inventory()
    inv.feed(document)
    errors.extend(inv.errors)
    duplicates = [src for src, count in Counter(inv.images).items() if count > 1]
    errors.extend(f"Duplicate image source: {src}" for src in duplicates)
    if inv.button_links != [WEBSITE]:
        errors.append("Expected exactly one local website button linking to the deployed site")
    for key in ("PUBLICATION-LIBRARY-E14.2", "RESEARCH-OBSERVATORY-E14.1"):
        start, end = (f"<!-- PROFILE-SYSTEM:{key}:{edge} -->" for edge in ("START", "END"))
        if document.count(start) == document.count(end) == 1:
            block = document.split(start, 1)[1].split(end, 1)[0]
            research = Inventory()
            research.feed(block)
            if research.links or re.search(r"\]\(https?://", block):
                errors.append(f"Research display contains a redirect: {key}")
    root = root.resolve()
    relative = []
    for ref in inv.references:
        parsed = urlsplit(ref)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        path = (root / unquote(parsed.path)).resolve()
        relative.append(path)
        if not path.is_relative_to(root) or not path.exists():
            errors.append(f"Invalid local reference: {ref}")
    if errors:
        raise ValueError("\n".join(errors))
    return {"images": len(inv.images), "relative_references": len(relative),
            "unique_local_paths": len(set(relative)), "sections": len(ORDER)}


if __name__ == "__main__":
    print("Verified integrated README:", validate((ROOT / "README.md").read_text(encoding="utf-8")))
