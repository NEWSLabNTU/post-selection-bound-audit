import sys
V = sys.argv[1]
def swap(t, *pairs):
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    return t
h = open(V + '/rehearsal/hostile47.py', encoding='utf-8').read()
h = swap(h, ('"""The whole read on 60 made-up windows', '"""Supersedes hostile47.py (kept): a stop whose fault is the word none is printed too. Nothing else changed.\nThe whole read on 60 made-up windows'),
         ('Usage: hostile47.py', 'Usage: hostile48.py'),
         ("    holds = [(q['seed'], q['state'], q.get('fault', {}).get('kind'), (q.get('fault', {}).get('where') or [['', 0, '']])[-3:]) for q in map(J, sorted(a.glob('HOLD_*')))]\n",
          "    of = lambda q: q['fault'] if isinstance(q.get('fault'), dict) else dict(kind=q.get('fault'))\n    holds = [(q['seed'], q['state'], of(q).get('kind'), (of(q).get('where') or [['', 0, '']])[-3:]) for q in map(J, sorted(a.glob('HOLD_*')))]\n"))
open(V + '/rehearsal/hostile48.py', 'w', encoding='utf-8', newline='\n').write(h)
m = open(V + '/rehearsal/many47.py', encoding='utf-8').read()
m = swap(m, ('"""Would anything between', '"""Supersedes many47.py (kept): the joint part also names the ratios of item 12a that have no value although more than four windows were used, because\ncheck_records42.py line 441 refuses them. Nothing else changed.\nWould anything between'),
         ('Usage: many47.py', 'Usage: many48.py'),
         ("        gain = result.internal['gain24']\n        return dict(", "        gain = result.internal['gain24']\n        none = [['|'.join(k), s] for k, v in result.internal['ratio'].items() for s, x in v['per'].items() if x['used'] > 4 and x['point'] is None]\n        return dict(ratio_without_value=none, "))
open(V + '/rehearsal/many48.py', 'w', encoding='utf-8', newline='\n').write(m)
