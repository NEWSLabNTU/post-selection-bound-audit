#!/usr/bin/env bash
# CL807 seed 07, dispatch 46d78c38 section 5 (step 5): phases zero (R/V), rehearsal, access in that order, as seed 06's
# chain ran them (start_cl807_scopefix_chain_142.sh 33f62eb2, line 64), with the seed-bound entry run_cl807_s07.py and
# CUDA_VISIBLE_DEVICES set to the registered MIG instance. Owner ruling 2026-12-06 ~20:35: start after merge and S5
# both pass, without asking again; any S5 difference stops before R/V.
# Seed-bound environment: PRODUCTION_BINDINGS_CL788.json (d23bf877) launch/20261007/required_process_env gives
# PYTHONHASHSEED=20261007 and CUDA_VISIBLE_DEVICES=MIG-1f985427...; the other keys equal seed 06's
# (records/SHOW_REQUIRED_ENV_S06_S07_LOCAL_OUTPUT.txt). Everything else equals seed 06's chain.
# Preflight refuses unless: third Wayformer seed finished at 150 epochs and no registered run is running; no live
# certificate or serial launch of seeds 06/07/08 and no live 08 continuation; the 08 stopped records, serial audit and
# compare receipt equal their recorded digests; 07 CL788 access_check settled/include and 07 DELIVERY equal their
# recorded digests; GPU 0 lists only the registered MIG instance and no compute app on GPU 0 or the MIG; merge and
# S5 exited 0 with S5_RESULT PASS; the 18 CPU receipts pass for their scope; cpu_training_measured.json exists; no
# earlier GPU admission, R/V or rehearsal record in the gate root; /tmp3 >= 1 TB; trace folder absent.
# Writes: launch/gpu_chain_preflight.json, launch/gpu_chain_01/ (pid, stdout, stderr, phase exits, launch.json) and
# whatever the three phases write in the gate root.
set -eu
root='/tmp3/thsxw_wf/cl807/s07_gates_r1'
wave='8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48'
entry_sha='ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722'
entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807_s07.py"
trace="$root/launch/gpu_chain_01"
echo "=== date"; date -Iseconds
printf '%s  %s\n' "$wave" "$root/WAVE.json" "$entry_sha" "$entry" | sha256sum -c
nvidia-smi -L
nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL807_PREFLIGHT'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
from shutil import disk_usage
import subprocess

base = Path('/tmp3/thsxw_wf')
root = base / 'cl807/s07_gates_r1'
full = base / 'cl788/full02_20261130_r6'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
PARENT = 'GPU-d675772b-2b14-5155-8855-14786b425f58'
CPU = ('P', 'T', 'U', 'K', 'PREFIX', 'PSEUDO', 'CONSTRUCTED_LOCAL', 'ZERO_RS', 'RECON')
read = lambda p: json.loads(Path(p).read_bytes())
digest = lambda p: sha256(Path(p).read_bytes()).hexdigest()


def bound(path, expected):
    actual = digest(path)
    if actual != expected:
        raise ValueError(f'bound record differs: {path} {actual}')
    return dict(path=str(path), sha256=actual)


def alive(receipt):
    if not receipt.is_file():
        return False
    value = read(receipt)
    try:
        actual = (Path('/proc') / str(int(value['pid'])) / 'cmdline').read_bytes().split(b'\0')
    except FileNotFoundError:
        return False
    return actual[:len(value['command'])] == [x.encode() for x in value['command']]


runs = read(base / 'formal_v3_2/daemon_state.json')['runs']
third = runs['formal-s20261008-v1']
if (third['state'], (third.get('result') or {}).get('completed_epochs')) != ('finished', 150) or any(
        r['state'] == 'running' for r in runs.values()):
    raise ValueError('registered training preconditions differ')
launches = [full / f'seed_{s}' / p for s in (20261006, 20261007, 20261008)
            for p in ('certificate_r7_a01/launch.json', 'serial.launch.json')]
launches.append(full / 'continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.launch.json')
live = [str(p) for p in launches if alive(p)]
if live:
    raise ValueError(f'live CL788 certificate launch: {live}')
