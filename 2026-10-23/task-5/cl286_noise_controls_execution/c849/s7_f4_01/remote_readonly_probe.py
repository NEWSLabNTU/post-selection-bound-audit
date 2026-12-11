from pathlib import Path
import datetime,hashlib,json,os,shutil,sys,time,types
import numpy,h5py
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def process_identity(pid, include_command=True):
    """Collect basic stat/UID first; optional restricted metadata never erases that identity."""
    identity = dict(pid=int(pid))
    try:
        identity['uid'] = Path('/proc', str(pid)).stat().st_uid
        row = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
        boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
        btime = next(int(x.split()[1]) for x in Path('/proc/stat').read_text().splitlines() if x.startswith('btime '))
        identity.update(parent_pid=int(row[1]), process_group=int(row[2]), session=int(row[3]),
                        start_ticks=row[19], started_epoch=btime + int(row[19]) / os.sysconf('SC_CLK_TCK'),
                        state=row[0], boot_id=boot)
        if include_command:
            identity['command'] = Path('/proc', str(pid), 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
        return identity
    except (FileNotFoundError, ProcessLookupError):
        return None
    except PermissionError as exc:
        return dict(identity, observed_state=identity.get('state'), state='unknown',
                    error='process metadata permission denied for PID ' + str(pid) + ': ' + str(exc))
module=types.ModuleType('cl286_truth');module.process_identity=process_identity;sys.modules['cl286_truth']=module
class TrainingEpochPause(ValueError):
    training_pause = True

def training_process_present(cfg):
    from cl286_truth import process_identity
    process = process_identity(588710)
    if process is None or process['state'] == 'Z':
        return False
    if process['state'] == 'unknown':
        raise ValueError('training process identity cannot be established: permission denied')
    end = Path(cfg['training_watch']['end_record'])
    run_id = end.parent.name
    if run_id not in process['command']:
        return False
    return not end.exists() or process['started_epoch'] < end.stat().st_mtime

def training_epoch_check(cfg):
    watch = cfg.get('training_watch')
    if not watch:
        raise ValueError('training epoch monitor has no bound log/format')
    path = Path(watch['path'])
    # Only a bounded tail of a named timing log; no samples, losses, checkpoints or evaluation data.
    with path.open('rb') as stream:
        start = max(0, path.stat().st_size - 4 * 1024 * 1024)
        stream.seek(start)
        if start:
            stream.readline()
        text = stream.read().decode('utf-8')
    lines = text.splitlines()
    if text and not text.endswith('\n'):
        lines = lines[:-1]  # concurrent writer's incomplete final record
    rows = [json.loads(line) for line in lines if line.strip()]
    terminal_exists = Path(watch['end_record']).exists()
    process_present = training_process_present(cfg)
    finished = terminal_exists and not process_present
    if not terminal_exists and not process_present:
        raise ValueError("训练状态无法证明已结束：结束记录不存在且原训练进程已不在")
    if not rows and not finished:
        raise ValueError('training epoch duration cannot be established')
    latest = max((r['epoch'] for r in rows), default=0)
    durations = {}
    unavailable = []
    for epoch in (latest-1, latest):
        group = [r for r in rows if r['epoch'] == epoch]
        if not group:
            continue
        if group[0]['batch_idx'] != 0:
            if epoch == latest and not finished:
                raise ValueError('current epoch start absent from bounded timing tail')
            unavailable.append(epoch)
            continue
        begin = group[0]['end_s'] - group[0]['batch_s'] - group[0]['before_batch_s']
        end = max(r['end_s'] for r in group)
        if epoch == latest and not finished:
            end = max(end, time.monotonic())
        seconds = end - begin
        if not finished and (seconds < 0 or seconds > 1800):
            error = TrainingEpochPause if seconds > 1800 else ValueError
            raise error(f'third-seed training epoch {epoch} exceeds 30 minutes or invalid clock: {seconds}s')
        durations[str(epoch)] = seconds
    return dict(path=str(path), epochs_seconds=durations, terminal_record_exists=terminal_exists,
                training_pid=588710, training_process_present=process_present, training_finished=finished,
                epoch_start_unavailable=unavailable,
                sampled_at=now(), polling_interval_seconds=5)
cfg={'desktop': {'free_bytes': 80000000000, 'python': 'C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe', 'ssh': 'C:\\Windows\\System32\\OpenSSH\\ssh.exe', 'target': 'thsxw@10.4.42.241'}, 'free_bytes': 1000000000000, 'launch': {'python': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}, 'training_watch': {'end_record': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/runs/84282ba2af3d479da07b27cf86a78bc9/run_end_record.json', 'format': 'train_entry.py on_train_batch_end monotonic timing, batch_idx 0 establishes epoch start', 'interval_seconds': 5, 'max_epoch_seconds': 1800, 'path': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/runs/84282ba2af3d479da07b27cf86a78bc9/timing_rank0.jsonl'}, 'transport': {'ack_wait_hours': 24, 'heartbeat_seconds': 60, 'poll_seconds': 30, 'reconnect_seconds': 60}}

root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01')
print('READONLY_CLOCK '+now(),flush=True)
print('INTERPRETER '+json.dumps(dict(executable=sys.executable,version=sys.version,numpy=numpy.__version__,h5py=h5py.__version__)),flush=True)
assert Path(sys.executable).resolve()==Path(cfg['launch']['python']).resolve()
assert not os.path.lexists(root),'remote root occupied'
free=shutil.disk_usage(root.parent).free
print('CAPACITY '+json.dumps(dict(path=str(root.parent),observed=free,expected_minimum=cfg['free_bytes'])),flush=True)
assert free>=cfg['free_bytes']
assert os.getpriority(os.PRIO_PROCESS,0)==19
assert all(os.environ.get(k)=='1' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'))
reference=root.parent/'cl558_p2_01'
for role in ['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]:
    ref=reference/'truth_run_01'/(role+'.result.json')
    value=json.loads(ref.read_bytes());path=Path(value['path']).resolve()
    assert path.is_relative_to(reference.resolve()) and path.is_file()
    assert hashlib.sha256(path.read_bytes()).hexdigest()==value['sha256']
assert (reference/'truth_run_01/REPORT_CL286.md').is_file()
print('TRAINING_WATCH '+json.dumps(training_epoch_check(cfg)),flush=True)
print('READONLY_PRECONDITIONS_PASS',flush=True)
