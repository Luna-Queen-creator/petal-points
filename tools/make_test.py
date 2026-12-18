#!/usr/bin/env python3
"""Builds the test copy of Petal Points into a folder (normally test/ on the main branch).

The test copy is the app from the update branch with its own storage name, so it never reads or writes the
real app's data (except for the one-way "Copy my real data" button). It has no offline helper of its own,
a "Test copy" badge, and its own name when it's added to the home screen.

    python3 tools/make_test.py OUT_DIR [SOURCE_INDEX_HTML]
"""
import json, pathlib, sys

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'test')
src = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'index.html')
root = src.parent
html = src.read_text(encoding='utf-8')


def swap(old, new):
    global html
    if html.count(old) != 1:
        sys.exit(f'make_test: expected exactly one "{old}" in {src}, found {html.count(old)}')
    html = html.replace(old, new)


swap("const KEY = 'petal-points';", "const KEY = 'petal-points-test';")
swap('<title>Petal Points</title>', '<title>Petal Points test</title>\n<meta name="robots" content="noindex">')
swap('<link rel="apple-touch-icon" href="icon-192.png">', '<link rel="apple-touch-icon" href="../icon-192.png">')

man = json.loads((root / 'manifest.webmanifest').read_text(encoding='utf-8'))
man.update({'name': 'Petal Points test', 'short_name': 'PP test', 'id': './', 'start_url': './', 'scope': './'})
for icon in man.get('icons', []):
    icon['src'] = '../' + icon['src']

out.mkdir(parents=True, exist_ok=True)
(out / 'index.html').write_text(html, encoding='utf-8')
(out / 'manifest.webmanifest').write_text(json.dumps(man, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(f'make_test: wrote {out}/index.html and {out}/manifest.webmanifest')
