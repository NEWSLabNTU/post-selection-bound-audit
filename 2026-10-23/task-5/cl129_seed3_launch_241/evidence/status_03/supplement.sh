
sec "status_03 supplemental read-only snapshot"
"$PYX" -B -I -S - <<'STATUS03_PY'
import pathlib, json, time, datetime, hashlib, re

def tail_snapshot(path, limit):
    with path.open('rb') as f:
        st = __import__('os').fstat(f.fileno())
        start = max(0, st.st_size-limit)
        f.seek(start)
        data = f.read(st.st_size-start)
    cut = data.find(b'\n')+1 if start else 0
    full = data[cut:]
    if not full.endswith(b'\n'):
        full = full[:full.rfind(b'\n')+1]
    rows = [json.loads(x) for x in full.splitlines() if x.strip()]
    return rows, {'path':str(path), 'file_size_at_open':st.st_size, 'mtime_ns':st.st_mtime_ns, 'read_offset':start, 'read_length':len(data), 'read_sha256':hashlib.sha256(data).hexdigest()}

def one(seed, task):
    base = pathlib.Path('/home/thsxw/unitraj_formal/runtime') / task / ('formal-s%d-v1' % seed)
    sl, = base.rglob('step_log_rank0.jsonl')
    tl, = base.rglob('timing_rank0.jsonl')
    sample_wall = time.time()
    sample_mono = time.perf_counter()
    srows, smeta = tail_snapshot(sl, 131072)
    trows, tmeta = tail_snapshot(tl, 8388608)
    cutoff = sample_mono-1800
    window = [r for r in trows if cutoff < r['end_s'] <= sample_mono]
    previous = [r for r in trows if r['end_s'] <= cutoff]
    covered = bool(previous)
    n = len(window)
    total_samples = sum(r['samples'] for r in window)
    total_batch_seconds = sum(r['before_batch_s']+r['batch_s'] for r in window)
    latest_step = srows[-1]
    paths = list(base.rglob('epoch=*.ckpt'))
    cp = max(paths, key=lambda p:int(re.search(r'epoch=(\d+)', p.name).group(1))) if paths else None
    cpinfo = None
    lp, = base.rglob('RUN_LINEAGE.jsonl')
    lb = lp.read_bytes()
    lrows = [json.loads(x) for x in lb.splitlines() if x.strip()]
    if cp:
        before = cp.stat()
        h = hashlib.sha256()
        with cp.open('rb') as f:
            for chunk in iter(lambda:f.read(1048576), b''):
                h.update(chunk)
        after = cp.stat()
        epoch = int(re.search(r'epoch=(\d+)', cp.name).group(1))
        matching = [r for r in lrows if r.get('kind') == 'checkpoint_complete' and r.get('checkpoint_path') == str(cp)]
        cpinfo = {'path':str(cp), 'epoch':epoch, 'sha256':h.hexdigest(), 'size':before.st_size, 'stable_while_hashing':(before.st_size,before.st_mtime_ns)==(after.st_size,after.st_mtime_ns), 'lineage_records':matching, 'lineage_match':len(matching)==1 and matching[0]['checkpoint_sha256']==h.hexdigest() and matching[0]['epoch']==epoch}
    complete = [r for r in lrows if r.get('kind')=='checkpoint_complete']
    ratios = sorted(set(r['global_step']//r['epoch'] for r in complete if r.get('epoch') and r['global_step']%r['epoch']==0))
    per_epoch = ratios[0] if len(ratios)==1 and all(r['global_step']==r['epoch']*ratios[0] for r in complete) else None
    terminal = pathlib.Path('/home/thsxw/unitraj_formal/code') / task / 'job/terminal.json'
    terminal_data = json.loads(terminal.read_text()) if terminal.exists() else None
    speed = {'window_seconds':1800, 'window_covered':covered, 'window_end_unix':sample_wall, 'window_end_perf_counter':sample_mono, 'steps':n, 'samples':total_samples, 'wall_s_per_step':1800/n if n and covered else None, 'wall_samples_per_s':total_samples/1800 if covered else None, 'mean_recorded_step_s':total_batch_seconds/n if n else None, 'latest_timing_age_s':sample_mono-trows[-1]['end_s'], 'boundary_before':previous[-1] if previous else None, 'rows':window}
    remaining = max(0,100*per_epoch-latest_step['global_step']) if per_epoch else None
    eta = sample_wall+remaining*1800/n if covered and n and remaining is not None else None
    return {'seed':seed,'sample_time_utc':datetime.datetime.fromtimestamp(sample_wall,datetime.timezone.utc).isoformat(),'latest_step':latest_step,'step_snapshot':smeta,'timing_snapshot':tmeta,'speed_30m':speed,'latest_checkpoint':cpinfo,'checkpoint_count':len(paths),'lineage_path':str(lp),'lineage_sha256':hashlib.sha256(lb).hexdigest(),'lineage_rows':lrows,'steps_per_epoch_verified_from_lineage':per_epoch,'terminal':terminal_data,'remaining_steps_to_100_epochs':remaining,'eta_100_epochs_unix_estimate':eta}

for seed, task in [(20261008,'task_CL129_formal_s20261008'),(20261007,'task_CL125_formal_s20261007')]:
    try:
        result=one(seed,task)
        print('STATUS03_JSON '+json.dumps(result,sort_keys=True))
    except Exception as exc:
        print('STATUS03_ERROR '+json.dumps({'seed':seed,'error':repr(exc)}))
STATUS03_PY
sec "status_03 supplemental end"
