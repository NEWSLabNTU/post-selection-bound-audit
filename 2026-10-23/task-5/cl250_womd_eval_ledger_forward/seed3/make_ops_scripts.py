"""Build the read-only operational scripts for phase_b_s3 (not part of the derived trio):
  ssh/p03_preflight_s3.sh  supplement 03 item 1 re-check + phase_b_r3 identity file + training readings + bind dry run
  ssh/p04_observe_s3.sh    progress observation (from observe_phase_b_r3_241.sh), at most every 20 min
  ssh/p05_collect_s3.sh    post-run readback / B3 / inventory (from collect_phase_b_r3_241.sh)
"""
import base64
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RUNB = (HERE.parent / 'run_b_cl250_s3.py').read_bytes()
RUNB_SHA = hashlib.sha256(RUNB).hexdigest()
NATIVE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'

P03 = r"""nvidia-smi || exit 30
# CL250 supplement 04: read-only preflight before deploying phase_b_s3. Writes nothing on 241.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /mnt/evo/thsxw/womd_eval/formal_v1
nice -n 19 __NATIVE__ -B - <<'PY'
import base64, hashlib, json, re, shutil, subprocess, time, types
from pathlib import Path


def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as stream:
        for block in iter(lambda: stream.read(4*1024*1024), b''):
            h.update(block)
    return h.hexdigest()


started = time.monotonic()
root = Path.cwd()
out = dict(time=time.strftime('%Y-%m-%dT%H:%M:%S%z'), errors=[])
expected = {'CONFIG_DIFF_CL250.json': '65884be38ac87af1aeb0666e8cb00b1fe4e6380deadd918fba6f5babeca4746e', 'INPUT_SUMMARY.json': 'd8d296a4f9be277f2e770b1f6d69db1a2cf19258087444eb2a5cb78c9fc43471', 'STORAGE_POLICY.json': '54ff7fc1bb237aba0fefdcc0e4eee415b8b116a83c7323831c4dfb75739be4c3', 'cache/WINDOWS.jsonl': 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f', 'DONE_conversion': '25352caded694c94edde6aecf203c9ef5ec92565050d2928a2ca89d7574ae694', 'DONE_windows': 'cb0f3fdda9748fe544624e43f13aa6de7a3388118f62008592b02ffe5ff04a83', 'DONE_inputs_shared': '0b39c7c5585a449899b90c4fcaf591124ba8082b68f664a36dc51696a2c59998', 'STOP_phase_b': 'f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a', 'INPUT_PROCESS_ACCESS.jsonl': '598be7b7c8f9305ad8e5166bcd9bf127fd6b9c122cb1773fb24192451c229f70'}
out['stage_a_bindings'] = {name: digest(root/name) == want for name, want in expected.items()}
superset = {}
for row in (root/'DONE_windows').read_text().splitlines():
    want, name = row.split(maxsplit=1)
    superset[name] = digest(root/name) == want
out['superset_artifacts'] = dict(listed=len(superset), matching=sum(superset.values()))
shared = json.loads((root/'DONE_inputs_shared').read_text())['artifacts']
out['inputs_shared_artifacts'] = dict(listed=len(shared), matching=sum(digest(root/n) == w for n, w in shared.items()))
rows = [json.loads(s) for s in (root/'cache/WINDOWS.jsonl').read_text().splitlines()]
bad = 0
for r in rows:
    for key in ('meta', 'npz'):
        path = root/'cache'/r[key+'_file']
        if not (path.resolve().is_relative_to((root/'cache').resolve()) and digest(path) == r[key+'_sha256']):
            bad += 1
out['cache'] = dict(windows=len(rows), files_checked=2*len(rows), mismatches=bad)
out['store'] = json.loads((root/'STORAGE_POLICY.json').read_text())['store']
r3 = root/'phase_b_r3'
out['phase_b_r3'] = dict(done=(r3/'DONE_phase_b_r3').is_file(), stops=sorted(p.name for p in r3.glob('STOP_*')),
                         identities_sha256=digest(r3/'ledger_20261006/ACTION_IDENTITIES.jsonl'),
                         index_20261006_sha256=digest(r3/'ledger_20261006/INDEX.json'))
out['phase_b_s3_exists'] = (root/'phase_b_s3').exists() or (root/'phase_b_s3').is_symlink()
run = Path('/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2')
runtime = run/'runtime/womd-s20261008-v2'
lineage = runtime/'RUN_LINEAGE.jsonl'
with lineage.open() as stream:
    events = [e for e in map(json.loads, stream) if e.get('kind') == 'checkpoint_complete']
counts = dict.fromkeys(('out of memory', 'Traceback', r'\bnan\b', r'\bkilled\b'), 0)
with (run/'job/console.log').open(errors='replace') as stream:
    for line in stream:
        for pattern in counts:
            counts[pattern] += len(re.findall(pattern, line, flags=re.IGNORECASE))
terminal = run/'job/terminal.json'
try:
    entry = (Path('/proc/588710/cmdline')).read_bytes().replace(b'\0', b' ').decode(errors='replace')
except OSError:
    entry = ''
last = events[-1] if events else {}
ckpt = Path(last.get('checkpoint_path', '/nonexistent'))
listed = sorted(p.name for p in (runtime/'checkpoints').glob('epoch=100-*.ckpt'))
training = dict(
    pid_588710_exists=subprocess.run(['ps', '-p', '588710', '-o', 'pid='], capture_output=True, text=True).stdout.strip() == '588710',
    entry_alive='train_entry.py' in entry and 'womd-s20261008-v2' in entry,
    terminal_state=json.loads(terminal.read_text()).get('state') if terminal.exists() else None,
    checkpoint_complete=len(events), last_epoch=last.get('epoch'), epoch100_listed=listed,
    lineage_last_checkpoint=str(ckpt), lineage_sha256=last.get('checkpoint_sha256'),
    lineage_file_sha256=digest(lineage),
    lineage_checkpoint_is_the_listed_epoch100=ckpt.is_file() and ckpt.resolve().parent == (runtime/'checkpoints').resolve() and listed == [ckpt.name],
    checkpoint_sha256=digest(ckpt) if ckpt.is_file() else None, console_counts=counts)
training['ok'] = (not training['entry_alive'] and training['terminal_state'] == 'completed_finished'
                  and training['checkpoint_complete'] == 100 and training['last_epoch'] == 100
                  and training['lineage_checkpoint_is_the_listed_epoch100']
                  and training['checkpoint_sha256'] == training['lineage_sha256'] and not any(counts.values()))
out['training_20261008'] = training
src = base64.b64decode('__B64__', validate=True)
assert hashlib.sha256(src).hexdigest() == '__SHA__'
mod = types.ModuleType('run_b_s3_preflight')
exec(compile(src, 'run_b_cl250_s3.py', 'exec'), mod.__dict__)
gpu = mod.gpu_selection()
out['gpu_selection'] = None if gpu is None else {k: gpu[k] for k in ('gpu', 'uuid', 'free_mib', 'same_gpu_processes', 'womd_training')}
out['gpu_ok'] = gpu is not None
try:
    bind = mod.bind_config()
    out['bind'] = dict(ok=True, sha256=bind['binds']['20261008']['sha256'], train_to_eval_keys=sorted(bind['train_to_eval']['20261008']),
                       cross_seed_keys={s: sorted(d) for s, d in bind['training_cross_seed'].items()},
                       bound_equal_to_seed=bind['bound_equal_to_seed'])
except BaseException as exc:
    out['bind'] = dict(ok=False, error='%s: %s' % (type(exc).__name__, exc))
out['available_bytes'] = shutil.disk_usage('/mnt/evo').free
out['pass'] = (all(out['stage_a_bindings'].values()) and out['superset_artifacts']['listed'] == out['superset_artifacts']['matching']
               and out['inputs_shared_artifacts']['listed'] == out['inputs_shared_artifacts']['matching']
               and out['cache'] == dict(windows=5858, files_checked=11716, mismatches=0) and out['store'] == 'xy30'
               and out['phase_b_r3']['done'] and not out['phase_b_r3']['stops']
               and out['phase_b_r3']['identities_sha256'] == '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'
               and not out['phase_b_s3_exists'] and out['bind']['ok'] and out['training_20261008']['ok']
               and out['available_bytes'] - 3*4154494014 - 10_000_000_000 >= 70_000_000_000)
out['seconds'] = round(time.monotonic() - started, 3)
print('CL250_S3_PREFLIGHT ' + json.dumps(out, sort_keys=True, ensure_ascii=True))
PY
echo "=== end"
""".replace('__NATIVE__', NATIVE).replace('__B64__', base64.b64encode(RUNB).decode()).replace('__SHA__', RUNB_SHA)

