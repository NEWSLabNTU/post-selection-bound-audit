"""1 Small contents of the review folders on C: that are on no file of the task folder on D: (made-up sets left out), counted by myself.
2 The two F lines of fit_moved_01 and own.jsonl. 3 What the results of the review rounds say of the runs. 4 Path -> content: how many text-like files of the list have a manifest row.
Reads only."""
import json, os, re, stat, sys
from collections import defaultdict, Counter
sys.stdin = open(os.devnull)
import own3 as O                                              # builds the fresh D: list
S, L, R = O.S, O.L, O.R
def small(rel, notrx=r'\\(set|index|ledgers|inputs|converted|bound|private)\\'):
    base = S + '\\' + rel.replace('/', '\\'); seen = {}; n = 0
    for p, b in O.walk(base):
        q = p[len(L(S)):]
        if b == 0 or b > 5_000_000 or re.search(notrx, q) or q.endswith(('.npz', '.npy')): continue
        n += 1; h, d = O.on_d(p, b)
        if d is None: seen[h] = b
    print('%-34s small files %6d, contents not on D: %5d %.2f MB' % (rel, n, len(seen), sum(seen.values()) / 1e6), flush=True)
print('--- 1')
for x in ('w/review26/c_break/runs', 'w/review26/stops_refute/runs', 'w/review41h', 'w/review41e', 'w/review41g', 'w/review41/one_shot', 'w/review41/evidence', 'w/review26/rel'): small(x)
print('--- 2')
B = S + r'\w\review26\c_break\runs'
print(open(L(B + r'\again_watch_01\own.jsonl'), encoding='utf-8').read())
for l in open(L(B + r'\fit_moved_01\root\admin\STORE_20261006.jsonl'), encoding='utf-8'):
    if '"F"' in l or '/F"' in l: print(l.strip()[:300])
F = R + r'\from_c_1224'
print('--- 3')
for w in ('wf_74d18f85-26c', 'wf_f773d08d-f0e', 'wf_e8b425a8-030', 'wf_8b830df0-82f'):
    p = F + '\\session\\workflows\\' + w + '.json'
    if not os.path.exists(L(p)): print(w, 'not there'); continue
    t = open(L(p), encoding='utf-8').read().replace('\\\\', '/')
    for m in sorted(set(re.findall(r'(?:review41[a-z]?/|review26/)[A-Za-z0-9_./-]+', t))): print(w, m[:140])
