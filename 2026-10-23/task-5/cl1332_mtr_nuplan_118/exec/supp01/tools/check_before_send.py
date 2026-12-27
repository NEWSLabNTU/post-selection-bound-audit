"""Before the one start: the real job files satisfy the derived programs' own conditions, and START_CAUSE_FULL.sh holds the current programs.   usage: python -B check_before_send.py START.sh"""
import copy
import hashlib
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import make_start as M  # noqa: E402
import make_diag_full as D  # noqa: E402

E829 = H.parents[3] / 'cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212'
X = H.parents[1]
FIRST = ('seed', 'checkpoint_sha256', 'selection', 'strict', 'gpu_uuid', 'windows_jsonl_sha256')
CARD = ('seed', 'checkpoint_sha256', 'strict', 'lineage', 'entry_dir', 'build_module', 'tools_dir', 'r4_dir', 'gpu_name', 'mode', 'windows_jsonl_sha256')
sha = lambda b: hashlib.sha256(b).hexdigest()
n = [0, 0]


def check(name, ok, seen=''):
    n[bool(ok)] += 1
    print('PASS' if ok else 'FAIL', name, '' if ok else seen)


def find(rel, want):
    """the PC copy of a server job, by digest, in the two known job trees"""
    for root in (E829 / 'jobs', X.parent / 'jobs_w2', E829.parent / 'cl1330_nuplan_pc_20261222/s07/unreleased/prod_s07_gpu1'):
        for p in sorted(root.rglob(Path(rel).name)):
            if sha(p.read_bytes()) == want:
                return json.loads(p.read_bytes())
    return None


agree = lambda a, b, c: all(a[k] == b[k] for k in FIRST) and b['kind'] == 'ledger' and all(c[k] == a[k] for k in CARD)
for t, c in M.CONF.items():
    a, b, card = (find(c['JOB_' + j], c['SHA_' + j]) for j in 'ABC')
    if not check('%s three jobs found on the PC by digest' % t, all((a, b, card)), [bool(x) for x in (a, b, card)]) and not all((a, b, card)):
        continue
    check('%s the program\'s own conditions hold for them' % t, agree(a, b, card), {k: (a[k], card[k]) for k in CARD if a[k] != card[k]})
    x = copy.deepcopy(card)
    x['checkpoint_sha256'] = '0' * 64
    check('%s must fail: a card job of another checkpoint' % t, not agree(a, b, x))
    check('%s formal 128, certificate 1, the planned card, production outputs' % t, (a['batch'], b['batch'], card['gpu_uuid'], Path(a['out']).name, Path(b['out']).name) == (128, 1, c['CARD'], 'prod_formal_' + t, 'prod_certificate_' + t), (a['batch'], b['batch'], card['gpu_uuid']))
    print('   ', t, 'card', card['gpu_uuid'], 'config', card['formal_config'], 'windows', a['windows_total'], 'selection', a['selection'])
    check('%s the derived program equals a fresh derivation from the named source' % t, (H / ('diag_full_%s.py' % t)).read_text(encoding='utf-8') == D.derive(t)[0])
s = Path(sys.argv[1]).read_bytes()
check('the start script equals a fresh build from the current programs', s == M.start(laid=('s07',)).encode(), sha(s))
check('must fail: one byte changed in the start script', s[:-2] + b'x\n' != M.start(laid=('s07',)).encode())
print('ALL_HOLD' if not n[0] else 'NOT_ALL', '%d of %d' % (n[1], sum(n)), 'start', sha(s))
