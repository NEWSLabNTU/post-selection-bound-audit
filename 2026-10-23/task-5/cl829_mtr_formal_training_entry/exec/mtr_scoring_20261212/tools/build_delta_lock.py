"""Derive delta/delta_mtr_lock.py and its test from the used Wayformer lock (CL1001 delta_wf_lock.py 0f2ec47c, test_delta_wf_lock.py).
Numbers: unchanged (two paths, day-equal mean, 0.01 x mean of three).  Added for MTR (plan v2 section 8.6.1): every seed names its ledger
index; the index digest must be the scored ledger, its header must say formal packing and that seed, so that a certificate-derived value or a
swapped seed cannot enter.  A missing or invalid native input stops with the reason and writes no file (Delta_MTR unavailable).
usage: python -B build_delta_lock.py"""
import difflib
import hashlib
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
S = H.parents[2] / 'cl1001_wayformer_s07_s08_f3_scoring_prep/exec'
OUT = H / 'delta'
sha = lambda b: hashlib.sha256(b).hexdigest()
LOCK = [
    ('CL1001 P6: lock Delta_WF = 0.01 x arithmetic mean of the three registered Wayformer seeds\' dev native S0 Top-1 ADE',
     'CL829 item 14: lock Delta_MTR = 0.01 x arithmetic mean of the three registered MTR seeds\' dev native S0 Top-1 ADE'),
    ('day-equal means (plan v1.0 line 312), from', 'day-equal means (MTR plan v2 section 8.6.1), from'),
    ('usage: python -B delta_wf_lock.py CONFIG.json', 'usage: python -B delta_mtr_lock.py CONFIG.json'),
    ('"formal_sha256": ..., "receipt"', '"formal_sha256": ..., "index": FORMAL_INDEX_DIR, "checkpoint_sha256": ..., "receipt"'),
    ("exactly one native S0 row stops the script with a non-zero exit and no output file. Only S0 rows enter any number.",
     "exactly one native S0 row stops the script with a non-zero exit and no output file: Delta_MTR is then unavailable for the\nnamed reason; no two-seed mean, no certificate-derived value. Only S0 rows enter any number."),
    ("import math\nimport sys\n", "import math\nimport re\nimport sys\n"),
    ("    raise SystemExit('STOP: ' + message)\n", "    raise SystemExit('STOP: Delta_MTR unavailable: ' + message)\n"),
    ("def verify_inputs(entry):\n",
     "def verify_ledger(entry):\n"
     "    \"\"\"The scored ledger must be the formal packing of this seed's designated checkpoint.\"\"\"\n"
     "    index = Path(entry['index'])\n"
     "    if file_sha(index / 'INDEX.json') != entry['formal_sha256']:\n"
     "        stop(f\"{entry['seed']}: ledger index digest differs\")\n"
     "    with open(index / 'INDEX.json', 'rb') as f:\n"
     "        head = re.match(rb'\\{\"header_sha256\":\"([0-9a-f]{64})\"', f.read(100))\n"
     "    if head is None or file_sha(index / 'HEADER.json') != head.group(1).decode():\n"
     "        stop(f\"{entry['seed']}: ledger header digest differs\")\n"
     "    header = json.loads((index / 'HEADER.json').read_bytes())\n"
     "    if header['schema'] != 'cl829-mtr-index-v1' or header['packing'] != 'formal' or header['batch_size'] != 128:\n"
     "        stop(f\"{entry['seed']}: the scored ledger is not the formal packing\")\n"
     "    if header['model']['seed'] != entry['seed'] or header['model']['checkpoint_sha256'] != entry['checkpoint_sha256'] or header['scientific_ledger'] is not True:\n"
     "        stop(f\"{entry['seed']}: the ledger belongs to another seed, checkpoint or a trial run\")\n\n\n"
     "def verify_inputs(entry):\n    verify_ledger(entry)\n"),
    ("rule='Delta_WF = 0.01 x arithmetic", "rule='Delta_MTR = 0.01 x arithmetic"),
    ("delta_wf_mm=delta, delta_wf_mm_repr=repr(delta),\n                  delta_wf_mm_display=", "delta_mtr_mm=delta, delta_mtr_mm_repr=repr(delta),\n                  delta_mtr_mm_display="),
    ("print('DELTA_WF_WRITTEN'", "print('DELTA_MTR_WRITTEN'"),
]
TEST = [
    ('run delta_wf_lock.py on', 'run delta_mtr_lock.py on'),
    ('usage: python -B test_delta_wf_lock.py', 'usage: python -B test_delta_mtr_lock.py'),
    ("def write_seed(d, seed, status='passed', tamper=False):", "def write_seed(d, seed, status='passed', tamper=False, header=None):"),
    ("    formal = sha(f'formal{seed}'.encode())\n",
     "    head = dict(schema='cl829-mtr-index-v1', packing='formal', batch_size=128, model=dict(seed=seed, checkpoint_sha256='c' * 64), scientific_ledger=True)\n"
     "    for k, v in (header or {}).items():\n"
     "        (head['model'] if k in head['model'] else head)[k] = v\n"
     "    h = json.dumps(head).encode()\n"
     "    i = ('{\"header_sha256\":\"%s\",\"windows\":[]}' % sha(h)).encode()\n"
     "    (d / 'index').mkdir()\n"
     "    (d / 'index/HEADER.json').write_bytes(h)\n"
     "    (d / 'index/INDEX.json').write_bytes(i)\n"
     "    formal = sha(i)\n"),
    ("    return dict(seed=seed, formal_sha256=formal,", "    return dict(seed=seed, formal_sha256=formal, index=str(d / 'index'), checkpoint_sha256='c' * 64,"),
    ("out['delta_wf_mm'] == EXPECT_DELTA", "out['delta_mtr_mm'] == EXPECT_DELTA"),
    ("out['delta_wf_mm_repr']", "out['delta_mtr_mm_repr']"),
    ("    'FAIL ACTIONS digest differs from receipt': run('tamper', lock, tamper=True),\n",
     "    'FAIL ACTIONS digest differs from receipt': run('tamper', lock, tamper=True),\n"
     "    'FAIL certificate ledger offered': run('certificate', lock, header=dict(packing='certificate', batch_size=1)),\n"
     "    'FAIL ledger of another seed': run('other_seed', lock, header=dict(seed=20261008)),\n"
     "    'FAIL ledger of another checkpoint': run('other_ckpt', lock, header=dict(checkpoint_sha256='d' * 64)),\n"
     "    'FAIL trial ledger offered': run('trial', lock, header=dict(scientific_ledger=False)),\n"),
]
OUT.mkdir()
diff = []
for src, name, table in (('delta_wf_lock.py', 'delta_mtr_lock.py', LOCK), ('test_delta_wf_lock.py', 'test_delta_mtr_lock.py', TEST)):
    old = (S / src).read_bytes().replace(b'\r\n', b'\n').decode('utf-8')
    new = old
    for a, b in table:
        if new.count(a) != 1:
            sys.exit('%s: replacement count %d: %r' % (src, new.count(a), a[:80]))
        new = new.replace(a, b)
    compile(new, name, 'exec')
    (OUT / name).write_bytes(new.encode('utf-8'))
    diff += difflib.unified_diff(old.splitlines(True), new.splitlines(True), src, name, n=1)
    print(sha((S / src).read_bytes())[:12], '->', sha(new.encode('utf-8')), name)
(OUT / 'DIFF_vs_wayformer_lock.diff').write_bytes(''.join(diff).encode('utf-8'))
