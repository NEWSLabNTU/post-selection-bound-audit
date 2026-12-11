#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/r4_20261130_a01'
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
exec /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /home/thsxw/cl464/venv310/bin/python -B -u - <<'CL788_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import time

from production_ledger_r3 import verify_previous
from wfledger.history import load_cache_index, load_window
from wfledger.ledger import code_sha256
from wfledger.storage import file_sha, json_verified

ROOT = Path('/tmp3/thsxw_wf')
ATTEMPT = ROOT / 'cl788/full02_20261130_r6/seed_20261006/certificate_r7_a01'
START = datetime.fromisoformat('2026-11-30T21:33:12+08:00')
SEED, EXPECTED_COUNT, EXPECTED_SCOPE = 20261006, 818, 2915
LEDGER_CACHE_SHA = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
CHECKPOINT_SHA = 'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f'
RESUME_CODE_SHA = 'cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6'


def stamp():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')


def show(tag, **doc):
    print(tag, json.dumps(doc, sort_keys=True), flush=True)


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def read(path):
    raw = path.read_bytes()
    return json.loads(raw), sha256(raw).hexdigest()


def matches_files(path, extension):
    mask = re.compile(r'[0-9a-f]{64}\.' + extension)
    return {p.stem: p for p in path.iterdir() if mask.fullmatch(p.name) and p.is_file() and not p.is_symlink()}


started = time.monotonic()
terminal, terminal_sha = read(ATTEMPT / 'terminal.json')
launch, launch_sha = read(ATTEMPT / 'launch.json')
need((terminal['seed'], terminal['pid'], terminal['attempt'], terminal['status']) ==
     (SEED, launch['pid'], 'a01', 'stopped'), 'certificate terminal is not the stopped launch identity')
when = datetime.fromisoformat(terminal['time'])
need('training batch median exceeded 110%' in terminal['reason'], 'terminal reason is not the timing guard')
show('CL788_S3_CERT_STOP_CLOCK', observed_server=stamp(), terminal_time=terminal['time'],
     cl807_cpu_launch=START.isoformat(), stop_before_cpu_s=(START-when).total_seconds(), pid=terminal['pid'],
     reason=terminal['reason'], terminal_sha256=terminal_sha, launch_sha256=launch_sha)

guards = []
for path in sorted(ATTEMPT.glob('*.gpu.json')):
    candidate, candidate_sha = read(path)
    if candidate['status'] == 'hold' and candidate['reason'] in terminal['reason']:
        guards.append((path, candidate, candidate_sha))
need(len(guards) == 1, f'expected one terminal-bound hold receipt, observed {len(guards)}')
guard_path, guard, guard_sha = guards[0]
before_path = guard_path.with_suffix('.before.json')
before, before_sha = read(before_path)
need(guard['status'] == 'hold' and guard['reason'] in terminal['reason'], 'GPU guard and certificate terminal differ')
need(before['baseline'] == guard['baseline'], 'before and terminal GPU baseline mismatch')
over = [row for row in guard['during'] if row['guard_exceeded']]
need(bool(over) and guard['baseline']['rows'] == 60, 'certificate lacks trigger row or 60-batch baseline')
trigger = over[0]
ratio = trigger['median_batch_s']/guard['baseline']['median_batch_s']
need(abs(ratio-trigger['ratio']) < 1e-12 and ratio > before['threshold_ratio'] == 1.10,
     'certificate trigger differs from its 10% calculation')
need(datetime.fromisoformat(trigger['time']) <= when, 'trigger timestamp follows stopped terminal')
show('CL788_S3_CERT_GUARD_TRIGGER', started=guard['started'], trigger=trigger, ended=guard['ended'],
     baseline=guard['baseline'], baseline_time=before['time'], threshold_ratio=before['threshold_ratio'],
     threshold_s=1.10*guard['baseline']['median_batch_s'], measured_ratio=ratio, observed_trigger_rows=len(over),
     worker_count=guard['concurrency'], worker_results=guard['workers'], path=str(guard_path),
     guard_sha256=guard_sha, before_sha256=before_sha)

