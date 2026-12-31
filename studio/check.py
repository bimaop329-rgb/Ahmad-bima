#!/usr/bin/env python3
"""Are the studio's records and files in step?   python3 studio/check.py"""
import csv, glob, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); E = []
A = list(csv.DictReader(open('studio/assets.csv'))); ids = [a['id'] for a in A]; read = lambda p: open(p, encoding='utf8').read()
E += [f'{i}: listed twice' for i in {i for i in ids if ids.count(i) > 1}]
for a in A:
    if None in a or None in a.values(): E.append(f"{a['id']}: wrong number of columns"); continue
    if a['status'] not in ('APPROVED', 'PROPOSED', 'PLANNED', 'REPLACED'): E.append(f"{a['id']}: unknown status {a['status']}")
    if a['status'] != 'PLANNED' and not os.path.isfile(a['file']): E.append(f"{a['id']}: file missing: {a['file'] or '(none)'}")
    E += [f"{a['id']}: needs {d}, which is not listed" for d in a['depends'].split(';') if d and d not in ids]
code = read('studio/engine/cast.js') + read('studio/engine/sets.js') + read('studio/engine/sets3.js') + read('studio/engine/station.js') + read('studio/engine/arena.js') + read('studio/engine/places.js') + read('studio/engine/hall.js') + ''.join(read(f) for f in glob.glob('studio/sets3d/*.py')) + read('studio/engine/people/people.json'); made = set(re.findall(r'\b(?:CHAR|ENV|PROP)_[A-Z0-9_]+_v\d\d[a-z]?\b', code))
E += [f'{i}: used in the engine but not in assets.csv' for i in made - set(ids)]
E += [f"{a['id']}: listed as made, but the engine does not have it" for a in A if a['type'] in ('character', 'environment') and a['status'] in ('APPROVED', 'PROPOSED') and a['id'] not in made]
docs = glob.glob('studio/**/*.md', recursive=True)
for d in docs:
    s = read(d)
    for p in re.findall(r'`((?:studio/)?(?:0\d_[A-Z_]+|engine|templates|videos)/[\w./-]+)`', s):
        if not any(os.path.exists(b + p) for b in ('', 'studio/')): E.append(f'{d}: points to a missing file: {p}')
log = read('studio/00_BIBLE/decisions.md'); known = set(re.findall(r'^\| ([DPSQ]-\d{3}) ', log, re.M))
for d in docs: E += [f'{d}: mentions {x}, not in decisions.md' for x in set(re.findall(r'\b[DPSQ]-\d{3}\b', read(d))) - known]
print('\n'.join(E) or f'OK: {len(A)} assets, {len(docs)} documents, {len(known)} decisions'); sys.exit(bool(E))
