"""CL1001 supplement 01, P9 item 3 (across seeds), EXPLORATORY: from the three per-seed SUMMARY.json files (06, 07, 08),
for swaps and deletions and for both aggregations (simple window mean, registered day-equal mean):
  ratio of the three-seed means  = mean_s(H'bar_s) / mean_s(Hbar_s)
  mean of the per-seed ratios    = mean_s(rho_s)            <- the main reading in the text (owner, 2026-12-07)
and the three-seed mean of Hbar - H'bar. Four aggregations per kind are reported.
usage: python -B placebo_combine.py OUT.json S06_SUMMARY SHA S07_SUMMARY SHA S08_SUMMARY SHA"""
import hashlib
import json
import math
import sys
from pathlib import Path

out = Path(sys.argv[1])
args = sys.argv[2:]
assert len(args) == 6 and not out.exists()
S = []
for path, sha in zip(args[0::2], args[1::2]):
    raw = Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == sha, 'summary digest differs: ' + path
    S.append(json.loads(raw))
assert [s['seed'] for s in S] == [20261006, 20261007, 20261008], 'seed set must be exactly 06, 07, 08 in order'


def m(v):
    return math.fsum(v) / len(v)


res = dict(mark='EXPLORATORY: Wayformer truth-placebo donor ratio, across seeds (CL1001 supplement 01)',
           inputs=[dict(seed=s['seed'], path=p, sha256=h) for s, p, h in zip(S, args[0::2], args[1::2])],
           main_reading='mean_of_seed_ratios')
for kind in ('swap', 'deletion'):
    r = {}
    for a in ('simple', 'day_equal'):
        h = [s[kind]['Hbar_' + a] for s in S]
        hp = [s[kind]['Hbar_prime_' + a] for s in S]
        rho = [s[kind]['rho_' + a] for s in S]
        r[a] = dict(per_seed_Hbar=h, per_seed_Hbar_prime=hp, per_seed_rho=rho,
                    ratio_of_three_seed_means=(m(hp) / m(h)) if None not in h + hp and m(h) else None,
                    mean_of_seed_ratios=m(rho) if None not in rho else None,
                    mean_difference=m([x - y for x, y in zip(h, hp)]) if None not in h + hp else None)
    res[kind] = r
with out.open('x', encoding='utf-8') as f:
    json.dump(res, f, indent=1, sort_keys=True)
print('COMBINED', out.name, hashlib.sha256(out.read_bytes()).hexdigest(), json.dumps(res, sort_keys=True))
