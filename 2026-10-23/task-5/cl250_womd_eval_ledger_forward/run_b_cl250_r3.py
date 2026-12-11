"""Wait for the bound training state, then run the two forward ledgers on one card."""
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

DATA = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
ROOT = DATA/'phase_b_r3'
TRAIN = Path('/home/thsxw/womd_training/cl213/restart_v2')
NATIVE = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
YAML_SHA = {
    'unitraj/configs/config.yaml': 'd26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b',
    'unitraj/configs/method/autobot.yaml': 'df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82',
}
SEEDS = (20261006, 20261007)
FLOOR = 70_000_000_000


def time_text():
    return datetime.datetime.now().astimezone().isoformat()


def append_state(message):
    with (ROOT/'RUN_STATE.md').open('a') as f:
        f.write(f'\n{time_text()} {message}\n')


def load(path):
    return json.loads(path.read_text())


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(4*1024*1024), b''):
            digest.update(block)
    return digest.hexdigest()


def save(name, item):
    with (ROOT/name).open('x') as f:
        json.dump(item, f, sort_keys=True, indent=2)
        f.write('\n')


def dirs(seed):
    name = f'womd-s{seed}-v2'
    return TRAIN/name, TRAIN/name/'runtime'/name


def active_entry(run_dir):
    launch = run_dir/'launch.json'
    if not launch.exists():
        return None
    row = load(launch)
    assert row['directory'] == str(run_dir) and row['run_identity'] == run_dir.name
    job_pid = row['job_pid']
    args = subprocess.run(['ps', '--ppid', str(job_pid), '-o', 'pid=,args='],
                          capture_output=True, text=True, check=False).stdout.splitlines()
    pids = [int(line.split()[0]) for line in args if 'train_entry.py' in line and run_dir.name in line]
    assert len(pids) <= 1
    return pids[0] if pids else None


def completed(seed):
    run_dir, runtime = dirs(seed)
    terminal = run_dir/'job/terminal.json'
    if not terminal.exists():
        if active_entry(run_dir) is None and not terminal.exists():
            raise RuntimeError(f'{seed} has neither terminal.json nor a running entry')
        if not terminal.exists():
            return None
    record = load(terminal)
    assert record['state'] == 'completed_finished', f'{seed} terminal {record["state"]}'
    lineage = runtime/'RUN_LINEAGE.jsonl'
    with lineage.open() as f:
        events = [row for row in map(json.loads, f) if row.get('kind') == 'checkpoint_complete']
    assert len(events) == 100 and events[-1]['epoch'] == 100, f'{seed} checkpoint lineage count/epoch'
    log = run_dir/'job/console.log'
    patterns = ('out of memory', 'Traceback', r'\bnan\b', r'\bkilled\b')
    checks = dict.fromkeys(patterns, 0)
    with log.open(errors='replace') as f:
        for line in f:
            for pattern in patterns:
                checks[pattern] += len(re.findall(pattern, line, flags=re.IGNORECASE))
    assert not any(checks.values()), f'{seed} console exception counts {checks}'
    path = Path(events[-1]['checkpoint_path'])
    assert path.is_file() and path.resolve().is_relative_to(runtime.resolve())
    digest = sha(path)
    assert digest == events[-1]['checkpoint_sha256'], f'{seed} epoch 100 checkpoint SHA mismatch'
    return dict(path=str(path), sha256=digest, console_counts=checks, state=record['state'],
                checkpoint_complete=len(events), epoch=events[-1]['epoch'], lineage_sha256=sha(lineage))


