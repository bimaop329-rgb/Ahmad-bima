#!/usr/bin/env python3
"""relook.py CHAR_NEW CHAR_OLD: a new version of a person with the same body: takes the finished file of CHAR_OLD and gives it the `look` that people.json has for CHAR_NEW. No downloads needed."""
import sys, json, gzip, struct, os
new, old = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); b = gzip.open(f'{H}/cast/{old}.bin.gz').read(); n = struct.unpack('<I', b[:4])[0]; h = json.loads(b[4:4 + n]); h['name'] = new; look = json.load(open(H + '/people.json'))[new]['look']
def put(d):
    for k, v in d.items():
        if k == 'look': d[k] = look
        elif isinstance(v, dict): put(v)
put(h); j = json.dumps(h, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); open(f'{H}/cast/{new}.bin.gz', 'wb').write(gzip.compress(struct.pack('<I', len(j)) + j + b[4 + n:], mtime=0)); print(new, look)
