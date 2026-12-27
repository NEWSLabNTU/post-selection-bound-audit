"""Lays out what many48.py printed: per seed the counts of identical stored forecasts, per truth whether every seed went through, the largest distance of
the two fits, the smallest margins, the joint. Usage: read_many.py <text file> [<text file> ...]. Prints words, counts, distances and margins."""
import json
import re
import sys
from collections import defaultdict
led, truth, joint, last = {}, defaultdict(dict), {}, []
for f in sys.argv[1:]:
    for x in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'\s*\d+ s (ledger|truth|joint) (.*?)\s*(\{.*\})\s*$', x)
        if not m:
            if re.match(r'truths \d+|NOT THROUGH', x):
                last.append(x.strip())
            continue
        k, name, d = m[1], m[2].split(), json.loads(m[3])
        if k == 'ledger':
            led[name[0]] = d
        elif k == 'truth':
            truth[name[1]][name[0]] = d
        else:
            joint[name[0]] = d
for s, d in sorted(led.items()):
    print('LEDGER', s, json.dumps({k: v for k, v in d.items() if k not in ('projection_inequalities',)}, sort_keys=True))
    print('   projection', json.dumps(d['projection_inequalities'], sort_keys=True))
worst, low, unequal = 0., defaultdict(lambda: 1e99), []
for t, by in truth.items():
    for s, d in sorted(by.items()):
        if not d.get('through') or d.get('unequal'):
            unequal.append((t, s, {k: v for k, v in d.items() if k != 'near'}))
        a = {k: v for k, v in d.get('apart_mm', {}).items() if v is not None}
        worst = max([worst, *a.values()])
        for k, v in d.get('near', {}).items():
            if k.endswith('gap') and v is not None:
                low[k] = min(low[k], v)
        print('%-14s %s through %s | two fits apart %.1e mm | %s | best not alone %s | s %s MB %s' % (t, s, d.get('through'), max(a.values(), default=float('nan')),
              ' '.join('%s %s' % (k, ('%.2g' % v) if isinstance(v, float) else v) for k, v in d.get('near', {}).items()), d.get('windows_best_replacement_not_alone'), d.get('seconds'), d.get('peak_mb')))
print('truths', len(truth), 'seeds', sum(map(len, truth.values())), 'largest distance of the two fits %.2e mm' % worst, 'smallest', dict(low))
print('not through or unequal', unequal)
for t, d in joint.items():
    print('joint', t, json.dumps(d))
print(last)
