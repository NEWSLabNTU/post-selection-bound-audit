"""Key structure of the AutoBot nuPlan held-out registered summary difficulty.json (research 11, 2026-12-26; PC only).
Second note 3c907ee3 section 2 item 1 names this file and o11_totals.json as the only two sources.  Prints key paths,
types, list lengths and short identifier strings; no number is printed.  Also prints the file's own note/description
strings in full (they say what the file holds).
usage: python -I -B heldout_keys_01.py <difficulty.json>"""
import hashlib
import json
import re
import sys

SAFE = re.compile(r'^[A-Za-z][A-Za-z0-9_|.:+\- ]*$')


def walk(x, path, acc, texts):
    e = acc.setdefault(path, {'kinds': set(), 'n': 0, 'lens': set(), 'strs': set()})
    if isinstance(x, dict):
        e['kinds'].add('dict'); e['n'] += 1; e['lens'].add(len(x))
        big = len(x) > 40
        for k, v in x.items():
            walk(v, path + ('.{*}' if big else '.' + str(k)), acc, texts)
    elif isinstance(x, list):
        e['kinds'].add('list'); e['n'] += 1; e['lens'].add(len(x))
        for v in x:
            walk(v, path + '[*]', acc, texts)
    elif isinstance(x, str):
        e['kinds'].add('str'); e['n'] += 1
        if len(x) > 60:
            texts.append((path, x))
        elif SAFE.match(x) and len(e['strs']) < 12:
            e['strs'].add(x)
    else:
        e['kinds'].add(type(x).__name__); e['n'] += 1


def main(p):
    b = open(p, 'rb').read()
    print('FILE', p, len(b), hashlib.sha256(b).hexdigest())
    acc, texts = {}, []
    walk(json.loads(b), '$', acc, texts)
    for k in sorted(acc):
        e = acc[k]
        ln = (' len %d..%d' % (min(e['lens']), max(e['lens']))) if e['lens'] else ''
        s = (' strs ' + ','.join(sorted(e['strs']))) if e['strs'] else ''
        print('K %s %s n=%d%s%s' % (k, '/'.join(sorted(e['kinds'])), e['n'], ln, s))
    for path, t in texts[:20]:
        print('TEXT', path, t[:1500])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
