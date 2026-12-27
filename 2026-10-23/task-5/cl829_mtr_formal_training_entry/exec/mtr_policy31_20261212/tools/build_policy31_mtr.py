"""Derive the MTR round-1 policy runtime from the released Wayformer CL1012 runtime archive.
Every file not named here is copied byte for byte after its digest is compared with the CL1012 manifest.
usage: python -B build_policy31_mtr.py OUT_DIR   writes OUT_DIR/runtime/..., OUT_DIR/DIFF_vs_cl1012.diff"""
import difflib
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
T5 = H.parents[2]
P = T5 / 'wayformer_posttraining_ports/policy31/cl1012_r1'
ARCHIVE, MANIFEST_SHA = P / 'CL1012_RUNTIME.tar.gz', 'cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49'
LEDGER = H.parent / 'mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/ledger.py'
sha = lambda b: hashlib.sha256(b).hexdigest()

BIND = '''DELTA = None   # bound by bind_delta() to the digest-checked MTR lock; nothing runs before that


def bind_delta(p):
    """Delta_MTR comes only from the lock record of item 14: the mean of the three seeds' formal native day-equal S0 Top-1 ADE x 0.01."""
    global DELTA
    if p.get('model') != 'mtr-nuplan':
        raise ValueError('profile is not an MTR nuPlan profile')
    lock = verified_json(p['delta_lock'], p['delta_lock_sha256'])
    d = lock['delta_mtr_mm']
    if sorted(lock['seeds']) != [str(s) for s in SEEDS] or type(d) is not float or repr(d) != lock['delta_mtr_mm_repr'] or not d > 0:
        raise ValueError('Delta_MTR lock record is incomplete')
    for e in p['seeds']:
        if lock['seeds'][str(e['seed'])]['formal_sha256'] != e['ledger_sha256']:
            raise ValueError('Delta_MTR lock was computed from another formal ledger')
    DELTA = Decimal(repr(d))


def check_ledger(p, seed, ledger):
    h = ledger.header
    if h['packing'] != 'formal' or h['model']['seed'] != seed or h['scientific_ledger'] is not True:
        raise ValueError(f'not the scientific formal MTR ledger of seed {seed}')
    if h['cache_sha256'] != p['cache_sha256']:
        raise ValueError(f'cache lineage differs for {seed}')
'''
EDIT = {
    'policy31/cl1012_r1/bound_launch_r4.py': [
        ("DELTA = Decimal('2.4881979157507845')\n", BIND),
        ('    if type(d) not in (int, float) or not math.isfinite(d) or Decimal(str(d)) != DELTA:\n        raise ValueError(\'delta_mm must be the exact locked native numeric Delta_WF\')\n',
         '    if DELTA is None or type(d) not in (int, float) or not math.isfinite(d) or Decimal(str(d)) != DELTA:\n        raise ValueError(\'delta_mm must be the exact locked native numeric Delta_MTR\')\n'),
        ("        if ledger.header['cache_sha256']!=p['cache_sha256']:\n            raise ValueError(f'cache lineage differs for {seed}')\n", '        check_ledger(p,seed,ledger)\n'),
        ("    delta=require_numeric_delta(p)\n    u=check_authority(", "    bind_delta(p)\n    delta=require_numeric_delta(p)\n    u=check_authority("),
    ],
    'policy31/cl1012_r1/stage_wrapper_r2.py': [
        ("STAGE_ROOT=Path.home()/'cl788'\nREAL_ROOT=STAGE_ROOT/'wayformer_nuplan_policy31_formal_20261211_a01'\nFAKE_PREFIX='wayformer_nuplan_policy31_rehearsal_20261211_cl1012_'\n",
         "STAGE_ROOT=Path.home()/'cl829_mtr_policy'\nREAL_ROOT=STAGE_ROOT/'mtr_nuplan_policy31_formal_a01'\nFAKE_PREFIX='mtr_nuplan_policy31_rehearsal_'\n"),
        ("re.fullmatch(r'wayformer_nuplan_policy31_formal_20261211_a[0-9]+',root.name)", "re.fullmatch(r'mtr_nuplan_policy31_formal_a[0-9]+',root.name)"),
        ('formal profile output outside the bound Wayformer roots', 'formal profile output outside the bound MTR roots'),
        ("startswith('wayformer_nuplan_policy31_')", "startswith('mtr_nuplan_policy31_')"),
        ('formal invocation log outside the Wayformer task log roots', 'formal invocation log outside the MTR task log roots'),
    ],
    'policy31/bindings_20261211/make_bound_fixture_r3.py': [
        ("    header=dict(schema='cl787-ledger-v1',packing='formal',batch_size=128,\n                cache_sha256=cache_sha,K=31,slots=32,store='full',synthetic=True)\n",
         "    header=dict(schema='cl829-mtr-index-v1',packing='formal',batch_size=128,queries=64,scientific_ledger=True,\n                model=dict(seed=seed,checkpoint_sha256='0'*64),cache_sha256=cache_sha,K=31,slots=32,store='full',synthetic=True)\n"),
        ("                                input_sha256=input_shas,batches=batch_slices(len(acts),'formal')))\n",
         "                                input_sha256=input_shas,batches=batch_slices(len(acts),'formal'),\n                                file='w/'+w.identity[:24]+'.npz',shard_sha256='0'*64))\n"),
        ("             seeds=[write_scores(scratch,cache_sha,windows,s) for s in SEEDS])\n",
         "             seeds=[write_scores(scratch,cache_sha,windows,s) for s in SEEDS])\n    lock=scratch/'FAKE_DELTA_LOCK.json'; d=3.1415926535897931\n"
         "    json_new(lock,dict(delta_mtr_mm=d,delta_mtr_mm_repr=repr(d),seeds={str(e['seed']):dict(formal_sha256=e['ledger_sha256']) for e in p['seeds']}))\n"
         "    p.update(delta_mm=d,delta_lock=str(lock),delta_lock_sha256=file_sha(lock))\n"),
    ],
}


