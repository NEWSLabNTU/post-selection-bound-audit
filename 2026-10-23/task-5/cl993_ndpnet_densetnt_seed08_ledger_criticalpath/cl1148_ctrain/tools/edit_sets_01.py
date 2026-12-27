"""Trial, start check and full run write to folders of their own (CL1148_SET); a YIELD file stops between roots; a full table refuses limited or missing roots."""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'code'
def sub(name, pairs):
    p = C / name; s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    p.write_bytes(s.encode()); print(name, 'edited', len(pairs))
sub('ctrain_lib.py', [
 ("import hashlib, json, math, os, sys\n", "import hashlib, json, math, os, re, sys\n"),
 ("OUT = Path('/mnt/renegade/thsxw/cl1148_ctrain')\n", "BASE = Path('/mnt/renegade/thsxw/cl1148_ctrain')\nSET = os.environ.get('CL1148_SET', '')                            # trial_NN, start_NN (the same 66 records on a card) or full_v1\nif not re.fullmatch(r'(trial|start)_\\d\\d|full_v1', SET):\n    print('STOP 2 CL1148_SET is not set'); sys.exit(2)\nOUT = BASE / SET\n"),
 ("READ_ROOTS = (COHORT, PACKS, STORE, DENSE, NDP, OUT, HOME)", "READ_ROOTS = (COHORT, PACKS, STORE, DENSE, NDP, BASE, HOME)"),
 ("    v = os.statvfs(OUT if OUT.exists() else OUT.parent); free", "    v = os.statvfs('/mnt/renegade'); free"),
 ("def save_npz(path, **arrays):", "def yield_point():\n    if (HOME / 'YIELD').exists():\n        stop(3, 'YIELD file present; stopped between roots, finished roots stay')\n\n\ndef save_npz(path, **arrays):"),
])
sub('ego_arrays.py', [
 ("       python -B ego_arrays.py arrays <root> [limit]                 <OUT>/common/<root>.npz (read-only) and its receipt\n",
  "       python -B ego_arrays.py arrays <root> [limit]                 <OUT>/common/<root>.npz (read-only) and its receipt\n       python -B ego_arrays.py arrays-all                            the same for all 100 roots, finished ones skipped\n"),
 ("def arrays(root, limit=None, out=None, shift=0, swap=False):", "def all_roots():\n    r = sorted(p.stem for p in L.STORE.glob('training-*.sqlite'))\n    if len(r) != 100:\n        L.stop(8, f'{len(r)} roots instead of 100')\n    return r\n\n\ndef arrays(root, limit=None, out=None, shift=0, swap=False, lists=None):"),
 ("    lists, _ = member_lists([root]); rows, bad = [], Counter(); sdc_of = {}\n", "    lists = lists or member_lists([root])[0]; rows, bad = [], Counter(); sdc_of = {}\n"),
 ("sys.argv[3:] or [f'training-{i:05d}' for i in sorted(int(p.stem.split('-')[1]) for p in L.STORE.glob('training-*.sqlite'))])\n", "sys.argv[3:] or all_roots())\n    elif sys.argv[1] == 'arrays-all':\n        roots = all_roots(); every, _ = member_lists(roots)\n        for r in roots:\n            L.yield_point(); arrays(r, lists=every)\n        print('FORWARD_READY roots', len(roots), flush=True)\n"),
])
sub('forward_train.py', [
 ("    for root in roots:\n        todo = []\n", "    for root in roots:\n        L.yield_point(); todo = []\n"),
 ("sys.argv[1], sys.argv[2], sys.argv[3:]; L.free_gate(L.START_FREE)", "sys.argv[1], sys.argv[2], sys.argv[3:]; L.free_gate(L.START_FREE); roots = __import__('ego_arrays').all_roots() if roots == ['all'] else roots"),
 ("Usage: python -B forward_train.py <densetnt|ndpnet> <cpu|cuda:0> <root> [root ...]", "Usage: python -B forward_train.py <densetnt|ndpnet> <cpu|cuda:0> <root> [root ...]    (or: all)"),
])
sub('build_table.py', [
 ("sys.argv[4:]; L.data_path(out)", "sys.argv[4:]; roots = __import__('ego_arrays').all_roots() if roots == ['all'] else roots; L.data_path(out)"),
 ("            L.stop(8, f'{r} is not finished')\n", "            L.stop(8, f'{r} is not finished')\n        if L.SET == 'full_v1' and (len(roots) != 100 or json.loads(L.receipt(a).read_text())['limit'] is not None):\n            L.stop(8, 'the full table needs 100 whole roots')\n"),
 ("import sys\nfrom pathlib import Path\n", "import json, sys\nfrom pathlib import Path\n"),
])
sub('recompute_table.py', [("sys.argv[4:]\nv, err", "sys.argv[4:]; roots = __import__('ego_arrays').all_roots() if roots == ['all'] else roots\nv, err")])
sub('check_silence.py', [
 ("f'FORWARD_OK {M} roots {N}',", "f'FORWARD_OK {M} roots {N}', f'FORWARD_READY roots {N}',"),
 ("(STEP|STEP_EXIT|JOB_START|JOB_END|FREE|LANE|WAIT)[A-Za-z0-9_ .:=/+,;-]*'", "(STEP|STEP_EXIT|JOB_START|JOB_END|FREE|LANE|WAIT)[A-Za-z0-9_ .:=/+,;-]*', f'START_CHECK {M} {S} (PASS|FAIL) records {N} same_choice {N} within_1cm {N}'"),
])
sub('trial_job.sh', [
 ("O=/mnt/renegade/thsxw/cl1148_ctrain; ROOT", "export CL1148_SET=trial_$1; O=/mnt/renegade/thsxw/cl1148_ctrain/$CL1148_SET; ROOT"),
 ('mkdir -p "$LG" "$H/tmp" "$O"', 'mkdir -p "$LG" "$H/tmp" "$O"'),
])
