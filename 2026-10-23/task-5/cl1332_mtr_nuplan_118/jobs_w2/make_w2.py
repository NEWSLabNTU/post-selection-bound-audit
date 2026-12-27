"""Writes the two-worker copies of four seed-07 jobs: one text edit ("workers": 3 -> 2), every other field unchanged.
usage: python3 make_w2.py   (run in place; refuses to overwrite)"""
import hashlib, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
S7 = HERE.parents[1] / 'cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/s07'
CHK, PRD = S7 / 'prod_r1/jobs/checks_gpu1_s07', S7 / 'unreleased/prod_s07_gpu1'
WANT = {'gpu1_future128_s07': (CHK, '782f1edd23193c371cd8c58c3f4fe1f20d4079cb3f59898b16d1ebcdcb71c81b'),
        'gpu1_formal_off_s07': (CHK, '9ab5d57b4d3d5a62e6d8ad0292aff9175e070f03b3faf44d63cda581e1f94a31'),
        'gpu1_formal_perm_s07': (CHK, '5096c913c825eb108e679a30767a3cf02bac0b8c4a8e4d074e076474097919d9'),
        'prod_formal_s07': (PRD, '0553290b825abc5d58c72a2b7788a092d005500a6a600e397d25ca8dbd56a8be')}
sha = lambda b: hashlib.sha256(b).hexdigest()
core = lambda j: sha(json.dumps({k: v for k, v in j.items() if k != 'release'}, sort_keys=True, separators=(',', ':')).encode())
lines = []
for name, (folder, want) in WANT.items():
    raw = (folder / (name + '.json')).read_bytes()
    assert sha(raw) == want, name
    assert raw.count(b'"workers": 3') == 1, name
    new = raw.replace(b'"workers": 3', b'"workers": 2')
    a, b = json.loads(raw), json.loads(new)
    differ = [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
    assert differ == ['workers'] and (a['workers'], b['workers']) == (3, 2), (name, differ)
    with open(HERE / (name + '.json'), 'xb') as f:
        f.write(new)
    lines.append('%s  %s.json  core %s  differs %s' % (sha(new), name, core(b), differ))
with open(HERE / 'JOBS_W2.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print('\n'.join(lines))
