"""Compare top-level keys of two release JSON files and print the statements of the second.
usage: python -I -B release_keys.py A.json B.json"""
import hashlib
import json
import sys


def load(path):
    raw = open(path, 'rb').read()
    return hashlib.sha256(raw).hexdigest(), json.loads(raw)


sa, a = load(sys.argv[1])
sb, b = load(sys.argv[2])
print('A', sa, sys.argv[1])
print('B', sb, sys.argv[2])
keys = sorted(set(a) | set(b))
changed = [k for k in keys if a.get(k, '<absent>') != b.get(k, '<absent>')]
print('CHANGED_KEYS', changed)
for k in changed:
    if k != 'statements':
        print('  ', k, 'A=', json.dumps(a.get(k), ensure_ascii=False)[:300], '| B=', json.dumps(b.get(k), ensure_ascii=False)[:300])
print('SHARES_EQUAL', a.get('shares') == b.get('shares'), 'n', len(b.get('shares') or []))
for i, s in enumerate(b.get('statements') or [], 1):
    print('STATEMENT', i, s)