def gpu_selection():
    snapshot = subprocess.check_output(['nvidia-smi'], text=True)
    query = subprocess.check_output(['nvidia-smi', '--query-gpu=index,uuid,memory.free',
                                     '--format=csv,noheader,nounits'], text=True)
    process_rows = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory',
                                            '--format=csv,noheader,nounits'], text=True)
    apps = {}
    for line in process_rows.splitlines():
        uuid, pid_text, mib = (field.strip() for field in line.split(','))
        pid = int(pid_text)
        try:
            args = (Path('/proc')/pid_text/'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
        except (PermissionError, FileNotFoundError, ProcessLookupError):
            args = ''
        apps.setdefault(uuid, []).append(dict(pid=pid, memory_mib=mib,
                                             womd_training='train_entry.py' in args and 'womd' in args.lower()))
    gpus = []
    for line in query.splitlines():
        index, uuid, free = (field.strip() for field in line.split(','))
        procs = apps.get(uuid, [])
        gpus.append(dict(gpu=int(index), uuid=uuid, free_mib=int(free), same_gpu_processes=procs,
                         womd_training=any(p['womd_training'] for p in procs), gpu_snapshot=snapshot))
    idle = [gpu for gpu in gpus if not gpu['womd_training']]
    pool = [gpu for gpu in (idle or gpus) if gpu['free_mib'] >= 8192]
    return max(pool, key=lambda gpu: gpu['free_mib'], default=None)


def wait_for_training(reserved_bytes):
    started = time.monotonic()
    proofs = {}
    while True:
        available = shutil.disk_usage('/mnt/evo').free
        projected = available-reserved_bytes
        assert projected >= FLOOR, f'B0 projected remaining {projected} B below 70 GB'
        assert not list(ROOT.glob('STOP_*'))
        gpu = gpu_selection()
        assert gpu is not None, 'no eligible GPU has 8 GiB free'
        for seed in SEEDS:
            if seed not in proofs:
                ready = completed(seed)
                if ready is not None:
                    proofs[seed] = ready
        third, _ = dirs(20261008)
        third_pid = active_entry(third)
        assert not (third/'job/terminal.json').exists(), 'third seed is no longer training'
        if len(proofs) == 2 and third_pid is not None and gpu is not None:
            return dict(gpu, checkpoints=proofs, third_seed_entry_pid=third_pid,
                        third_seed_launch_path=str(third/'launch.json'), yaml_shas=YAML_SHA,
                        waiting_seconds=time.monotonic()-started)
        waited = time.monotonic()-started
        append_state(f'B0 waiting; terminal and checkpoint checks complete for {sorted(proofs)}; '
                     f'third entry active={third_pid is not None}; GPU threshold met={gpu is not None}; '
                     f'projected remaining={projected} B')
        if waited >= 6*3600:
            raise TimeoutError('B0 wait exceeded six hours')
        time.sleep(1200)


def main():
    os.chdir(ROOT)
    subprocess.run(['nvidia-smi'], check=True)
    assert sha(DATA/'STOP_phase_b') == 'f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a'
    save('START_SNAPSHOT.json', dict(time=time_text(), available_bytes=shutil.disk_usage('/mnt/evo').free))
    for path, digest in load(DATA/'DONE_inputs_shared')['artifacts'].items():
        assert sha(DATA/path) == digest
    data = load(DATA/'INPUT_SUMMARY.json')
    policy = load(DATA/'STORAGE_POLICY.json')
    assert data['store'] == policy['store'] == 'xy30'
    reserved = policy['reserved_seeds']*policy['ledger_bytes_per_seed'][policy['store']]+policy['margin_bytes']
    ready = wait_for_training(reserved)
    save('B0_READY.json', ready)
    append_state(f'B0 ready on GPU {ready["gpu"]}')
    env = dict(os.environ, CUDA_DEVICE_ORDER='PCI_BUS_ID', CUDA_VISIBLE_DEVICES=ready['uuid'],
               CUBLAS_WORKSPACE_CONFIG=':4096:8', PYTHONHASHSEED='0', PYTHONDONTWRITEBYTECODE='1',
               OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               TMPDIR=str(ROOT/'tmp'), XDG_CACHE_HOME=str(ROOT/'xdg_cache'), MPLCONFIGDIR=str(ROOT/'mplconfig'))
    for stage in ('gate', 'ledger'):
        for seed in SEEDS:
            subprocess.run(['nvidia-smi'], check=True)
            memory = subprocess.check_output(['nvidia-smi', '--query-gpu=uuid,memory.free', '--format=csv,noheader,nounits'], text=True)
            remaining = {uuid.strip(): int(free.strip()) for uuid, free in (row.split(',') for row in memory.splitlines())}
            assert remaining[ready['uuid']] >= 8192, 'selected GPU has less than 8 GiB free'
            assert not list(ROOT.glob('STOP_*'))
            free = shutil.disk_usage('/mnt/evo').free
            pending_bytes = policy['ledger_bytes_per_seed'][policy['store']] if stage == 'ledger' else data['windows_after']*16_384
            assert free-pending_bytes >= FLOOR
            out = ROOT/f'{stage}_{seed}_console.log'
            with out.open('x') as f:
                result = subprocess.run([NATIVE, '-B', str(ROOT/'forward_cl250_r3.py'), stage, str(seed)],
                                        stdout=f, stderr=subprocess.STDOUT, env=env, check=False)
            assert result.returncode == 0, f'{stage} {seed} returned {result.returncode}'
            assert (ROOT/f'DONE_{stage}_{seed}').is_file()
            append_state(f'DONE {stage} {seed}')
    save('DONE_phase_b_r3', dict(time=time_text(), available_bytes=shutil.disk_usage('/mnt/evo').free))


if __name__ == '__main__':
    try:
        main()
    except BaseException as exc:
        save('STOP_phase_b_r3', dict(reason=str(exc), type=type(exc).__name__, time=time_text()))
        append_state(f'STOP B {type(exc).__name__}')
        sys.exit(1)
