"""Check tracked relative Markdown link destinations without fetching external URLs."""
import json
import posixpath
import re
import subprocess
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]
LINK = re.compile(r'\[[^\]\n]*\]\(\s*(<[^>\n]+>|(?:\\.|[^()\s]|\([^()\n]*\))+)(?:\s+[^\n]*)?\)')
FENCE = re.compile(r'^\s{0,3}(\x60{3,}|~{3,})')
INLINE_CODE = re.compile(r'(\x60+).*?\1')


def links(document):
    fence = None
    for number, line in enumerate(document.splitlines(), 1):
        marker = FENCE.match(line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence:
            continue
        for match in LINK.finditer(INLINE_CODE.sub('', line)):
            yield number, match.group(1).strip('<>')


def target_path(source, destination):
    if destination.startswith(('#', '//')):
        return None
    try:
        url = urlsplit(destination)
    except ValueError:
        return None
    if url.scheme or url.netloc or not url.path:
        return None
    # Absolute web-root paths are not repository-relative paths.
    if url.path.startswith('/'):
        return None
    path = unquote(url.path).replace(r'\(', '(').replace(r'\)', ')')
    return posixpath.normpath(posixpath.join(posixpath.dirname(source), path))


def main():
    tracked = set(subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8').split('\0')) - {''}
    directories = {str(parent) for name in tracked for parent in PurePosixPath(name).parents}
    docs = sorted(name for name in tracked if name.endswith('.md') and (
        name.startswith(('docs/', 'profile-system/documentation/')) or '/' not in name))
    missing, checked = [], 0
    for source in docs:
        for line, destination in links((ROOT / source).read_text(encoding='utf-8')):
            resolved = target_path(source, destination)
            if resolved is None:
                continue
            checked += 1
            if resolved not in tracked and resolved not in directories:
                missing.append({'file': source, 'line': line, 'target': destination, 'resolved': resolved})
    print(json.dumps({'documents': len(docs), 'relative_links': checked, 'missing': missing,
                      'scope': 'Inline Markdown links and images outside fenced/inline code; tracked paths only, not fragments or external availability.'}, indent=2))
    if missing:
        raise SystemExit('Unresolved documentation paths')


if __name__ == '__main__':
    main()