for worker in guard['workers']:
    proc = Path('/proc') / str(worker['pid']) / 'cmdline'
    try:
        argv = proc.read_bytes()
    except FileNotFoundError:
        continue
    need(str(ATTEMPT).encode() not in argv and b'run_full_ledger02_r7.py' not in argv,
         'certificate worker is still live')

work = ATTEMPT / 'ledger'
plan, plan_sha = read(ATTEMPT / 'PLAN.json')
need(plan['seed'] == SEED and plan['parent_pid'] == launch['pid'], 'certificate plan belongs to a different launch')
cache = ROOT / 'cl788/full01_20261130_s05/full/receive'
need(Path(plan['cache']) == cache and plan['cache_sha256'] == LEDGER_CACHE_SHA, 'certificate cache identity differs')
header_file = work / 'HEADER.json'
header_sha = plan['header_sha256']
header = json_verified(header_file, header_sha)
need((header['packing'],header['batch_size'],header['cache_sha256'],header['code_sha256'],
      header['model']['checkpoint_sha256']) ==
     ('certificate',1,LEDGER_CACHE_SHA,code_sha256(),CHECKPOINT_SHA), 'bound certificate header differs')
from production_ledger_r3 import __file__ as resume_source
need(file_sha(resume_source) == RESUME_CODE_SHA, 'resume validator digest differs from registered code')
cache_rows = load_cache_index(cache, LEDGER_CACHE_SHA)['windows']
by_id = {row['window_id']: row for row in cache_rows}
need(len(cache_rows) == len(by_id) == EXPECTED_SCOPE, 'expected 2915 unique registered windows')
assignments = [i for rank in plan['assignments'] for i in rank]
need(sorted(assignments) == list(range(EXPECTED_SCOPE)), 'certificate worker plan does not cover the registered scope')
receipts, shards = matches_files(work, 'json'), matches_files(work, 'npz')
need(len(receipts) == EXPECTED_COUNT and set(receipts) <= by_id.keys(), f'expected {EXPECTED_COUNT} registered receipts; observed {len(receipts)}')
missing = sorted(receipts.keys()-shards.keys())
need(not missing, f'committed certificate window is missing a shard: {missing}')
orphans = sorted(shards.keys()-receipts.keys())
expected = dict(header=header_sha, windows={k: file_sha(p) for k,p in sorted(receipts.items())})
show('CL788_S3_CERT_RESUME_INPUT', planned_windows=len(by_id), wanted_windows=EXPECTED_COUNT,
     committed_receipts=len(receipts), matched_shards=len(receipts)-len(missing), uncommitted_shards=orphans,
     complete=(work/'COMPLETE.json').is_file(), index=(work/'INDEX.json').is_file(),
     validator_sha256=RESUME_CODE_SHA, cache_sha256=LEDGER_CACHE_SHA, header_sha256=header_sha, plan_sha256=plan_sha)
need(not (work/'COMPLETE.json').is_file() and not (work/'INDEX.json').is_file(),
     'stopped partial has an unexpected completion or index receipt')
proof = sha256()
actions = size = 0
for i, (wid, receipt_sha) in enumerate(expected['windows'].items(), 1):
    window = load_window(cache, by_id[wid])
    row = verify_previous(work, header, window, expected)
    actions += len(row['actions'])
    size += shards[wid].stat().st_size
    proof.update((wid+' '+receipt_sha+' '+row['shard_sha256']+'\n').encode())
    if i % 100 == 0:
        show('CL788_S3_CERT_RESUME_PROGRESS', checked=i, expected=EXPECTED_COUNT, actions=actions, server_time=stamp())
need(file_sha(ATTEMPT / 'terminal.json') == terminal_sha and file_sha(header_file) == header_sha and
     set(matches_files(work, 'json')) == set(receipts) and set(matches_files(work, 'npz')) == set(shards),
     'certificate stop state or file set changed during inspection')
show('CL788_S3_CERT_RESUME_PASS', server_time=stamp(), checked=EXPECTED_COUNT, pending=EXPECTED_SCOPE-EXPECTED_COUNT,
     expected=EXPECTED_COUNT, actions=actions, checked_shard_bytes=size, aggregate_sha256=proof.hexdigest(),
     seconds=round(time.monotonic()-started, 3), verified_header=True, read_only=True, attempt=str(ATTEMPT))
CL788_PY
