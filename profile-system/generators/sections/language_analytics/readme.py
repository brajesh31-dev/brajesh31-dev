"""E09 controlled README migration and rendering."""
import re
from html import escape

AFTER = b"<!-- PROFILE-SYSTEM:CODING-ACTIVITY-E08:END -->"
START = b"<!-- PROFILE-SYSTEM:LANGUAGE-ANALYTICS-E09:START -->"
END = b"<!-- PROFILE-SYSTEM:LANGUAGE-ANALYTICS-E09:END -->"
HEADING = "## 💻 Programming Language Analytics"
FOLDER = "generated/language-analytics"
DOC = "documentation/seo/language-analytics.md"
KEYS = ("language-spectrum", "repository-distribution", "language-timeline", "activity-radar",
        "latest-projects-matrix", "language-territory", "divider")

def remove_once(text, pattern, required):
    matches = list(re.finditer(pattern, text, re.M | re.S))
    if not matches:
        return text
    if len(matches) != 1 or any(x not in matches[0].group() for x in required):
        raise ValueError("Unexpected or duplicated legacy E09 presentation")
    m = matches[0]
    return text[:m.start()] + text[m.end():]

def remove_legacy(document):
    if document.count(AFTER) != 1:
        raise ValueError("Expected unique E08 closing marker")
    prefix, tail = document.split(AFTER, 1)
    # Only remove narrowly identified legacy presentations in the deferred suffix.
    tail = remove_once(tail, rb"^### [^\r\n]*Programming Language Analytics & Activity Radar\r?\n\r?\n<table width=\"100%\">.*?</table>\r?\n\r?\n<p><em>Repository language distribution and existing technology sections are the source of truth; the radar is a focus map, not a proficiency assessment\.</em></p>\r?\n\r?\n",
                       (b'assets/language-timeline.svg', b'assets/activity-radar.svg'))
    tail = remove_once(tail, rb"^### [^\r\n]*Language Statistics\r?\n\r?\n<table width=\"100%\">.*?</table>\r?\n\r?\n",
                       (b'api/top-langs/', b'cards/repos-per-language'))
    if tail.count(b'assets/pixel-world.svg') == 2:
        tail = remove_once(tail, rb'^<p align="center">\r?\n  <a href="https://brajesh31-dev\.github\.io/brajesh31-dev/#world">\r?\n    <img src="\./assets/pixel-world\.svg"[^>\r\n]*/>\r?\n  </a>\r?\n</p>\r?\n\r?\n',
                           (b'assets/pixel-world.svg',))
    tail = re.sub(rb'^!\[\]\(https://github-readme-stats\.vercel\.app/api/top-langs/\?username=brajesh31-dev&theme=radical[^)\r\n]*\)\r?\n', b'', tail, flags=re.M)
    cleaned = prefix + AFTER + tail
    for item in (b"Developer DNA", b"assets/developer-dna.svg", b"assets/github-network.svg",
                 b"assets/developer-activity-timeline.svg", b"assets/language-timeline.svg", b"assets/activity-radar.svg",
                 b"api/top-langs/", b"cards/repos-per-language"):
        if item in cleaned:
            raise ValueError("Unrecognized legacy presentation; inspect before removing: " + item.decode())
    return cleaned

def outside_block(document):
    if any(document.count(x) != 1 for x in (AFTER, START, END)):
        raise ValueError("Expected unique E08 and E09 markers")
    prefix, rest = document.split(START, 1)
    _, suffix = rest.split(END, 1)
    _, gap = prefix.split(AFTER, 1)
    if gap not in (b"\n\n", b"\r\n\r\n"):
        raise ValueError("E09 must immediately follow E08")
    return prefix[:-len(gap)] + suffix

def replace(document, section):
    clean = outside_block(document) if START in document or END in document else remove_legacy(document)
    before, after = clean.split(AFTER, 1)
    eol = b"\r\n" if after.startswith(b"\r\n") else b"\n"
    block = section.strip().encode().replace(b"\n", eol)
    result = before+AFTER+eol*2+START+eol*2+block+eol*2+END+after
    if outside_block(result) != clean or result.count(HEADING.encode()) != 1:
        raise ValueError("E09 migration changed unrelated content")
    return result

def picture(key, alt, width=100):
    p = f"./profile-system/{FOLDER}/{key}"
    art = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{p}/dark/visual.svg">'
           f'<source media="(prefers-color-scheme: light)" srcset="{p}/light/visual.svg">'
           f'<img src="{p}/dark/visual.svg" width="{width}%" alt="{escape(alt, quote=True)}"></picture>')
    return art if key == "divider" else f'<a href="./profile-system/{DOC}#{key}">{art}</a>'

ORIGINAL_LANGUAGE_CARDS=(
    ("https://github-readme-stats.vercel.app/api/top-langs/?username=brajesh31-dev&layout=compact&theme=github_dark&hide_border=true&title_color=00C7FF&text_color=C9D1D9&bg_color=0D1117&cache_seconds=21600","Brajesh Kumar Top Languages"),
    ("https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=brajesh31-dev&theme=github_dark","Repository Language Distribution for brajesh31-dev"),
)
def original(i):
    url,alt=ORIGINAL_LANGUAGE_CARDS[i]
    return f'<a href="https://github.com/brajesh31-dev?tab=repositories"><img src="{escape(url,quote=True)}" width="50%" alt="{escape(alt,quote=True)}"></a>'

def render(descriptions):
    # Avoid GitHub's content-sized HTML tables. Adjacent images are inline
    # and the percentage is relative to the full paragraph, not a table cell.
    # No whitespace between pictures, so the pair occupies exactly 100%.
    def pair(a, b):
        return '<p align="center">' + picture(a, descriptions.get(a, ""), 50) + picture(b, descriptions.get(b, ""), 50) + '</p>'
    return "\n\n".join((HEADING, pair(KEYS[0], KEYS[1]), '<p align="center">'+original(0)+original(1)+'</p>', pair(KEYS[2], KEYS[3]),
                         *(f'<p align="center">{picture(k, descriptions.get(k, ""))}</p>' for k in KEYS[4:]))) + "\n"
