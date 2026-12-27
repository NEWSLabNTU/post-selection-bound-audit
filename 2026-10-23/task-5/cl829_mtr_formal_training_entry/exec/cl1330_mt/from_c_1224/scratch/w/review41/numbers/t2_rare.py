"""Rare windows of the generated set under the other constant-velocity rule, through parent41.py; first a count of what the set holds.
Usage: t2_rare.py <windows> <cv rule>"""
import hashlib, json, sys, time
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import numpy as np
import generated41, issue41, run41, ledger41
from fit29 import native
n, rule = int(sys.argv[1]), sys.argv[2]
base = HERE / ('rare_%d' % n)
base.mkdir(exist_ok=True)
if not (base / 'set' / 'index').exists():
    g = generated41.Generated(base / 'set', n=n)
    for s in ('shared', *generated41.SEEDS):
        g.prepare(s)
g = generated41.Generated(base / 'set', n=n)
parts = g.entries()
src = ledger41.Source(g, parts['inputs'], parts['ledgers'], parts['counts'], rule)
src.roster(); src.histories(); src.open(20261006)
c = dict(no_neighbour=0, no_candidate=0, over_32=0, exactly_32=0, one_candidate=0, ego_19_missing=0, ego_only_20=0, neighbour_not_current=0, candidate_not_current=0,
         last_slot_not_current=0, all_candidates_not_current=0, neighbour_one_frame=0, neighbour_one_frame_not_20=0, tie_any=0, tie_S0=0, rules_differ=src.cv_rules_differ, cv_none=sum(x is None for x in src.cv))
for i, (m, raw, *_) in enumerate(src.formal(20261006, order=False)):
    h, seen = src.history[i]
    k, L = sum(x is not None for x in m.slots) - 1, len(m.outs)
    ctx, out = m.stage['context'], m.stage['outside']
    p = raw['probs'] if 'probs' in raw else raw['probability']
    tie = (p == p.max(1, keepdims=True)).sum(1) > 1
    one = seen[1:k + 1].sum(1) == 1
    for name, v in dict(no_neighbour=k == 0, no_candidate=L == 0, over_32=L > 32, exactly_32=L == 32, one_candidate=L == 1, ego_19_missing=not seen[0, 19], ego_only_20=seen[0].sum() == 1,
                        neighbour_not_current=any(not x['current_valid'] for x in ctx), candidate_not_current=any(not x['current_valid'] for x in out),
                        last_slot_not_current=bool(L and k and not ctx[-1]['current_valid']), all_candidates_not_current=bool(L and not any(x['current_valid'] for x in out)),
                        neighbour_one_frame=one.any(), neighbour_one_frame_not_20=(one & ~seen[1:k + 1, 20]).any(), tie_any=tie.any(), tie_S0=tie[0]).items():
        c[name] += bool(v)
print('windows that hold each case:', c, flush=True)
(base / 'generated.json').write_text(json.dumps(dict(root=str(base / 'set'), n=n)))
k = 1
while (base / ('run_%02d' % k)).exists():
    k += 1
here = base / ('run_%02d' % k)
here.mkdir()
release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='rare', rehearsal=run41.generated_rehearsal(base, here),
                             science=dict(tolerance=[1e-8, 1e-9], cv_rule=rule, annotation_absent='empty_set'))
t = time.time()
for step in ('prelabel', '20261006'):
    code, said, err, _ = run41.play(here / 'root', run41.entry(release, sha, step), {})
    print(step, 'exit', code, '%.0f s' % (time.time() - t), err[-500:], flush=True)
    if code:
        for p in sorted((here / 'root/admin').glob('*.out')) + sorted((here / 'root/admin').glob('HOLD*')):
            print(p.name, p.read_text('utf-8')[-700:])
        break
else:
    x = json.loads((here / 'root/admin/HANDED_20261006.json').read_bytes())
    print('acceptance', x['acceptance'], 'peak', x['peak_mb'], sorted(x['handed']['receipts']))
