"""CL1001 acceptance row P6 check: run delta_mtr_lock.py on constructed three-seed tables and on single-field variants.
usage: python -B test_delta_mtr_lock.py LOCK_SCRIPT AGGREGATOR_PATH WORK_DIR(new)
Constructed table (values in mm, chosen so the window mean, the recording mean and the day-equal mean all differ):
 06: day A {a1: 1,3; a2: 6}, day B {b1: 10}, one NA window -> day-equal 7 (window mean 5)
 07: day C {c1: 2,4}, day D {d1: 5}                         -> day-equal 4 (window mean 11/3)
 08: day E {e1: 8}, day F {f1: 0,4}                          -> day-equal 5 (window mean 4)
Every window also carries non-S0 rows (D, R) with loss 1000 that would change any mean if counted.
Expected (governing rule, plan line 312 / cl183_delta.py): means 7, 4, 5; mean = (7+4+5)/3.0; Delta = 0.01 x mean.
PASS case: the script as given -> exit 0 and those exact values. FAIL cases (each must exit non-zero or give a wrong
value, which this check reports as caught): window-averaging variant (path A only; both paths), non-S0 variant
(path A only; both paths), receipt status not passed, seed missing, seed repeated, ACTIONS digest differing."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

lock, aggregator, work = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
work.mkdir()
sha = lambda b: hashlib.sha256(b).hexdigest()
TABLE = {20261006: [('A', 'a1', [1.0, 3.0]), ('A', 'a2', [6.0]), ('B', 'b1', [10.0])],
         20261007: [('C', 'c1', [2.0, 4.0]), ('D', 'd1', [5.0])],
         20261008: [('E', 'e1', [8.0]), ('F', 'f1', [0.0, 4.0])]}
EXPECT_MEANS = {20261006: 7.0, 20261007: 4.0, 20261008: 5.0}
EXPECT_MEAN = (7.0 + 4.0 + 5.0) / 3.0
EXPECT_DELTA = 0.01 * EXPECT_MEAN


def write_seed(d, seed, status='passed', tamper=False, header=None):
    d.mkdir(parents=True)
    acts, wins = [], []
    n = 0
    for day, rec, vals in TABLE[seed]:
        for v in vals:
            wid = f'w{seed}_{n:03d}'
            n += 1
            for kind, loss in (('S0', v), ('D', 1000.0), ('R', 1000.0)):
                acts.append(json.dumps(dict(window_id=wid, action=dict(kind=kind, slot=0), losses=dict(top1_ade_mm=loss)), sort_keys=True))
            wins.append(json.dumps(dict(window_id=wid, scorable=True, vehicle_day=day, recording_id=rec, best=None), sort_keys=True))
    if seed == 20261006:
        wins.append(json.dumps(dict(window_id='w_na', scorable=False, reason='not all 30 scoring frames valid'), sort_keys=True))
    a = ('\n'.join(acts) + '\n').encode()
    w = ('\n'.join(wins) + '\n').encode()
    (d / 'ACTIONS.jsonl').write_bytes(a + (b'\n' if tamper else b''))
    (d / 'WINDOWS.jsonl').write_bytes(w)
    head = dict(schema='cl829-mtr-index-v1', packing='formal', batch_size=128, model=dict(seed=seed, checkpoint_sha256='c' * 64), scientific_ledger=True)
    for k, v in (header or {}).items():
        (head['model'] if k in head['model'] else head)[k] = v
    h = json.dumps(head).encode()
    i = ('{"header_sha256":"%s","windows":[]}' % sha(h)).encode()
    (d / 'index').mkdir()
    (d / 'index/HEADER.json').write_bytes(h)
    (d / 'index/INDEX.json').write_bytes(i)
    formal = sha(i)
    r = json.dumps(dict(status=status, ledger_sha256=formal, actions_sha256=sha(a), windows_sha256=sha(w))).encode()
    (d / 'RECEIPT.json').write_bytes(r)
    return dict(seed=seed, formal_sha256=formal, index=str(d / 'index'), checkpoint_sha256='c' * 64, receipt=dict(path=str(d / 'RECEIPT.json'), sha256=sha(r)),
                actions=str(d / 'ACTIONS.jsonl'), windows=str(d / 'WINDOWS.jsonl'))


def config(case, seeds, **kw):
    d = work / case
    entries = [write_seed(d / f'{s}_{i}', s, **(kw if s == 20261007 else {})) for i, s in enumerate(seeds)]
    c = json.dumps(dict(aggregator=dict(path=str(aggregator), sha256=sha(aggregator.read_bytes())), seeds=entries)).encode()
    (d / 'config.json').write_bytes(c)
    return d, sha(c)


def run(case, script, seeds=(20261006, 20261007, 20261008), **kw):
    d, csha = config(case, seeds, **kw)
    p = subprocess.run([sys.executable, '-B', str(script), str(d / 'config.json'), csha, str(d / 'OUT.json')],
                       capture_output=True, text=True)
    out = json.loads((d / 'OUT.json').read_text()) if (d / 'OUT.json').exists() else None
    correct = (p.returncode == 0 and out is not None and out['delta_mtr_mm'] == EXPECT_DELTA and out['mean_of_three_mm'] == EXPECT_MEAN
               and all(out['seeds'][str(s)]['mean_mm'] == m for s, m in EXPECT_MEANS.items()))
    print(f'CASE {case}: rc={p.returncode} output={"yes" if out else "no"} correct={correct} | {(p.stderr or p.stdout).strip()[-160:]}')
    if out:
        print('   observed means', {s: out['seeds'][s]['mean_mm'] for s in out['seeds']}, 'delta', out['delta_mtr_mm_repr'],
              '| expected', EXPECT_MEANS, repr(EXPECT_DELTA))
    return correct


def mutant(name, pairs):
    src = lock.read_text(encoding='utf-8')
    for old, new in pairs:
        assert src.count(old) == 1, (name, old)
        src = src.replace(old, new)
    p = work / f'mutant_{name}.py'
    p.write_text(src, encoding='utf-8')
    return p


A_WIN = ("return dict(mean_mm=a['total'],", "return dict(mean_mm=a['contrast_pooled_window_mean'],")
B_WIN = ("return dict(mean_mm=math.fsum(day_means) / len(day_means),", "return dict(mean_mm=math.fsum(t[2] for t in table) / len(table),")
A_NS0 = ("if row['action']['kind'] != 'S0':\n                continue", "if row['action']['kind'] not in ('S0', 'D'):\n                continue")
A_NS0b = ("            if wid in s0:\n                stop(f'{wid}: more than one S0 row')\n            s0[wid] = float(row['losses']['top1_ade_mm'])",
          "            s0[wid] = max(s0.get(wid, 0.0), float(row['losses']['top1_ade_mm']))")
B_NS0 = ("if row['action']['kind'] == 'S0':\n                values.setdefault(row['window_id'], []).append(row['losses']['top1_ade_mm'])",
         "if row['action']['kind'] in ('S0', 'D'):\n                values[row['window_id']] = [max(values.get(row['window_id'], [0.0])[0], row['losses']['top1_ade_mm'])]")

results = {'PASS real script': run('pass', lock)}
fails = {
    'FAIL window-averaging variant, path A': run('win_a', mutant('win_a', [A_WIN])),
    'FAIL window-averaging variant, both paths': run('win_ab', mutant('win_ab', [A_WIN, B_WIN])),
    'FAIL non-S0 row counted, path A': run('ns0_a', mutant('ns0_a', [A_NS0])),
    'FAIL non-S0 row counted, both paths': run('ns0_ab', mutant('ns0_ab', [A_NS0, A_NS0b, B_NS0])),
    'FAIL receipt status not passed': run('status', lock, status='owner_disposition_required'),
    'FAIL seed missing': run('missing', lock, seeds=(20261006, 20261007)),
    'FAIL seed repeated': run('repeated', lock, seeds=(20261006, 20261006, 20261007)),
    'FAIL ACTIONS digest differs from receipt': run('tamper', lock, tamper=True),
    'FAIL certificate ledger offered': run('certificate', lock, header=dict(packing='certificate', batch_size=1)),
    'FAIL ledger of another seed': run('other_seed', lock, header=dict(seed=20261008)),
    'FAIL ledger of another checkpoint': run('other_ckpt', lock, header=dict(checkpoint_sha256='d' * 64)),
    'FAIL trial ledger offered': run('trial', lock, header=dict(scientific_ledger=False)),
}
ok = results['PASS real script'] and not any(fails.values())
for k, v in fails.items():
    print('RESULT', k, 'caught' if not v else 'NOT CAUGHT')
print('RESULT PASS case', 'pass' if results['PASS real script'] else 'FAIL', '| overall', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
