"""The changed line of the cause program of seed 08 on the stand-in site: the same results action for action, and one row kept in place of a batch.
usage: python -B test_memory_fix.py NEW_OUT        CPU only; the finished stand-in run of supp01 (TEST_CAUSE_t6.txt, scratch/t6/plain) is the comparison"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

H = Path(__file__).resolve().parent
S1 = H.parent / 'supp01'
OUT = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(H)]
import make_set_r3 as K  # noqa: E402
OUT.mkdir(parents=True)
D = S1 / 'scratch/t6/plain/prod_r1/cause_full_s07'
toy = S1 / 'scratch/toy5'
J = json.loads((toy / 'TOY.json').read_text())
P = OUT / 'prod_r1'
import shutil  # noqa: E402
shutil.copytree(toy / 'prod_r1', P)
W = P / 'cause_full_s07'
W.mkdir()
for f in ('compare_ledgers.py', 'diag_map_selection_s07.py', 'PART_00.json', 'PART_01.json', 'PART_02.json'):
    shutil.copy(D / f, W)
(W / 'diag_full_s07.py').write_bytes(K.memory_fix((D / 'diag_full_s07.py').read_text(encoding='utf-8')).encode())
order = [x.split() for x in (D / 'ORDER.txt').read_text().splitlines()]
rows = []


def check(name, ok, seen=''):
    rows.append(bool(ok))
    print('PASS' if ok else 'FAIL', name, '' if ok else '| ' + str(seen)[-1200:], flush=True)


def part(x):
    j = lambda k: ['../jobs/s07/%s.json' % k, J['s07 ' + k]]
    r = subprocess.run([sys.executable, '-B', str(S1 / 'tools/toy_cause.py'), str(toy), 'diag', 'plain', 'diag_full_s07.py'] + j('formal') + [x[0] + '.json', x[1]] + j('certificate') + ['DIAG64_%s.json' % x[0]] + j('card'), cwd=W, capture_output=True, text=True)
    return x[0], r


with ThreadPoolExecutor(3) as ex:
    for name, r in ex.map(part, order):
        old, new = (json.loads((d / ('DIAG64_%s.json' % name)).read_text(encoding='utf-8')) if (d / ('DIAG64_%s.json' % name)).exists() else {} for d in (D, W))
        check('%s: %d actions, every value equal' % (name, len(new.get('actions', []))), new and new['actions'] == old['actions'] and new['program_sha256'] != old['program_sha256'], r.stdout + r.stderr)
import torch  # noqa: E402
x = torch.zeros(128, 64, 256, dtype=torch.int64)
check('a view keeps the whole batch in memory, the copy one action: %d and %d numbers' % (x[3].storage().size(), x[3].clone().storage().size()), x[3].storage().size() == 128 * 64 * 256 and x[3].clone().storage().size() == 64 * 256)
print('ALL_HOLD' if all(rows) else 'NOT_ALL', '%d of %d' % (sum(rows), len(rows)))
