"""Truth-free readiness checks and isolated, explicitly synthetic rehearsal. No model forwards."""
import contextlib
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import uuid

from cl286_runtime import Access, authenticated, checked, csv_rows, digest, load, now, resolved, save_new, write_json


def assert_clean_environment():
    for key in ('PYTHONPATH', 'CL286_TRACE'):
        if os.environ.get(key):
            raise ValueError('test environment forbidden: ' + key)
    if 'sitecustomize' in sys.modules:
        raise ValueError('sitecustomize is forbidden')


class TruthForbidden:
    calls = 0
    def __init__(self, *args, **kwargs):
        TruthForbidden.calls += 1
        raise AssertionError('development truth forbidden in preflight')


def nearest(path):
    p = Path(path).resolve()
    while not p.exists():
        parent = p.parent
        if parent == p:
            raise ValueError('no existing parent: ' + str(path))
        p = parent
    return p


def capacity(paths, evidence, minimum):
    evidence = Path(evidence).resolve()
    probe = evidence / ('write_probe_' + uuid.uuid4().hex + '.tmp')
    try:
        with probe.open('xb') as stream:
            stream.write(b'CL286 synthetic permission probe\n')
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        if probe.exists():
            probe.unlink()  # only the exact self-created file inside this exclusive directory
    out = []
    for target in paths:
        parent = nearest(target)
        st = parent.stat()
        disk = shutil.disk_usage(parent)
        sv = os.statvfs(parent) if hasattr(os, 'statvfs') else None
        writable = os.access(parent, os.W_OK)
        row = dict(target=str(target), existing=str(parent), filesystem=st.st_dev,
                   free_bytes=disk.free, free_inodes=None if sv is None else sv.f_favail,
                   writable=writable, probe_same_filesystem=st.st_dev == evidence.stat().st_dev,
                   minimum_free_bytes=minimum, write_probe_directory=str(evidence),
                   inode_note='statvfs f_favail' if sv is not None else 'not applicable: native Windows has no statvfs free-inode count')
        out.append(row)
        if disk.free < minimum or not writable or (sv is not None and sv.f_favail == 0):
            raise ValueError('capacity/permission failed: ' + json.dumps(row))
    return out


def desktop_checks(cfg, evidence, journal, report, query_power=True):
    paths = [evidence, Path(journal).parent, report]
    info = capacity(paths, evidence, cfg['desktop']['free_bytes'])
    power = []
    if query_power and os.name == 'nt':
        exe = str(Path(os.environ['SystemRoot']) / 'System32' / 'powercfg.exe')
        for args in (['/getactivescheme'], ['/query']):
            done = subprocess.run([exe] + args, capture_output=True)
            power.append(dict(command=[exe] + args, rc=done.returncode,
                              stdout=done.stdout.decode('utf-8', errors='replace'),
                              stderr=done.stderr.decode('utf-8', errors='replace')))
            if done.returncode:
                raise ValueError('read-only power configuration query failed')
    elif query_power:
        power.append({'fixture': 'non-Windows harness; native power settings tested separately'})
    return dict(g=info, j=power, power_changed=False,
                required_conditions='Stable power/network; no sleep, hibernate, reboot or unattended interruption during truth run.')