P04 = r"""nvidia-smi || exit 30
# CL250 supplement 04: read-only progress observation of phase_b_s3 (interval >= 20 min). Writes nothing.
set -euo pipefail
python3 -B - <<'PY'
import json
import re
import shutil
import subprocess
from pathlib import Path

root = Path('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3')
result = dict(available_bytes=shutil.disk_usage('/mnt/evo').free, summaries={}, windows={})
for name in ('START_SNAPSHOT.json', 'DONE_gate_20261008', 'DONE_ledger_20261008', 'DONE_phase_b_s3', 'STOP_phase_b_s3'):
    path = root/name
    if path.is_file():
        result['summaries'][name] = json.loads(path.read_text())
for name in ('CONFIG_BIND_20261008.json', 'B0_READY.json'):
    result['summaries'][name + '_exists'] = (root/name).is_file()
if (root/'B0_READY.json').is_file():
    ready = json.loads((root/'B0_READY.json').read_text())
    result['b0'] = {k: ready.get(k) for k in ('gpu', 'uuid', 'free_mib', 'same_gpu_processes', 'entry_pid', 'entry_pid_alive', 'waiting_seconds')}
for seed in (20261008,):
    result['windows'][seed] = dict(gate=sum(1 for _ in root.glob(f'gate_{seed}/*.npz')),
                                   ledger=sum(1 for _ in root.glob(f'ledger_{seed}/w/*.npz')))
pid = int((root/'controller_pid.txt').read_text())
state = subprocess.run(['ps', '-o', 'stat=', '-p', str(pid)], capture_output=True, text=True).stdout.strip()
result['controller'] = dict(pid=pid, active=bool(state) and not state.startswith('Z'))
result['run_state_tail'] = (root/'RUN_STATE.md').read_text().splitlines()[-4:]
if list(root.glob('STOP_*')):
    result['errors'] = {}
    for log in list(root.glob('*_console.log')) + [root/'controller_console.log']:
        if not log.is_file():
            continue
        with log.open('rb') as stream:
            stream.seek(max(0, log.stat().st_size-8192))
            tail = stream.read().decode(errors='replace')
        result['errors'][log.name] = [line[:400] for line in tail.splitlines()
                                     if re.match(r'^[A-Za-z_][\w.]*(Error|Exception|Failed|Refused|Interrupt)\b', line)]
        result['tails'] = result.get('tails', {})
        result['tails'][log.name] = [line[:400] for line in tail.splitlines()[-3:]]
print('CL250_S3_OBSERVATION '+json.dumps(result, ensure_ascii=True, separators=(',', ':')))
PY
echo "=== end"
"""

