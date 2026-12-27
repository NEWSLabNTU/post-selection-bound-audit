"""For every run folder that a review result cites: which saved output on D: (not the reports themselves) names it; and which 8-digit digests that review_stops.md states stand in a saved output."""
import os, re
from pathlib import Path
import common_lost as K
F = Path(K.R) / 'from_c_1224/scratch'
txt = {}
for a, _, fs in os.walk(F):
    for x in fs:
        if x.endswith(('.txt', '.log', '.out')) : txt[os.path.join(a, x)[len(str(F)) + 1:]] = open(K.L(os.path.join(a, x)), 'rb').read().decode('utf-8', 'replace')
print('saved outputs', len(txt))
cited = [l.split('\t')[0] for l in (K.H / 'named_folders.txt').read_text('utf-8').split('\n') if l and 'wf_' in l]
cited += ['w/review26/c_break/runs/again_watch_01']
for f in sorted(set(cited)):
    if not re.search(r'/runs/[^/]+$|rel/(copy_retry|site_01)$', f): continue
    top = '\\'.join(f.split('/')[:2])
    n = f.split('/')[-1]
    print('%-55s' % f, [p[len(top) + 1:] for p, t in txt.items() if p.startswith(top) and re.search(re.escape(n) + r'(?!\d)', t)][:5], '| stem', [p[len(top) + 1:] for p, t in txt.items() if p.startswith(top) and re.search(re.escape(n.rsplit('_', 1)[0]), t)][:3])
s = (F / 'w/review26/review_stops.md').read_text('utf-8')
for h in sorted(set(re.findall(r'(?<![0-9a-f])(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{8,16}(?![0-9a-f])', s))): print(h, [p for p, t in txt.items() if h in t][:3])
