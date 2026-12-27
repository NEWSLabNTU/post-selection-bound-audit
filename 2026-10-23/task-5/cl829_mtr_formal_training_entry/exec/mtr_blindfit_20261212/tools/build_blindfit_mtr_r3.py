"""Supersedes build_blindfit_mtr_r2.py (31-slot fold counts) and build_blindfit_mtr.py (records/NOTE_build_r1.txt).  Derive the MTR blind-fit entry from the deployed CL449 v5 code.  Files not named here are copied byte for byte after a digest check.
usage: python -B build_blindfit_mtr.py OUT_DIR   writes OUT_DIR/code/..., OUT_DIR/DIFF_vs_cl449.diff, OUT_DIR/SHA256SUMS.txt"""
import difflib
import hashlib
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
T5 = H.parents[2]
B = T5 / 'cl449_heldout_blind_fit_entry'
SUMS = B / 'deploy/SHA256SUMS_deploy_v5.txt'
W = T5 / 'cl471_wayformer_training/cl787_stage_a/wfledger'
LEDGER = H.parent / 'mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/ledger.py'
WF = {'history.py': None, 'storage.py': None, '__init__.py': None}
sha = lambda b: hashlib.sha256(b).hexdigest()

REAL_TRUTH_OLD_HEAD = 'class RealTruth:\n'
REAL_TRUTH_NEW = '''class RealTruth:
    """Read-only labels of the Wayformer-format dev H5 through the registered reader's get(); the window-to-group map is digest-bound and
    must name every evaluation window once.  The split gate runs before the file is opened."""

    def __init__(self, SC, CM, h5_path, groups, window_ids, unlock):
        gate = CM.check_split('dev', 'scoring', unlock)
        if sorted(groups) != sorted(window_ids) or len(set(groups.values())) != len(groups):
            raise ValueError('group map')
        import h5py
        self.t = SC.H5Truth.__new__(SC.H5Truth)
        self.t.gate, self.t.f, self.t.group = gate, h5py.File(CM.guard_path(h5_path), 'r'), dict(groups)
        self.gate = gate
        self.gets = 0
'''
REALBIND = '''"""Fixed identities of the real MTR nuPlan blind fit.  Standard library only.  A system whose formal ledger is not yet bound holds None
and refuses every real binding, as does a missing group map."""
CANONICAL_ROOT = '/home/thsxw/cl829_mtr_policy/blindfit_real/s%d'

COMMON = {
    'features_manifest_sha256': '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267',
    'folds_csv_sha256': '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf',
    'cache_index_sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d',
    'input_list_sha256': '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931',
    'split': 'dev',
}
H5_SHA256 = 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'
GROUPS_SHA256 = None
EXPECTED_FOLD_COUNTS = [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]]
PER_SYSTEM = ('run_id', 'checkpoint_sha256', 'ledger_header_sha256', 'ledger_index_sha256')
SYSTEMS = {s: dict.fromkeys(PER_SYSTEM + ('unlock_sha256',)) for s in (20261006, 20261007, 20261008)}


def real_binding_ok(b, run_root):
    """True only when a real binding names this system's canonical root and every fixed identity, all of them filled."""
    try:
        s = int(b['system'])
        inp, lab = b['inputs'], b['labels']
        if s not in SYSTEMS or run_root != CANONICAL_ROOT % s or b.get('run_root') != run_root:
            return False
        want = dict(COMMON, **{k: SYSTEMS[s][k] for k in PER_SYSTEM})
        labels = {'h5_sha256': H5_SHA256, 'groups_sha256': GROUPS_SHA256, 'unlock_sha256': SYSTEMS[s]['unlock_sha256']}
        if any(v is None for v in list(want.values()) + list(labels.values())):
            return False
        return (all(inp[k] == v for k, v in want.items()) and all(lab[k] == v for k, v in labels.items())
                and lab['kind'] == 'real' and b['expected_fold_counts'] == EXPECTED_FOLD_COUNTS and b.get('fixture') is None)
    except (KeyError, TypeError, ValueError):
        return False
'''
EDIT = {
    'frozen/cl259/cl240_core.py': [('K = 14\n', 'K = 31\n')],
    'frozen/cl162v12/cl162/core.py': [('K = 14\n', 'K = 31\n')],
    'frozen/cl162v12/cl162/features_v1.py': [
        ('PAST, ANCHOR, DT, K = 21, 20, 0.1, 14\n', 'PAST, ANCHOR, DT, K = 21, 20, 0.1, 31\n'),
        ("RANK_NAMES = ['o_slot_div14',", "RANK_NAMES = ['o_slot_div31',"),
        ("RANK_DEFS = ['slot of o / 14',", "RANK_DEFS = ['slot of o / 31',"),
        ("CTX_DEFS = ['mean over S0 slots 1-14 of h", "CTX_DEFS = ['mean over S0 slots 1-31 of h"),
    ],
    'cl449/receipt.py': [
        ("ENTRY_VERSION = 'cl449-blindfit-1.0'", "ENTRY_VERSION = 'cl829-mtr-blindfit-1.0'"),
        ("'ledger_index', 'cache_header', 'cache_windows')", "'ledger_index', 'cache_index', 'input_list')"),
    ],
    'cl449/supervisor.py': [
        ("('ledger_dir', 'LEDGER.jsonl', 'ledger_index_sha256'),\n               ('cache_dir', 'HEADER.json', 'cache_header_sha256'), ('cache_dir', 'WINDOWS.jsonl', 'cache_windows_sha256'))",
         "('ledger_dir', 'INDEX.json', 'ledger_index_sha256'),\n               ('cache_dir', 'INDEX.json', 'cache_index_sha256'), ('input_list', None, 'input_list_sha256'))"),
    ],
    'cl449/codefiles.py': [
        ("    'frozen/scorer/ego_scorer.py',", "    'frozen/wfledger/wfledger/__init__.py', 'frozen/wfledger/wfledger/history.py', 'frozen/wfledger/wfledger/ledger.py',\n    'frozen/wfledger/wfledger/storage.py', 'frozen/scorer/ego_scorer.py',"),
    ],
    'cl449/seal.py': [],
    'cl449/worker.py': [
        ("os.path.join(FROZEN, 'cl131')]\n", "os.path.join(FROZEN, 'cl131'),\n                os.path.join(FROZEN, 'wfledger')]\n"),
        ("def truth_pass(tr, window_ids, Y0, TS0, PS0, ES, np, fitcore):", "def truth_pass(tr, window_ids, Y0, ES, np, fitcore):"),
        ("        J0[k] = ES.multimodal_metrics(TS0[k], PS0[k], gt, m[:30])['top1_ade']\n",
         "        J0[k] = ES.ade(Y0[k], np.asarray(gt, dtype=np.float64), m[:30])      # Y0 is the Top-1 of all 64 queries\n"),
        ("    from cl131 import ledger as L\n    from cl131 import cache_build as CB\n    from cl131 import common as CM\n", "    from wfledger import ledger as LG\n    from wfledger import history as HC\n    from cl131 import common as CM\n"),
        ("lf = inputs.LabelFree(PC, FV, L, CB, CM, b, system)", "lf = inputs.LabelFree(PC, FV, LG, HC, b, system)"),
        ("        tr = TR.RealTruth(SC, lab['h5_path'], b['inputs']['cache_dir'], unlock)\n",
         "        with open(lab['groups_path'], 'rb') as f:\n            graw = f.read()\n        if sha256_bytes(graw) != lab['groups_sha256']:\n            raise fitcore.FitStop('groups')\n"
         "        tr = TR.RealTruth(SC, CM, lab['h5_path'], json.loads(graw.decode('utf-8')), dev.window_id, unlock)\n"),
        ("E, J0 = truth_pass(tr, dev.window_id, lf.Y0, lf.TS0, lf.PS0, ES, np, fitcore)", "E, J0 = truth_pass(tr, dev.window_id, lf.Y0, ES, np, fitcore)"),
        ("'entry_version': 'cl449-blindfit-1.0',", "'entry_version': 'cl829-mtr-blindfit-1.0',"),
        ("'checkpoint': {'filename': b['inputs']['checkpoint_filename'], 'sha256': b['inputs']['checkpoint_sha256']},", "'checkpoint': {'run_id': b['inputs']['run_id'], 'sha256': b['inputs']['checkpoint_sha256']},"),
        ("'ledger_index': b['inputs']['ledger_index_sha256'], 'cache_header': b['inputs']['cache_header_sha256'],\n                   'cache_windows': b['inputs']['cache_windows_sha256'],\n"
         "                   'cache_header_canonical': b['inputs']['cache_header_canonical_sha256'],\n                   'tools_sha256': b['inputs']['tools_sha256'], 'window_list_sha256': lf.cache_header.get('window_list_sha256'),\n",
         "'ledger_index': b['inputs']['ledger_index_sha256'], 'cache_index': b['inputs']['cache_index_sha256'],\n                   'input_list': b['inputs']['input_list_sha256'], 'groups': b['labels'].get('groups_sha256'),\n"
         "                   'window_manifest_sha256': lf.cache_header.get('window_manifest_sha256'),\n"),
    ],
    'cl449/truth.py': [('class RealTruth:\n    """Thin wrapper so that the worker closes the read-only H5 handle after the pass."""\n\n    def __init__(self, SC, h5_path, cache_dir, unlock):\n'
                        "        self.t = SC.H5Truth('dev', h5_path, cache_dir, 'scoring', unlock)\n        self.gate = self.t.gate\n        self.gets = 0\n", REAL_TRUTH_NEW)],
    'tests/pipeline_local.py': [
        ("          os.path.join(ROOT, 'frozen', 'cl131')):\n", "          os.path.join(ROOT, 'frozen', 'cl131'), os.path.join(ROOT, 'frozen', 'wfledger')):\n"),
        ("from cl131 import ledger as L  # noqa: E402\nfrom cl131 import cache_build as CB  # noqa: E402\n", "from wfledger import ledger as LG  # noqa: E402\nfrom wfledger import history as HC  # noqa: E402\n"),
        ("    return inputs.LabelFree(PC, FV, L, CB, CM, b, system)\n", "    return inputs.LabelFree(PC, FV, LG, HC, b, system)\n"),
        ("        J0[k] = ES.multimodal_metrics(lf.TS0[k], lf.PS0[k], gt, m30)['top1_ade']\n", "        J0[k] = ES.ade(lf.Y0[k], np.asarray(gt, dtype=np.float64), m30)\n"),
    ],
    'tests/test_cl449.py': [
        ("        fd = '/home/thsxw/cl131/policy_pipeline_v1_0/features'\n", "        fd = '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features'\n"),
        ("        self.assertEqual([x[3] for x in c], [685, 592, 475, 441, 262])\n", "        self.assertEqual([x[3] for x in c], [466, 454, 378, 385, 232])\n"),
    ],
    'tests/obs_driver.py': [("ENTRY = 'cl449-blindfit-1.0'", "ENTRY = 'cl829-mtr-blindfit-1.0'"),
                            ("'ledger_index', 'cache_header', 'cache_windows')", "'ledger_index', 'cache_index', 'input_list')"),
                            ("('ledger_dir', 'LEDGER.jsonl'), ('cache_dir', 'HEADER.json'), ('cache_dir', 'WINDOWS.jsonl')):",
                             "('ledger_dir', 'INDEX.json'), ('cache_dir', 'INDEX.json'), ('input_list', None)):")],
}
NEW = {'cl449/realbind.py': REALBIND.encode(), 'tests/standin_data.py': None}
DROP = ('tests/make_binding.py', 'tests/real_reader_harness.py', 'tests/static_audit.py', 'tests/strace_audit.py', 'tests/strace_classify.py')