P05 = r"""nvidia-smi || exit 30
# CL250 supplement 04: post-run readback of phase_b_s3 (from collect_phase_b_r3_241.sh). Writes only inside phase_b_s3.
set -euo pipefail
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
cd /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3
nice -n 19 __NATIVE__ -B - <<'PY'
import ast
import hashlib
import json
import shutil
import time
from pathlib import Path

import numpy as np

root = Path.cwd()
data = root.parent
started = time.monotonic()


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(4*1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def load(path):
    return json.loads(path.read_text())


def same(left, right):
    return left.dtype == right.dtype and left.shape == right.shape and left.tobytes() == right.tobytes()


def allocated(path):
    return sum(item.stat().st_blocks*512 for item in path.rglob('*') if item.is_file())


assert not list(root.glob('STOP_*'))
assert (root/'DONE_phase_b_s3').is_file()
expected = load(data/'INPUT_SUMMARY.json')
cache = [json.loads(row) for row in (data/'cache/WINDOWS.jsonl').read_text().splitlines()]
assert sha(data/'cache/WINDOWS.jsonl') == expected['cache_index_sha256']
assert sha(data/'STOP_phase_b') == 'f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a'
results = {}
for seed in (20261008,):
    gate = load(root/f'DONE_gate_{seed}')
    done = load(root/f'DONE_ledger_{seed}')
    ledger = root/f'ledger_{seed}'
    header = load(ledger/'HEADER.json')
    assert header['store'] == 'xy30' and header['batch_size'] == 128
    for name, digest in done['artifacts'].items():
        assert sha(ledger/name) == digest
    index = load(ledger/'INDEX.json')
    assert len(index) == len(cache) == gate['repeated_bitwise_pass'] == 5858
    for c, r in zip(cache, index):
        assert c['scenario_id'] == r['scenario_id'] and c['superset_index'] == r['superset_index']
        assert r['actions'] == sum(c[k] for k in ('native', 'deletion', 'replacement', 'order'))
        file = ledger/r['file']
        assert sha(file) == r['sha256']
        with np.load(file, allow_pickle=False) as packed, np.load(root/f'gate_{seed}'/Path(r['file']).name, allow_pickle=False) as native:
            assert set(packed.files) == {'top1', 'probs', 'a_type', 'o_slot', 'i_index', 'traj',
                                         'order_traj', 'order_probs', 'order_top1', 'full_s0'}
            assert packed['traj'].shape[1:] == (6, 30, 2)
            assert packed['order_traj'].shape[1:] == (6, 30, 2)
            assert packed['full_s0'].shape == (6, 60, 5)
            assert same(packed['traj'][0], native['traj'][:, :30, :2])
            assert same(packed['full_s0'], native['traj']) and same(packed['probs'][0], native['probs'])
            for key in ('traj', 'probs', 'order_traj', 'order_probs', 'full_s0'):
                assert np.isfinite(packed[key]).all()
    logical = sum(p.stat().st_size for p in ledger.rglob('*') if p.is_file())
    results[seed] = dict(gate=gate, ledger=done, index_sha256=sha(ledger/'INDEX.json'),
                         header_sha256=sha(ledger/'HEADER.json'), header=header, logical_bytes=logical,
                         allocated_bytes=allocated(ledger), readback_pass=len(index))

first = data/'phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl'
third = root/'ledger_20261008/ACTION_IDENTITIES.jsonl'
assert first.read_bytes() == third.read_bytes()
forbidden = {'ego_scorer', 'score_window', 'cl152_desc', 'cl172_analysis', 'wrap_cl168', 'wrap_cl176'}
for path in root.glob('*.py'):
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node, ast.Call):
            assert getattr(node.func, 'id', getattr(node.func, 'attr', None)) not in forbidden
        elif isinstance(node, ast.ImportFrom):
            assert not set((node.module or '').split('.')) & forbidden
        elif isinstance(node, ast.Import):
            assert not any(set(alias.name.split('.')) & forbidden for alias in node.names)
inventory = root/'ARTIFACT_INVENTORY.jsonl'
if not inventory.exists():
    with inventory.open('x') as stream:
        for path in sorted(p for p in root.rglob('*') if p.is_file() and p != inventory):
            stream.write(json.dumps(dict(file=str(path.relative_to(root)), bytes=path.stat().st_size,
                                         sha256=sha(path)))+'\n')
result = dict(run_identity='phase_b_s3', B0=load(root/'B0_READY.json'), config_bind=load(root/'CONFIG_BIND_20261008.json'),
              config_bind_sha256=sha(root/'CONFIG_BIND_20261008.json'),
              start=load(root/'START_SNAPSHOT.json'), finish=load(root/'DONE_phase_b_s3'),
              seeds=results, action_identities_bitwise_equal_to_r3_20261006=True, action_identities_sha256=sha(third),
              r3_action_identities_sha256=sha(first), scripts_sha256=(root/'SCRIPTS.sha256').read_text(),
              run_state=(root/'RUN_STATE.md').read_text(),
              available_bytes=shutil.disk_usage('/mnt/evo').free,
              inventory_sha256=sha(inventory), forbidden_calls_or_imports=0,
              output_files=sum(1 for p in root.rglob('*') if p.is_file()),
              old_stop_sha256=sha(data/'STOP_phase_b'),
              input_access_sha256=sha(data/'INPUT_PROCESS_ACCESS.jsonl'),
              truth_access=0, score_access=0, readback_seconds=time.monotonic()-started)
out = root/'VERIFICATION_PHASE_B_S3.json'
if not out.exists():
    with out.open('x') as stream:
        json.dump(result, stream, sort_keys=True, indent=2)
        stream.write('\n')
result['verification_sha256'] = sha(out)
print('CL250_PHASE_B_S3_VERIFIED '+json.dumps(result, ensure_ascii=True, separators=(',', ':')))
PY
echo "=== end"
""".replace('__NATIVE__', NATIVE)

