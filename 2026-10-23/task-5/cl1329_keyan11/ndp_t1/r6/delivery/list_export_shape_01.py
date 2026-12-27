"""List the key structure of an NDPX/NDPXP export file, no values (research 11, 2026-12-25).
Prints each dict path down to a depth limit with the type and, for dicts and lists, the size; collapses the three seed
keys and the pair keys into one line each when their sub-structures are identical; strings that are keys of the
structure are printed, leaf values are not.  For the report's "where is X" sentences.
usage: python -I -B list_export_shape_01.py <export file> <prefix> <max depth>"""
import json
import re
import sys
from pathlib import Path

path, prefix, depth = Path(sys.argv[1]), sys.argv[2] + ' ', int(sys.argv[3])
text = path.read_bytes().decode('utf-8').rstrip('\n')
assert text.startswith(prefix)
d = json.loads(text[len(prefix):])
SEED = re.compile(r'^2026100[678]$')
PAIR = re.compile(r'^2026100[678]-2026100[678]$')


def shape(x, k):
    if isinstance(x, dict):
        if k <= 0:
            return 'dict(%d)' % len(x)
        out = {}
        for key, v in x.items():
            out[key] = shape(v, k - 1)
        return out
    if isinstance(x, list):
        return 'list(%d)' % len(x)
    return type(x).__name__


def show(s, pfx):
    if not isinstance(s, dict):
        print(pfx, s)
        return
    keys = list(s)
    groups = {}
    for key in keys:
        tag = 'SEED' if SEED.match(key) else 'PAIR' if PAIR.match(key) else None
        if tag:
            groups.setdefault(tag, []).append(key)
    done = set()
    for tag, ks in groups.items():
        first = json.dumps(s[ks[0]], sort_keys=True)
        if all(json.dumps(s[q], sort_keys=True) == first for q in ks):
            show(s[ks[0]], '%s/<%s x%d: %s>' % (pfx, tag, len(ks), ','.join(ks)))
            done.update(ks)
    for key in keys:
        if key not in done:
            show(s[key], '%s/%s' % (pfx, key))


show(shape(d, depth), '')