def main(out):
    out = Path(out)
    out.mkdir()
    old = {}
    for line in SUMS.read_text().splitlines():
        h, n = line.split(None, 1)
        raw = (B / 'code' / n).read_bytes()
        if sha(raw) != h:
            sys.exit('CL449 v5 file differs: ' + n)
        old[n] = raw
    new = {n: b for n, b in old.items() if n not in DROP}
    for n, table in EDIT.items():
        text = old[n].decode('utf-8')
        for a, r in table:
            if text.count(a) != 1:
                sys.exit('%s: %d matches for %r' % (n, text.count(a), a[:70]))
            text = text.replace(a, r)
        new[n] = text.encode('utf-8')
    text = old['cl449/inputs.py'].decode('utf-8')
    cut = text.index('# ================================================================================================ the label-free stage\n')
    new['cl449/inputs.py'] = (text[:cut] + (H / 'new/inputs_tail.py').read_text(encoding='utf-8')).encode('utf-8')
    text = old['tests/test_cl449_supp02.py'].decode('utf-8')
    a = text.index('# ================================================================================================ findings 5, 6\n')
    z = text.index('# ================================================================================================ findings 1-4 (POSIX)\n')
    text = text[:a] + (H / 'new/writer_shapes_mtr.py').read_text(encoding='utf-8') + text[z:]
    if text.count("x_o[int(r['widx']) * 14, q]") != 1:
        sys.exit('supp02 slot literal')
    a, z = text.index('class Lwrap:\n'), text.index('def first_repl(lf):\n')
    text = text[:a] + text[z:]
    new['tests/test_cl449_supp02.py'] = text.replace("x_o[int(r['widx']) * 14, q]", "x_o[int(r['widx']) * 31, q]").encode('utf-8')
    for n, b in NEW.items():
        new[n] = b if b is not None else (H / 'new' / Path(n).name).read_bytes()
    for n in ('__init__.py', 'history.py', 'storage.py'):
        new['frozen/wfledger/wfledger/' + n] = (W / n).read_bytes()
    new['frozen/wfledger/wfledger/ledger.py'] = LEDGER.read_bytes()
    diff = []
    for n in sorted(set(old) | set(new)):
        a, b = old.get(n), new.get(n)
        if a != b:
            print('CHANGED' if a is not None and b is not None else 'DROPPED' if b is None else 'ADDED', n)
            if b is not None:
                diff += difflib.unified_diff((a or b'').decode('utf-8').splitlines(True), b.decode('utf-8').splitlines(True), 'cl449_v5/' + n, 'mtr/' + n)
    for n, b in new.items():
        if b'\r' in b and old.get(n) != b:
            sys.exit('CR in ' + n)
        p = out / 'code' / n
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)
    sums = ''.join('%s  %s\n' % (sha(b), n) for n, b in sorted(new.items())).encode()
    (out / 'SHA256SUMS.txt').write_bytes(sums)
    (out / 'DIFF_vs_cl449.diff').write_bytes(''.join(diff).encode('utf-8'))
    print('FILES', len(new), 'SUMS', sha(sums))


if __name__ == '__main__':
    main(sys.argv[1])
