"""Memory of the segment 1 program under two allocator settings (CL1020-34, part 2).  usage: memtest_alloc.py CONFIG_JSON
Runs the unchanged ref_xy30.py with segment 1's own parameters (batch and output folder replaced) once per listed run, each after
two readings, 15 s apart, of enough free memory.  While it runs, nvidia-smi is read twice a second for that process.  Runs of the
same batch are compared bit for bit.  Nothing is written below sets/; no process is signalled; nothing is deleted."""
import datetime, hashlib, json, os, subprocess, sys, time
from pathlib import Path

import numpy as np

c = json.loads(Path(sys.argv[1]).read_bytes())
root = Path(c['root'])
root.mkdir()
log = (root / 'RESULTS.jsonl').open('x')
P = json.loads(Path(c['release']).read_bytes())['segments'][0]
PROGRAM = Path(c['program'])
assert hashlib.sha256(PROGRAM.read_bytes()).hexdigest() == c['program_sha256']


def say(**row):
    row['time'] = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    log.write(json.dumps(row, sort_keys=True) + '\n')
    log.flush()
    print(json.dumps(row, sort_keys=True), flush=True)


def smi(query):
    r = subprocess.run(['nvidia-smi', '-i', c['gpu_uuid'], query, '--format=csv,noheader,nounits'], stdout=subprocess.PIPE, timeout=60)
    return [x.strip() for x in r.stdout.decode().splitlines() if x.strip()] if r.returncode == 0 else []


def free():
    x = smi('--query-gpu=memory.free')
    return int(x[0]) if x else -1


done = {}
for run in c['runs']:
    need, held, shown = run['min_free_mib'], 0, 0
    while held < 2:
        now = free()
        held = held + 1 if now >= need else 0
        if held == 0 and time.monotonic() - shown > 3600 or not shown:
            shown = time.monotonic()
            say(kind='waiting', run=run['name'], free_mib=now, min_free_mib=need)
        if held < 2:
            time.sleep(15)
    out = root / run['name']
    params = json.dumps(dict(P, batch=run['batch'], output=str(out)), sort_keys=True).encode()
    path = root / (run['name'] + '.json')
    path.write_bytes(params)
    env = dict(os.environ, CUDA_DEVICE_ORDER='PCI_BUS_ID', CUDA_VISIBLE_DEVICES=c['gpu_uuid'], PYTHONHASHSEED='0', CUBLAS_WORKSPACE_CONFIG=':4096:8', PYTHONDONTWRITEBYTECODE='1')
    env.pop('PYTORCH_CUDA_ALLOC_CONF', None)
    if run['allocator']:
        env['PYTORCH_CUDA_ALLOC_CONF'] = run['allocator']
    t0, peak, card, n = time.monotonic(), 0, 1 << 30, 0
    with (root / (run['name'] + '_console.txt')).open('xb') as console:
        child = subprocess.Popen([sys.executable, '-B', '-s', str(PROGRAM), str(path), hashlib.sha256(params).hexdigest()], stdout=console, stderr=subprocess.STDOUT,
                                 stdin=subprocess.DEVNULL, env=env, cwd=str(root))
        while child.poll() is None:
            for row in smi('--query-compute-apps=pid,used_memory'):
                pid, used = row.split(',')
                if int(pid) == child.pid:
                    peak, n = max(peak, int(used)), n + 1
            card = min(card, free())
            time.sleep(.5)
    row = dict(kind='run', run=run['name'], batch=run['batch'], allocator=run['allocator'], rc=child.returncode, process_peak_mib=peak, readings=n,
               least_free_on_card_mib=card, wall_seconds=round(time.monotonic() - t0, 1))
    if child.returncode:
        say(**row, tail=(root / (run['name'] + '_console.txt')).read_text()[-600:])
        continue
    h = json.loads((out / 'HEADER.json').read_text())
    say(**row, reserved_mib=h['peak_reserved_bytes'] / 2 ** 20, allocated_mib=h['peak_allocated_bytes'] / 2 ** 20, seconds=h['seconds'], comparisons=h['comparisons'], device=h['device_name'])
    for other in done.get(run['batch'], []):
        same = {}
        for f in ('trajectory_full.npy', 'probability.npy', 'top1.npy', 'xy30.npy'):
            a, b = np.load(str(root / other / f)), np.load(str(out / f))
            same[f] = bool(a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes())
        say(kind='compare', runs=[other, run['name']], batch=run['batch'], windows=int(len(a)), identical=same, all_identical=all(same.values()))
    done.setdefault(run['batch'], []).append(run['name'])
say(kind='done')
