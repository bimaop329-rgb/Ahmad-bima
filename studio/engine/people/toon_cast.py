#!/usr/bin/env python3
"""A cartoon person (people.json: look.toon) needs only the skeleton of an older cast file, no mesh.  python3 toon_cast.py OLD NEW"""
import gzip, json, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__)); old, new = sys.argv[1:3]
b = gzip.open(f'{HERE}/cast/{old}.bin.gz').read(); n = struct.unpack('<I', b[:4])[0]; H = json.loads(b[4:4 + n]); H['parts'] = []; H['name'] = new; H['spec'] = json.load(open(HERE + '/people.json'))[new]
j = json.dumps(H, separators=(',', ':')).encode(); j += b' ' * (-(len(j)) % 4); open(f'{HERE}/cast/{new}.bin.gz', 'wb').write(gzip.compress(struct.pack('<I', len(j)) + j, 9, mtime=0)); print(new, len(H['bones']), 'bones')