def validate_arrays(roles, arrays, side, wid, meta, noise=False, count=None, store=None):
    import numpy as np
    if side['window_id'] != wid:
        raise ValueError(wid + ': side window identity')
    traj, probs, top = (np.asarray(arrays[k]) for k in ('traj', 'probs', 'top1'))
    n = len(probs)
    if traj.dtype != np.dtype('float32') or probs.dtype != np.dtype('float32') or top.dtype != np.dtype('int16'):
        raise ValueError(wid + ': prediction dtype')
    if traj.ndim != 4 or traj.shape[:2] != (n, 6) or traj.shape[2] < 30 or traj.shape[3] < 2 or probs.shape != (n, 6) or top.shape != (n,):
        raise ValueError(wid + ': prediction shape')
    if not np.isfinite(traj).all() or not np.isfinite(probs).all():
        raise ValueError(wid + ': nonfinite prediction')
    if not np.array_equal(np.argmax(probs, axis=1), top):
        raise ValueError(wid + ': Top-1 differs from argmax')
    if np.any(np.abs(np.sum(probs.astype(np.float64), axis=1) - 1) > 1e-6):
        raise ValueError(wid + ': probability sum')
    if noise:
        if n != count or traj.shape[2:] != (30, 2):
            raise ValueError(wid + ': noise draw count/shape')
        return
    if store not in ('full', 'xy30') or traj.shape[2:] != ((60,5) if store == 'full' else (30,2)):
        raise ValueError(wid + ': ledger store/shape')
    for key, dtype in (('a_type','int8'), ('o_slot','int16'), ('i_index','int32')):
        if np.asarray(arrays[key]).shape != (n,) or np.asarray(arrays[key]).dtype != np.dtype(dtype):
            raise ValueError(wid + ': action dtype/shape ' + key)
    if np.count_nonzero(arrays['a_type'] == 0) != 1:
        raise ValueError(wid + ': expected one S0')
    if side['slot_ids'] != meta['slot_ids'] or side['cand_ids'] != meta['cand_ids']:
        raise ValueError(wid + ': slot/candidate identity')
    from cl131 import semantics
    want = list(semantics.enumerate_actions(side['slot_ids'], side['cand_ids']))
    actual = list(zip(arrays['a_type'].tolist(), arrays['o_slot'].tolist(), arrays['i_index'].tolist()))
    if actual != want:
        raise ValueError(wid + ': action identity/order')
    if roles.cfg['split'] == 'dev':
        if side['n_actions'] != n or side['checks']['T4_actions'] != n or side['checks']['T1_s0_path'] is not True:
            raise ValueError(wid + ': ledger side counts/checks')
        if side['checks']['T2_writebacks'] != sum(t == 1 for t,_,_ in want):
            raise ValueError(wid + ': deletion side count')
        for key in ('tensor_sha256', 'post_ids_sha256'):
            if len(side[key]) != n or any(not re.fullmatch('[0-9a-f]{64}', x) for x in side[key]):
                raise ValueError(wid + ': action side digests')


