#!/usr/bin/env python3
"""Checks that every relative link in this repository's Markdown and pages leads to a file.

    python3 tool/links.py

A link into uplink/website is left alone: that is a clone of the website's own repository, which not every checkout has.
"""
import os
import re
import subprocess
import sys

missing = []
for path in subprocess.check_output(['git', 'ls-files', '*.md', '*.html', '*.css'], text=True).split():
    text = open(path, encoding='utf-8').read()
    for link in re.findall(r'''\]\(([^)\s]+)\)|(?:href|src)="([^"]+)"|url\(['"]?([^)'"]+)''', text):
        link = next(filter(None, link)).split('#')[0]
        if not link or re.match(r'[a-z]+:', link) or '$' in link:
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(path), link))
        if target.startswith(('uplink/website/', 'uplink/packages/')):
            continue
        if not os.path.exists(target):
            missing.append(f'{path}: {link}')
print('\n'.join(missing) or 'ok every link leads to a file')
sys.exit(bool(missing))