def main(out):
    out = Path(out)
    out.mkdir()
    files = {}
    with tarfile.open(ARCHIVE, 'r:gz') as t:
        for m in t.getmembers():
            files[m.name] = t.extractfile(m).read()
    if sha(files['RUNTIME_SHA256.txt']) != MANIFEST_SHA:
        sys.exit('CL1012 manifest digest')
    for line in files.pop('RUNTIME_SHA256.txt').decode().splitlines():
        h, n = line.split('  ', 1)
        if sha(files[n]) != h:
            sys.exit('CL1012 file differs: ' + n)
    new = dict(files)
    for n, table in EDIT.items():
        text = files[n].decode('utf-8')
        for old, repl in table:
            if text.count(old) != 1:
                sys.exit('%s: %d matches for %r' % (n, text.count(old), old[:60]))
            text = text.replace(old, repl)
        new[n] = text.encode('utf-8')
    new['wfledger/ledger.py'] = LEDGER.read_bytes()
    del new['wfledger/adapter.py']                       # Wayformer model adapter; the MTR reader does not import it
    old = json.loads(files['policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json'])
    profile = dict(old, model='mtr-nuplan', delta_mm=None, delta_lock=None, delta_lock_sha256=None, output_root='/home/thsxw/cl829_mtr_policy/mtr_nuplan_policy31_formal_a01',
                   seeds=[dict(seed=e['seed'], ledger=None, ledger_sha256=None, scores=None, receipt_sha256=None) for e in old['seeds']])
    new['policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json'] = (json.dumps(profile, indent=2) + '\n').encode()
    new['policy31/cl1012_r1/mtr_checks.py'] = (H / 'new/mtr_checks.py').read_bytes()
    new['ACCEPTANCE_PLAN.md'] = (H / 'ACCEPTANCE_PLAN_POLICY31_MTR.md').read_bytes()
    new['RUNTIME_SHA256.txt'] = ''.join('%s  %s\n' % (sha(b), n) for n, b in sorted(new.items())).encode()
    diff = []
    for n in sorted(set(files) | set(new)):
        a, b = files.get(n), new.get(n)
        if a != b and n != 'RUNTIME_SHA256.txt':
            diff += difflib.unified_diff((a or b'').decode('utf-8').splitlines(True), (b or b'').decode('utf-8').splitlines(True), 'cl1012/' + n, 'mtr/' + n)
            print('CHANGED', n)
    for n, b in new.items():
        q = out / 'runtime' / n
        q.parent.mkdir(parents=True, exist_ok=True)
        q.write_bytes(b)
    (out / 'DIFF_vs_cl1012.diff').write_bytes(''.join(diff).encode('utf-8'))
    print('FILES', len(new), 'MANIFEST', sha(new['RUNTIME_SHA256.txt']))


if __name__ == '__main__':
    main(sys.argv[1])