def decode_all(roles):
    import cl286_analysis as AN
    import numpy as np
    cache = AN.keyed(roles.common.read_jsonl(Path(roles.cache) / 'WINDOWS.jsonl'), 'cache WINDOWS')
    reference = roles.roster(AN.SEEDS[0])
    if set(cache) != set(reference):
        raise ValueError('cache/registered roster mismatch')
    metas = {}
    for wid, crow in cache.items():
        meta, arrays = roles.CB.load_window(roles.cache, crow)
        if meta['window_id'] != wid or (roles.cfg['split'] == 'dev' and not meta.get('h5_group')):
            raise ValueError(wid + ': cache identity/h5_group missing')
        roles.D.structure(dict(window_id=wid, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids']), meta,
                          {k: arrays[k] for k in ('feat_dist_t0_m', 'feat_cur_valid')})
        metas[wid] = meta
    records = dict(formal=0, noise=0, n2=0, cache=len(cache))
    for seed in AN.SEEDS:
        roster = roles.roster(seed)
        order = sorted(roster, key=AN.utf8)
        formal = roles.seed(seed)['ledger']
        rows = AN.keyed(roles.common.read_jsonl(Path(formal) / 'LEDGER.jsonl'), str(formal))
        header = load(Path(formal) / 'HEADER.json')
        if header['split'] != roles.cfg['split']:
            raise ValueError('formal split mismatch')
        if rows.keys() != roster.keys():
            raise ValueError('formal roster mismatch')
        for wid in order:
            arr, side = roles.L.load_shard(formal, rows[wid])
            validate_arrays(roles, arr, side, wid, metas[wid], store=header.get('store'))
            if rows[wid]['n_actions'] != len(arr['a_type']):
                raise ValueError(wid + ': formal index action count')
            records['formal'] += 1
        positive = {wid for wid in order if int(roster[wid]['L_w']) > 0}
        for method in AN.METHODS:
            for ai in range(len(roles.F.AMPS[method])):
                directory = roles.data / method / seed / str(ai)
                index = AN.keyed(roles.common.read_jsonl(directory / 'INDEX.jsonl'), str(directory))
                if index.keys() != positive:
                    raise ValueError('noise index support mismatch')
                for wi, wid in enumerate(order):
                    if wid not in positive:
                        continue
                    arr, side = roles.F.read_noise_shard(directory, index[wid])
                    k, lw = int(roster[wid]['n_occ']), int(roster[wid]['L_w'])
                    if (side['window_id'], str(side['seed']), side['method'], side['a'], side['w'], side['k'], side['L_w']) != (wid, seed, method, ai, wi, k, lw):
                        raise ValueError(wid + ': noise side identity')
                    validate_arrays(roles, arr, side, wid, metas[wid], True, k * lw)
                    records['noise'] += 1
        for eps in AN.EPS:
            ledger = roles.ledger_path(seed, eps)
            index = AN.keyed(roles.common.read_jsonl(ledger / 'LEDGER.jsonl'), str(ledger))
            header = load(ledger / 'HEADER.json')
            if index.keys() != roster.keys() or header['split'] != roles.cfg['split']:
                raise ValueError('N2 roster/split mismatch')
            for wid in order:
                arr, side = roles.L.load_shard(ledger, index[wid])
                validate_arrays(roles, arr, side, wid, metas[wid], store=header.get('store'))
                if index[wid]['n_actions'] != len(arr['a_type']):
                    raise ValueError(wid + ': N2 index action count')
                records['n2'] += 1
    return records


def synthetic_pair(roles, target, wid):
    import cl286_analysis as AN
    import numpy as np
    other = AN.SEEDS[(AN.SEEDS.index(target) + 1) % len(AN.SEEDS)]
    ledger = roles.seed(other)['ledger']
    if not hasattr(roles, '_teacher_indexes'):
        roles._teacher_indexes = {}
    if other not in roles._teacher_indexes:
        roles._teacher_indexes[other] = roles.L._ledger_rows(ledger)
    rows = roles._teacher_indexes[other]
    arr, _ = roles.L.load_shard(ledger, rows[wid])
    s0 = np.flatnonzero(arr['a_type'] == 0)
    if len(s0) != 1:
        raise ValueError('synthetic teacher needs one formal S0')
    j = int(s0[0])
    return arr['traj'][j, int(arr['top1'][j]), :30, :2].copy(), np.ones(30, dtype=bool)


def scoring_parity(roles):
    import cl286_analysis as AN
    import numpy as np
    evidence = {}
    for seed in AN.SEEDS:
        formal = roles.seed(seed)['ledger']
        index = roles.L._ledger_rows(formal)
        maximum, n = 0., 0
        for wid, window in roles.roster(seed).items():
            if not int(window['L_w']):
                continue
            arrays, side = roles.L.load_shard(formal, index[wid])
            gt, mask = synthetic_pair(roles, seed, wid)
            s0 = int(np.flatnonzero(arrays['a_type'] == 0)[0])
            noise = {k: arrays[k][s0:s0+1] for k in ('traj', 'probs', 'top1')}
            # The comparison is J0 only; a single synthetic draw avoids evaluating eight full grids here.
            a = AN.score_draws(roles.ES, arrays, noise, gt, mask)[0]
            _, b = roles.SC.score_window(roles.ES, arrays, side, gt, mask)
            delta = abs(a - b['J_S0_mm'])
            maximum, n = max(maximum, delta), n + 1
            if not np.isfinite(delta) or delta > 1e-6:
                raise ValueError(seed + ': synthetic scorer J0 disagreement')
        evidence[seed] = dict(windows=n, max_abs_difference_mm=maximum,
                              historical_scorer=roles.cfg.get('historical_scoring', {}).get(seed, '查不到'))
    return evidence


def hdf5_probe(directory):
    import h5py
    import numpy as np
    path = Path(directory) / 'synthetic_handle.h5'
    with h5py.File(path, 'x') as f:
        f.create_dataset('synthetic_pattern', data=np.arange(32, dtype=np.int32))
    expected = digest(path)
    class Toy:
        def __init__(self):
            self.gate = {'split': 'synthetic'}
            self.f = h5py.File(path, 'r')
    receipt = dict(opens=0, gets=0, closes=0)
    access = Access(Toy, receipt, [], expected)
    try:
        access.acquire()
        access.finish()
    finally:
        access.close()
    return dict(expected=expected, observed=receipt['observed_h5_sha256'], h5py=h5py.__version__,
                counts=receipt, scope='operator-created synthetic file; no research data')


def module_identity(roles):
    old_sys_path = list(sys.path)
    D = roles.C.load_cl152(roles.paths['desc'])
    if D.SC is not roles.SC:
        raise ValueError('CL152 SC is not roles.SC')
    resolved(D.SC, Path(roles.paths['cl131_root']) / 'cl131/scoring.py')
    old = roles.SC.H5Truth
    try:
        roles.SC.H5Truth = TruthForbidden
        if D.SC.H5Truth is not TruthForbidden:
            raise ValueError('CL152 did not observe the sentinel')
    finally:
        roles.SC.H5Truth = old
    X = roles.W.load_original(roles.paths['cross'])
    cross_D = X.load_cl152(roles.paths['cross_desc'])
    if cross_D.SC is not roles.SC:
        raise ValueError('CL168 SC module identity')
    resolved(cross_D, roles.paths['cross_desc'])
    si = cross_D.load_stat_inference(roles.paths['cross_stat'])
    resolved(si, roles.paths['cross_stat'])
    from cl286_runtime import load_module
    old_reference = sys.modules['reference_predictors']
    try:
        load_module('reference_predictors', Path(roles.paths['cross_scorer']) / 'reference_predictors.py')
        scorer = cross_D.SC.load_ego_scorer(roles.paths['cross_scorer'])
        resolved(scorer, Path(roles.paths['cross_scorer']) / 'ego_scorer.py')
        resolved(sys.modules['reference_predictors'], Path(roles.paths['cross_scorer']) / 'reference_predictors.py')
        return dict(cl152_sc=D.SC.__file__, cross_desc=cross_D.__file__, cross_stat=si.__file__,
                    cross_scorer=scorer.__file__, reference=sys.modules['reference_predictors'].__file__)
    finally:
        sys.modules['reference_predictors'] = old_reference
        sys.path[:] = old_sys_path


def remote_capacity(roles, directory):
    import cl286_analysis as AN
    paths = [roles.paths['run']]
    for seed in AN.SEEDS:
        for eps in AN.EPS:
            paths += [roles.share(seed, eps) / name for name in ('scoring', 'desc', 'staging', 'authorized-out', 'out')]
    return capacity(paths, directory, roles.cfg['free_bytes'])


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


def preflight_journal(run_id, session=None):
    from cl286_truth import FileJournal
    if session is None:
        raise ValueError('preflight requires a file-transport session')
    return FileJournal(session).preflight(run_id)


def run_preflight(auth_args, run_id=None, create_roles=None, destination=None, journal=preflight_journal,
                  continuing=False, session=None):
    import cl286_analysis as AN
    from cl286_roles import Roles
    from cl286_truth import atomic_record, atomic_bytes, document_bytes, replace_report, run_identity, no_role_attempt, AcknowledgementTimeout
    create_roles = create_roles or Roles
    TruthForbidden.calls = 0
    run_id = run_id or time.strftime('%Y%m%dT%H%M%S') + '-' + str(time.time_ns())
    if not re.fullmatch('[A-Za-z0-9_-]+', run_id):
        raise ValueError('invalid preflight id')
    directory = Path(destination) if destination else Path(__file__).resolve().parent.parent / 'preflight_runs' / run_id
    if session is None and not continuing:
        directory.mkdir(parents=True, exist_ok=False)
    elif not directory.is_dir():
        raise ValueError('preflight continuation directory missing')
    identity = run_identity(auth_args, run_id, True)
    identity_path = directory / 'preflight.identity.json'
    if continuing:
        if identity_path.exists() and load(identity_path) != identity:
            raise ValueError('preflight continuation identity missing or different')
        if not identity_path.exists():
            no_role_attempt(directory, identity)
    atomic_record(identity_path, identity)
    report = dict(kind='PRECHECK — SYNTHETIC, NOT STUDY RESULTS', id=run_id, started=now(),
                  development_h5_opens=0, development_gets=0, checks={}, passed=False)
    roles, old = None, None
    current = 'a'
    def save_check(key, value):
        path = directory / (key + '.json')
        if path.exists():
            old_body = path.read_bytes()
            atomic_bytes(directory / 'check_history' / (key + '.' + hashlib.sha256(old_body).hexdigest() + '.json'), old_body)
        atomic_record(path, value, replace=True)
    def step(key, call):
        nonlocal current
        current = key
        path = directory / (key + '.json')
        if continuing and path.exists():
            prior = load(path)
            if prior.get('identity') != identity:
                raise ValueError('cached preflight step identity differs: ' + key)
            if prior['status'] == '通过':
                report['checks'][key] = prior
                return prior['evidence']
            if prior['status'] != '等待训练结束' and not (key == 'i' and prior['status'] == '应答超时'):
                raise ValueError('genuinely failed preflight step cannot be continued: ' + key)
        if session is not None:
            session.phase = 'preflight ' + key
        start = time.monotonic()
        result = call()
        report['checks'][key] = dict(status='通过', seconds=time.monotonic()-start, evidence=result, identity=identity)
        save_check(key, report['checks'][key])
        return result
    try:
        cfg, binding, manifest = authenticated(*auth_args)
        if continuing:
            for item in binding['files'].values():
                checked(item['path'], item['sha256'])
        if create_roles is Roles:
            if cfg['split'] != 'dev' or Path(cfg['launch']['python']).resolve() != Path(sys.executable).resolve():
                raise ValueError('production preflight interpreter/split differs')
            resolved(AN, Path(__file__).with_name('cl286_analysis.py'))
        roles = create_roles(cfg, binding)
        old = roles.SC.H5Truth
        roles.SC.H5Truth = TruthForbidden
        roles.factory = TruthForbidden
        def prepare():
            roles.prepare()
            if shutil.disk_usage(directory).free < cfg['free_bytes']:
                raise ValueError('insufficient free space before truth access')
            db = AN.DayBundle(roles.SI, roles.city, [r['vehicle_day'] for r in roles.roster(AN.SEEDS[0]).values()])
            gate = load(checked(cfg['gate_v']['path'], cfg['gate_v']['sha256']))
            if gate['passed'] is not True or gate['unequal_shards'] != 0:
                raise ValueError('gate V failed')
            stat = os.stat(roles.paths['h5'])
            return dict(manifest=manifest, day_index_sha256=db.bundle.sha256,
                        development_h5_stat_only=dict(bytes=stat.st_size), gates='verified', seal='all files hashed')
        step('a', prepare)
        step('b', roles.late_checks)
        step('c', lambda: decode_all(roles))
        step('d', lambda: scoring_parity(roles))
        def perform_probe():
            target = directory / 'e_attempts' / (str(time.time_ns()) + '-' + uuid.uuid4().hex)
            target.mkdir(parents=True)
            return hdf5_probe(target)
        step('e', perform_probe)
        step('f', lambda: module_identity(roles))
        step('g', lambda: remote_capacity(roles, directory))
        def perform_rehearsal():
            target = directory
            if session is not None or continuing:
                parent = directory / 'h_attempts'
                parent.mkdir(exist_ok=True)
                target = parent / (str(time.time_ns()) + '-' + uuid.uuid4().hex)
                target.mkdir()
            value = rehearsal(auth_args, cfg, binding, target, create_roles)
            value['rehearsal_directory'] = str(target / 'rehearsal')
            return value
        step('h', perform_rehearsal)
        desktop = step('i', lambda: journal(run_id))
        if desktop.get('desktop_checks_passed') is not True or not re.fullmatch('[0-9a-f]{64}', desktop.get('desktop_sha256','')):
            current = 'j'
            raise ValueError('desktop evidence not confirmed')
        report['checks']['j'] = dict(status='通过', identity=identity, evidence=dict(file='desktop.json',sha256=desktop['desktop_sha256'],
                                           mode='controller read-only power query; no power changes',desktop_capacity='passed'))
        save_check('j', report['checks']['j'])
        if TruthForbidden.calls:
            raise ValueError('truth sentinel was invoked')
        report['passed'] = True
    except BaseException as exc:
        paused = current == 'h' and getattr(exc, 'training_pause', False)
        timed_out = current == 'i' and isinstance(exc, AcknowledgementTimeout)
        report['checks'][current] = dict(status='等待训练结束' if paused else '应答超时' if timed_out else '失败', error=f'{type(exc).__name__}: {exc}', identity=identity)
        report['paused_training'] = paused
        save_check(current, report['checks'][current])
        raise
    finally:
        if roles is not None and old is not None:
            roles.SC.H5Truth = old
        report['ended'] = now()
        report['truth_sentinel_calls'] = TruthForbidden.calls
        for key in 'abcdefghij':
            report['checks'].setdefault(key, dict(status='未执行：先前步骤停止'))
        replace_report(directory / 'PREFLIGHT.json', document_bytes(report).decode('utf-8'))
        replace_report(directory / 'PREFLIGHT_REPORT_CL286.md', '# CL286 preflight — synthetic, not results\n\n' +
                 json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    return report


def rehearsal_roles(cfg, binding, directory, create_roles, originals=None):
    """Only the truth source and isolated output/scalar inputs differ; prediction files stay read-only."""
    from types import SimpleNamespace
    import cl286_analysis as AN
    roles = create_roles(cfg, copy.deepcopy(binding))
    roles.output_data = Path(directory) / 'synthetic_outputs'
    roles.synthetic = True
    seed = AN.SEEDS[0]
    if originals is not None:
        roles.binding['seeds'][seed].update(originals)
    class SyntheticTruth:
        def __init__(inner, split, h5_path, cache, purpose='scoring', unlock=None):
            if (split, h5_path, cache, purpose) != (cfg['split'], roles.paths['h5'], roles.cache, 'scoring'):
                raise ValueError('synthetic call arguments differ from production')
            inner.gate = roles.common.check_split(split, purpose, unlock)
            inner.f = SimpleNamespace(close=lambda: None)
        def synthetic_identity(inner):
            return cfg['h5_sha256']  # synthetic identity only, never measured against the development file
        def get(inner, wid):
            pair = synthetic_pair(roles, seed, wid)
            roles.latest = pair  # visible only to the constructed fixture's reuse oracle
            return pair
    roles.factory = SyntheticTruth
    return roles


def synthetic_originals(roles, directory):
    import cl286_analysis as AN
    seed = AN.SEEDS[0]
    dest = Path(directory) / 'synthetic_original'
    teacher = roles.factory(*roles.open_args(seed))
    try:
        roles.SC.score_ledger(roles.seed(seed)['ledger'], roles.cache, teacher, roles.paths['scorer'], str(dest / 'score'))
    finally:
        teacher.f.close()
    # Real J_S0/H are not valid baselines for a synthetic teacher. Use the unchanged scorer/aggregator
    # to create disposable baseline scalar tables; they are never bound as research inputs or results.
    actions, windows = (dest / 'score' / (name + '.csv') for name in ('actions', 'windows'))
    rows = list(csv_rows(windows))
    for row in rows:
        row['H_w_mm'] = float(row['H_w_mm'])
        row['max_G_del_mm'] = max(0., float(row['max_G_del_mm'])) if int(row['L_w']) else 0.
    h = roles.D.agg(roles.ES, rows, 'H_w_mm')['total']
    hd = roles.D.agg(roles.ES, rows, 'max_G_del_mm')['total']
    t1 = dest / 'T1_B1.csv'
    save_new(t1, 'item,metric,stratum,stat,value\nH (oracle headroom),Top-1 ADE,all,day-equal mean,' + str(h) +
             '\nH^del (policy-legal deletion oracle),Top-1 ADE,all,day-equal mean,' + str(hd) + '\n')
    listing = dest / 'expected.txt'
    save_new(listing, ''.join(f'{digest(p)}  {p}\n' for p in (actions, windows)))
    return dict(actions=str(actions), windows=str(windows), t1=str(t1),
                actions_spec=f'list::{listing}::{actions}', windows_spec=f'list::{listing}::{windows}')


def rehearsal_worker(auth_args, directory, create_roles, kind, originals, pipe=None):
    """Fresh spawned process for each measured role, so ru_maxrss is a per-role high-water mark."""
    import functools
    import resource
    import cl286_analysis as AN
    from cl286_truth import run_role
    begin, result = time.monotonic(), {}
    def inventory():
        return sum(p.stat().st_size for p in Path(directory).rglob('*') if p.is_file())
    before = inventory()
    make = functools.partial(rehearsal_roles, directory=directory, create_roles=create_roles, originals=originals)
    try:
        if kind == 'baseline':
            cfg, binding, _ = authenticated(*auth_args)
            result = dict(originals=synthetic_originals(make(cfg, binding), directory), status='completed')
        elif kind == 'CL168':
            cfg, binding, _ = authenticated(*auth_args)
            roles = make(cfg, binding)
            base = roles.share(AN.SEEDS[0], AN.EPS[0])
            roles.cross_guard(roles.seed(AN.SEEDS[0]), base)
            if not (base / 'desc/T1_B1.csv').exists():
                raise ValueError('CL168 not writable: synthetic CL152 pre-write stop left no T1')
            roles.cross(AN.SEEDS[0], AN.EPS[0])
            result = dict(status='completed', development_h5_opens=0, development_gets=0)
        else:
            class Collect:
                def send(self, pair):
                    result.update(receipt=pair[0], status=pair[0]['status'])
                    pipe.send(pair)  # same full A result serialization/IPC as the production child
                def close(self):
                    pipe.close()
            run_role(Collect(), auth_args, make, kind, AN.SEEDS[0], None if kind == 'A1' else AN.EPS[0], directory,
                     synthetic_root=Path(directory))
    except BaseException as exc:
        result.update(status='stopped', error=f'{type(exc).__name__}: {exc}')
    finally:
        if pipe is not None:
            pipe.close()
        result.update(seconds=time.monotonic()-begin, peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
                      written_bytes=max(0, inventory()-before), kind='合成，不是结果', role=kind)
        write_json(Path(directory) / (kind + '.resources.json'), result)


def rehearsal(auth_args, cfg, binding, directory, create_roles):
    import multiprocessing
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        if os.environ.get(key) != '1':
            raise ValueError('synthetic rehearsal needs single-thread BLAS: ' + key)
    if os.getpriority(os.PRIO_PROCESS, 0) < 19:
        raise ValueError('synthetic rehearsal needs nice 19')
    directory = Path(directory) / 'rehearsal'
    directory.mkdir(exist_ok=False)
    save_new(directory / 'SYNTHETIC_NOT_RESULTS.txt', '合成，不是结果。Other-seed S0 Top-1 teacher; no development truth.\n')
    ctx, results, originals, monitor = multiprocessing.get_context('spawn'), {}, None, []
    try:
        for kind in ('baseline', 'A1', 'B1', 'C1', 'CL168'):
            monitor.append(training_epoch_check(cfg))
            receive, send = ctx.Pipe(duplex=False) if kind in ('A1','B1','C1') else (None,None)
            process = ctx.Process(target=rehearsal_worker, args=(auth_args, directory, create_roles, kind, originals, send))
            process.start()
            if send is not None:
                send.close()
            transferred, next_check = False, time.monotonic() + 5
            try:
                while process.is_alive():
                    if receive is not None and not transferred and receive.poll(.1):
                        receipt, payload = receive.recv()
                        del payload
                        transferred = True
                    process.join(timeout=.1)
                    if time.monotonic() >= next_check:
                        monitor.append(training_epoch_check(cfg))
                        next_check = time.monotonic() + 5
                if receive is not None and not transferred and receive.poll():
                    receipt, payload = receive.recv()
                    del payload
                    transferred = True
            except BaseException:
                if process.is_alive():
                    process.terminate()  # Only this task's own synthetic child. Never signal the training process.
                process.join()
                raise
            finally:
                if receive is not None:
                    receive.close()
            if receive is not None and not transferred:
                raise ValueError('synthetic role receipt/result IPC missing: ' + kind)
            path = directory / (kind + '.resources.json')
            if process.exitcode or not path.exists():
                raise ValueError(f'synthetic {kind} child exited {process.exitcode}')
            results[kind] = load(path)
            status = results[kind]['status']
            if kind == 'baseline':
                originals = results[kind].get('originals')
            if status != 'completed':
                error = results[kind].get('error', results[kind].get('receipt', {}).get('error', 'unknown'))
                # Only explicit synthetic pre-write support stops are allowed by the dispatch.
                allowed = ((kind == 'C1' and 'CL152 pre-write stop:' in error) or
                           (kind == 'CL168' and ('CL168 pre-write stop:' in error or 'synthetic CL152 pre-write stop' in error)))
                if not allowed:
                    raise ValueError(f'synthetic {kind} failed: {error}')
                results[kind]['allowed_synthetic_prewrite_stop'] = True
        complete = all(results[k]['status'] == 'completed' for k in ('A1', 'B1', 'C1', 'CL168'))
        estimate = sum(results[k]['seconds'] * n for k, n in (('A1', 3), ('B1', 6), ('C1', 6), ('CL168', 6)))
        import resource
        parent_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
        return dict(roles=results, estimated_15_access_seconds=estimate if complete else None,
                    measured_extrapolation_lower_bound_seconds=estimate,
                    preflight_parent_peak_rss_bytes=parent_rss,
                    estimated_peak_rss_bytes=parent_rss + max(r['peak_rss_bytes'] for r in results.values()),
                    estimated_output_bytes=sum(results[k]['written_bytes']*n for k,n in (('A1',3),('B1',6),('C1',6),('CL168',6))),
                    estimate_limit='Synthetic teacher and CPU timings; no H5 latency; full estimate unavailable if a guard stops.',
                    development_h5_opens=0, development_gets=0,
                    teacher='cyclic next seed formal S0 Top-1 trajectory; mask all ones',
                    baseline_difference='Synthetic original scalar tables, using unchanged scoring/aggregation, replace truth-dependent J_S0/H/T1 for rehearsal only.')
    finally:
        files = [dict(path=str(p), bytes=p.stat().st_size) for p in sorted(directory.rglob('*')) if p.is_file()]
        write_json(directory / 'FILES_FOR_LATER_DELETION.json', files)
        write_json(directory / 'training_monitor.json', monitor)
