#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from collections import Counter
from datetime import datetime
from hashlib import sha256
from io import StringIO
import csv
import json
import os
from pathlib import Path

ROOT = Path('/tmp3/thsxw_wf/cl807/r4_20261130_a01')
TRACE = ROOT / 'records/cpu_exec_01'
WAVE_SHA = '7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1'
RATE_SHA = 'b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c'
RUN_SHA = '1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057'
GATES = ('P', 'T', 'U', 'K', 'PREFIX', 'PSEUDO', 'CONSTRUCTED_LOCAL', 'ZERO_RS', 'RECON')
METHODS = {'N1': 4, 'N1b': 4, 'N2': 2}
SEED = 20261006


def show(tag, **data):
    print(tag, json.dumps(data, sort_keys=True), flush=True)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def read(path, digest=None):
    raw = path.read_bytes()
    got = sha256(raw).hexdigest()
    need(digest is None or got == digest, f'{path.name}: observed SHA {got}, expected {digest}')
    return raw, got


def window_sha(windows):
    return sha256(json.dumps(windows, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def expectations(planned, windows):
    sums = Counter()
    for wid in windows:
        for method, amplitudes in METHODS.items():
            for a in range(amplitudes):
                n, reordered = planned[wid, method, a]
                batches = (n+127)//128
                sums.update(positive_rows=2*n, reordered=reordered, K_batches=2*batches,
                            K_tail=2*(n % 128 or min(128, n)))
                if a == 0:
                    sums.update(zero_rows=n, zero_batches=batches)
                    if method == 'N2':
                        sums['pseudo'] += n
                    else:
                        sums['P_rows'] += 2*n
    return sums


observed = datetime.now().astimezone().isoformat(timespec='seconds')
vfs = os.statvfs(ROOT)
free = vfs.f_bavail*vfs.f_frsize
sentinel = TRACE / 'exit.txt'
try:
    exit_raw, exit_sha = read(sentinel)
except FileNotFoundError:
    exit_raw, exit_sha = b'', None
out, out_sha = read(TRACE / 'stdout.txt')
events = (out if out.endswith(b'\n') else out[:out.rfind(b'\n')+1]).splitlines()
latest, seen, ended = {}, {'rehearsal': [], 'production': []}, []
for row in events:
    tag, sep, body = row.partition(b' ')
    if tag == b'CL807_CPU_WINDOW':
        obj = json.loads(body)
        scope = obj['scope']
        seen[scope].append(obj)
        latest[scope] = obj
    elif tag == b'CL807_END':
        ended.append(json.loads(body))
if not exit_raw.strip():
    parent = int((TRACE / 'pid.txt').read_text(encoding='ascii'))
    try:
        argv = (Path('/proc') / str(parent) / 'cmdline').read_bytes()
    except FileNotFoundError:
        argv = b''
    live = b'cl807_cpu\0' in argv and str(ROOT).encode() in argv
    show('CL807_S3_CPU_PENDING', at=observed, latest=latest, terminal_exit=None, available=free,
         same_parent_matches=live, parent_pid=parent)
    raise SystemExit(0)

exit_code = int(exit_raw)
err, err_sha = read(TRACE / 'stderr.txt')
show('CL807_S3_CPU_EXIT', at=observed, exit=exit_code, files={
    name: dict(bytes=len(data), sha256=digest) for name, data, digest in (
        ('stdout.txt', out, out_sha), ('stderr.txt', err, err_sha), ('exit.txt', exit_raw, exit_sha)
    )}, latest=latest, available=free)
if exit_code:
    print('CL807_S3_CPU_STDOUT_TAIL')
    print('\n'.join(out.decode('utf-8', 'replace').splitlines()[-14:]))
    print('CL807_S3_CPU_STDERR_RAW')
    print(err.decode('utf-8', 'replace'), end='')
    raise SystemExit(0)

need(free >= 10**12, f'available disk bytes {free} below registered 1 TB')
need(ended == [dict(phase='cpu', status='completed', wave_sha256=WAVE_SHA)], 'CPU completion marker differs')
wave = json.loads(read(ROOT / 'WAVE.json', WAVE_SHA)[0])
read(ROOT / 'bundle/cl807_wayformer_noise_production/code/run_cl807.py', RUN_SHA)
rates = ROOT / 'bundle/cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv'
need(wave['rates_path'] == str(rates.relative_to(ROOT/'bundle')), 'rate table path differs from bound scope')
table = csv.DictReader(StringIO(read(rates, RATE_SHA)[0].decode('utf-8')))
plan, ordinals = {}, {}
for row in table:
    wid = row['window_id']
    ordinal = int(row['window_index'])
    method, amplitude = row['experiment'], int(row['amplitude_index'])
    key = wid, method, amplitude
    need(key not in plan and amplitude in range(METHODS[method]), 'register group repeated or unknown')
    need(ordinals.setdefault(wid, ordinal) == ordinal, 'inconsistent registered window ordinal')
    plan[key] = int(row['inputs']), int(row['rank_violations'])
all_windows = sorted(ordinals, key=lambda wid: wid.encode('utf-8'))
need(len(all_windows) == 2915 and len(plan) == 29150 and
     all(ordinals[w] == i for i,w in enumerate(all_windows)), 'registered full mapping changed')
binding = dict(seed=SEED, checkpoint_sha256=wave['checkpoint']['sha256'],
               formal_sha256=wave['formal']['sha256'], cache_sha256=wave['cache']['sha256'],
               code_sha256=wave['code_manifest_sha256'], input_window_set_sha256=window_sha(all_windows))
for scope, windows in (('rehearsal', wave['windows']), ('production', all_windows)):
    ids = [x['window_id'] for x in seen[scope]]
    need(ids == windows and all((x['position'], x['groups']) == (i,i*10) for i,x in enumerate(seen[scope],1)),
         f'{scope}: execution windows or order differ')
    want = expectations(plan, windows)
    expected_zero = dict(P_rows_two_versions=want['P_rows'], zero_equal_rows=want['zero_rows'],
                         zero_equal_batches=want['zero_batches'])
    required = {
        'P': expected_zero, 'ZERO_RS': expected_zero,
        'T': dict(checked_positive_rows=want['positive_rows'], S0_before_and_after=2*len(windows),
                  reordered=want['reordered']),
        'U': dict(checked_positive_rows=want['positive_rows']),
        'K': dict(rows=want['positive_rows'], batches=want['K_batches'], tail=want['K_tail'], windows=len(windows)),
        'PREFIX': dict(N1_prefix=32, N1b_prefix=992, fixture_L=40),
        'PSEUDO': dict(windows=len(windows), inputs=want['pseudo']),
        'CONSTRUCTED_LOCAL': dict(tie_top1=1, false_frame_scorable=False, gains_mm=[3000,-1000],
                                  tail_invariant=True, remaining_seventh_gate='pending'),
        'RECON': dict(windows=len(windows), groups=10*len(windows), exact=True, table_sha256=RATE_SHA),
    }
    for gate in GATES:
        original, digest = read(ROOT / f'records/{scope}_{gate}.json')
        doc = json.loads(original)
        actual = (doc['gate'], doc['scope'], doc['status'], doc['binding'], doc['window_set_sha256'])
        want_identity = (gate, scope, 'pass', binding, window_sha(windows))
        need(actual == want_identity, f'{scope} {gate}: receipt binding mismatch')
        actual_counts = {k: doc['evidence'].get(k) for k in required[gate]}
        need(actual_counts == required[gate],
             f'{scope} {gate}: observed {actual_counts}, expected {required[gate]}')
        show('CL807_S3_CPU_GATE', scope=scope, gate=gate, window_sha256=actual[-1],
             receipt_sha256=digest, coverage=doc['evidence'], expected=required[gate], verified=True)
observed_training, training_sha = read(ROOT / 'records/cpu_training_measured.json')
show('CL807_S3_CPU_BUILTIN_GUARD', receipt_sha256=training_sha, value=json.loads(observed_training))
show('CL807_S3_CPU_READBACK_PASS', at=observed, rehearsal_gates=len(GATES), production_gates=len(GATES),
     production_windows=len(all_windows), entry_sha256=RUN_SHA, wave_sha256=WAVE_SHA)
CL807_PY
