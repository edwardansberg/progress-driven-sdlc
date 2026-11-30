"""One-off local Markdown link and fragment check for this workstream; no network.

Usage: python check-links.py <repository root>
Checks relative and root-relative ("/docs/...") links in every tracked-style
Markdown file under the root, outside fenced code. Adapted from the checker in
the 2026-11-07 autonomous-workflow workstream, with root-relative support.
"""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

root = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
files = [root / 'AGENTS.md', root / 'README.md', *sorted((root / 'docs').rglob('*.md'))]
errors = []
checked = 0


def prose(path):
    text = path.read_text(encoding='utf-8-sig')
    return re.sub(r'^(`{3,}|~{3,})[^\n]*\n.*?^\1\s*$', '', text, flags=re.M | re.S)


def anchors(path):
    text = prose(path)
    found = set(re.findall(r'<a\s+id=["\']([^"\']+)', text))
    counts = {}
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', text, re.M):
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        suffix = counts.get(slug, 0)
        counts[slug] = suffix + 1
        found.add(f'{slug}-{suffix}' if suffix else slug)
    return found


for source in files:
    text = prose(source)
    for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)', text):
        target = target.split(' "', 1)[0].strip('<>')
        url = urlsplit(target)
        if url.scheme or url.netloc:
            continue
        path = unquote(url.path)
        if not path:
            dest = source
        elif path.startswith('/'):
            dest = (root / path.lstrip('/')).resolve()
        else:
            dest = (source.parent / path).resolve()
        checked += 1
        name = source.relative_to(root).as_posix()
        if not dest.is_relative_to(root) or not dest.exists():
            errors.append(f'{name}: missing or escaping target {target}')
        elif url.fragment and dest.suffix == '.md' and unquote(url.fragment) not in anchors(dest):
            errors.append(f'{name}: missing anchor {target}')

print(f'{len(files)} Markdown files; {checked} local links and fragments; {len(errors)} errors')
for error in errors:
    print(error)
sys.exit(bool(errors))