P06 = r"""nvidia-smi || exit 30
# CL250 supplement 04: read-only GPU availability probe with the controller's own gpu_selection(). Writes nothing.
set -euo pipefail
python3 -B - <<'PY'
import base64, hashlib, json, types
src = base64.b64decode('__B64__', validate=True)
assert hashlib.sha256(src).hexdigest() == '__SHA__'
mod = types.ModuleType('run_b_s3_gpu')
exec(compile(src, 'run_b_cl250_s3.py', 'exec'), mod.__dict__)
gpu = mod.gpu_selection()
out = dict(gpu_ok=gpu is not None,
           gpu_selection=None if gpu is None else {k: gpu[k] for k in ('gpu', 'uuid', 'free_mib', 'same_gpu_processes', 'womd_training')})
print('CL250_S3_GPU ' + json.dumps(out, sort_keys=True, ensure_ascii=True))
PY
echo "=== end"
""".replace('__B64__', base64.b64encode(RUNB).decode()).replace('__SHA__', RUNB_SHA)

for name, text in (('p03_preflight_s3.sh', P03), ('p04_observe_s3.sh', P04), ('p05_collect_s3.sh', P05),
                   ('p06_gpu_check_s3.sh', P06)):
    (HERE/'ssh'/name).write_bytes(text.encode())
    print(hashlib.sha256(text.encode()).hexdigest(), name)
print(RUNB_SHA, 'embedded run_b_cl250_s3.py')