eight = full / 'seed_20261008'
stops08 = dict(
    scope_terminal=bound(eight / 'S08_SCOPE.terminal.json', '6663eba51bc16bc9d9b61f8b023662c314a3e9ee1ef53296f60eb9ed133ba6fa'),
    certificate_terminal=bound(eight / 'certificate_r7_a01/terminal.json', '17394690d2d6d9eeae144b47e534c7ac56ee9b8d7592fc59d96bc48536e3d4a1'),
    continuation_terminal=bound(full / 'continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.terminal.json',
                                'c2875db1983ec2d3ecf524673d02600826f86b97f35a1d460b7a2665adc9b588'),
    serial_audit=bound(eight / 'certificate_r7_a01/SERIAL_AUDIT.json', 'db8a39f015b9fda190455efb2e7d2e9467cd8e512fc67ca08b3f6cc5ae4cb88a'),
    compare_receipt=bound(eight / 'certificate_r7_a01/compare/RECEIPT.json', '000eee38f3ac801ed740c7be57392086d0bb653a77da2dc4740c1a59a99b1e35'))
audit08 = read(eight / 'certificate_r7_a01/SERIAL_AUDIT.json')
if audit08['all_identical'] is not True or len(audit08['windows']) != 4:
    raise ValueError('08 serial audit differs')
pending08 = dict(access_check_present=(eight / 'certificate_r7_a01/access_check.json').exists(),
                 delivery_present=(eight / 'DELIVERY.json').exists())
seven = full / 'seed_20261007'
access07 = bound(seven / 'certificate_r7_a01/access_check.json', '864ec4109828ae53da58130a604087954ed805d8391f7bea252afbd78f35c9aa')
delivery07 = bound(seven / 'DELIVERY.json', 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84')
a7, d7 = read(access07['path']), read(delivery07['path'])
if (a7['status'], a7['comparison'], d7['seed']) != ('settled', 'include', 20261007):
    raise ValueError('07 CL788 access or delivery differs')
listing = subprocess.run(['nvidia-smi', '-L'], capture_output=True, text=True, check=True).stdout.splitlines()
start = [i for i, line in enumerate(listing) if PARENT in line]
if len(start) != 1:
    raise ValueError('GPU 0 parent not listed once')
instances = []
for line in listing[start[0] + 1:]:
    if line.startswith('GPU '):
        break
    if 'MIG-' in line:
        instances.append(line.split('UUID: ')[1].rstrip(')').strip())
if instances != [MIG]:
    raise ValueError(f'GPU 0 MIG instances differ: {instances}')
apps = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory', '--format=csv,noheader,nounits'],
                      capture_output=True, text=True, check=True).stdout.splitlines()
occupied = [a for a in apps if a.split(',')[0].strip() in (PARENT, MIG)]
if occupied:
    raise ValueError(f'GPU 0 MIG is occupied: {occupied}')
merge = root / 'launch/merge'
s5 = (merge / 's5.stdout').read_text().splitlines()
if ((merge / 'merge.exit').read_text().strip(), (merge / 's5.exit').read_text().strip(), (merge / 'failed_step.txt').exists(),
        s5[-1] if s5 else None) != ('0', '0', False, 'S5_RESULT PASS'):
    raise ValueError('merge or S5 did not pass')
receipts = {}
for scope in ('rehearsal', 'production'):
    for gate in CPU:
        p = root / 'records' / f'{scope}_{gate}.json'
        r = read(p)
        if (r['status'], r['scope'], r['gate']) != ('pass', scope, gate):
            raise ValueError(f'CPU receipt differs: {p}')
        receipts[f'{scope}_{gate}'] = digest(p)
measured = root / 'records/cpu_training_measured.json'
names = os.listdir(root / 'records')
earlier = sorted(n for n in names if n.endswith('_admission.json') or n.endswith('.gpu.json')
                 or n.endswith('_R_windows.jsonl') or n.endswith('_V_windows.jsonl') or n.endswith('_R.json') or n.endswith('_V.json'))
if earlier:
    raise ValueError(f'earlier GPU records present: {earlier}')
free = disk_usage(root).free
if free < 10**12 or (root / 'launch/gpu_chain_01').exists():
    raise ValueError('space or trace precondition differs')
info = dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'), seed=20261007, third_finished_epochs=150,
            other_registered_running=0, live_certificate_launches=0, gpu0_mig_instances=instances, gpu0_compute_apps=0,
            stopped08=stops08, pending08_owner_disposition=pending08, access07=access07, delivery07=delivery07,
            merge_exit=0, s5_exit=0, s5_result='PASS', s5_stdout_sha256=digest(merge / 's5.stdout'), cpu_receipts=receipts,
            cpu_training_measured=dict(path=str(measured), sha256=digest(measured)), disk_free=free,
            env_basis='PRODUCTION_BINDINGS_CL788.json d23bf877 launch/20261007/required_process_env',
            pythonhashseed='20261007', cuda_visible_devices=MIG,
            entry_sha256='ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722',
            wave_sha256='8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48', phases=['zero', 'rehearsal', 'access'])
raw = json.dumps(info, sort_keys=True, separators=(',', ':')).encode() + b'\n'
with (root / 'launch/gpu_chain_preflight.json').open('xb') as f:
    f.write(raw)
    f.flush()
    os.fsync(f.fileno())
print('CL807_S07_GPU_PREFLIGHT', json.dumps(info, sort_keys=True), flush=True)
CL807_PREFLIGHT
mkdir "$trace"
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export CUBLAS_WORKSPACE_CONFIG=':4096:8' CUDA_DEVICE_ORDER='PCI_BUS_ID' PYTHONHASHSEED='20261007' PYTHONBREAKPOINT='0'
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch" MPLCONFIGDIR="$root/cache/matplotlib" CUDA_CACHE_PATH="$root/cache/cuda"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
    for phase in zero rehearsal access; do
        printf "CL807_CHAIN_PHASE_START %s %s\n" "$phase" "$(date -Iseconds)"
        /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" "$phase"
        rc=$?
        printf "%s\n" "$rc" > "$4/${phase}_exit.txt"
        if test "$rc" -ne 0; then
            printf "%s\n" "$phase" > "$4/failed_phase.txt"
            printf "%s\n" "$rc" > "$4/exit.txt"
            exit "$rc"
        fi
        printf "CL807_CHAIN_PHASE_DONE %s %s\n" "$phase" "$(date -Iseconds)"
    done
    printf "0\n" > "$4/exit.txt"
' cl807_s07_chain "$entry" "$root" "$wave" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
/usr/bin/python3 -I -S -B - "$pid" "$entry" "$root" "$wave" "$trace" <<'CL807_LAUNCH'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
pid, entry, root, wave, trace = sys.argv[1:]
doc = dict(pid=int(pid), at=datetime.now().astimezone().isoformat(timespec='milliseconds'), entry=entry,
           entry_sha256=sha256(Path(entry).read_bytes()).hexdigest(), work=root, wave_sha256=wave,
           manifest_sha256=sha256((Path(root) / 'BUNDLE_SHA256.txt').read_bytes()).hexdigest(),
           phases=['zero', 'rehearsal', 'access'], child_command=['/home/thsxw/cl464/venv310/bin/python', '-B', entry, root, wave],
           env=dict(CUDA_VISIBLE_DEVICES=os.environ['CUDA_VISIBLE_DEVICES'], PYTHONHASHSEED=os.environ['PYTHONHASHSEED'],
                    CUBLAS_WORKSPACE_CONFIG=os.environ['CUBLAS_WORKSPACE_CONFIG'], CUDA_DEVICE_ORDER=os.environ['CUDA_DEVICE_ORDER']),
           stop_on_first_failure=True, production_positive_authorized=False)
raw = json.dumps(doc, sort_keys=True, separators=(',', ':')).encode() + b'\n'
with (Path(trace) / 'launch.json').open('xb') as f:
    f.write(raw)
    f.flush()
    os.fsync(f.fileno())
print('CL807_S07_GPU_CHAIN_STARTED', json.dumps(doc, sort_keys=True), flush=True)
CL807_LAUNCH
sleep 5
ps -o pid,ppid,stat,etimes,rss,args --ppid "$pid" | cut -c1-220
