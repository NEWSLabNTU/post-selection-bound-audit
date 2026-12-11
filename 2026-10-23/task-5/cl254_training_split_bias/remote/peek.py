"""peek.py FILE [DEPTH]: prints the key tree of a JSON file to a given depth (leaf values shortened)."""
import json
import sys


def walk(o, d, depth, pre=''):
    if isinstance(o, dict):
        ks = list(o)
        for k in ks[:14]:
            v = o[k]
            if isinstance(v, dict) and d < depth:
                print('%s%s/' % (pre, k)); walk(v, d + 1, depth, pre + '  ')
            else:
                s = json.dumps(v)
                print('%s%s: %s' % (pre, k, s[:150]))
        if len(ks) > 14:
            print('%s... (%d keys) %s' % (pre, len(ks), ks[14:40]))


walk(json.load(open(sys.argv[1], encoding='utf-8')), 0, int(sys.argv[2]) if len(sys.argv) > 2 else 3)
