"""CL v0.82 server side, read-only (stdin to <bound python> -B -; run_cl82.py prepends PAYLOAD_B64).
Every path comes from the payload; the command line carries no product path.
Order, every mode:
  1. nvidia-smi first; identity; server clock (CST); interpreter record (sys.executable, version, flags, sys.path,
     numpy / h5py versions, pickle protocols, every module __file__).  A missing dependency stops (nothing installed).
  2. Preflight: ledger only by RPC `status` (no ACTIVE reservation); /proc scan (no writer / driver process of this
     project); bound source files SHA-checked; dev-v1 product dir tree_state via the bound cross_stage_ledger
     (81af7620) must equal c9257f7b and no process may reference the product dir.  Any problem: stop before reading.
  3. Mode R1: stat + SHA-256 of every object before its content is processed; native.log raw bytes (zlib) shipped;
     provenance.jsonl rows; file_list.pkl keys and h5_path values; every H5 shard opened h5py mode 'r', every group's
     scenario_id / center_objects_id and dataset-name signature; stat after, tree_state after.
     Mode R2: the 2,915 manifest scenes, each stat before / read bytes / SHA against the manifest / stat after, then a
     restricted pickle load of those same bytes; per-scene time-axis checks; the original
     eligibility_v1_0_1.ego_evaluation_eligibility (0de57301, executed from the SHA-checked payload bytes) on the
     window derived from the bound read config.
Nothing is opened for writing; no ledger call other than `status`; no process is started except nvidia-smi / id /
hostname / date; nothing is killed, signalled, renamed or deleted."""
import base64
import hashlib
import io
import json
import os
import pickle
import socket
import stat
import subprocess
import sys
import threading
import time
import types
import zlib

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
LOCK = threading.Lock()
PHASE = {'name': 'start', 'detail': None}


def jsonable(o):
    if hasattr(o, 'tolist'):
        return o.tolist()
    if hasattr(o, 'item'):
        return o.item()
    if isinstance(o, (set, frozenset)):
        return sorted(o, key=str)
    if isinstance(o, bytes):
        return o.decode('utf-8', 'replace')
    return repr(o)


def emit(kind, **kw):
    line = json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=jsonable) + '\n'
    with LOCK:
        sys.stdout.write(line)
        sys.stdout.flush()


def heartbeat(stop):
    t0 = time.time()
    while not stop.wait(60):
        try:
            emit('heartbeat', elapsed_seconds=round(time.time() - t0), phase=PHASE['name'], detail=PHASE['detail'])
        except Exception:
            return


def run(cmd, timeout=120):
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'cmd': cmd, 'returncode': cp.returncode, 'stdout': cp.stdout[-20000:], 'stderr': cp.stderr[-4000:]}
    except Exception as exc:
        return {'cmd': cmd, 'error': repr(exc)}


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    done = 0
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(8 << 20), b''):
            h.update(block)
            done += len(block)
            PHASE['detail'] = {'path': path, 'bytes_hashed': done}
    return h.hexdigest()


def read_bytes(path):
    with open(path, 'rb') as handle:
        return handle.read()


def stat_rec(path):
    st = os.lstat(path)
    return {'size': st.st_size, 'mtime_ns': st.st_mtime_ns, 'ino': st.st_ino, 'dev': st.st_dev,
            'ctime_ns': st.st_ctime_ns, 'mode': oct(st.st_mode), 'is_link': stat.S_ISLNK(st.st_mode)}


def stat_key(rec):
    return (rec['size'], rec['mtime_ns'], rec['ino'])


def listing(root):
    out = {}
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for n in sorted(dirs) + sorted(names):
            p = os.path.join(base, n)
            out[os.path.relpath(p, root)] = stat_rec(p)
    return out


ALLOWED_GLOBALS = {('builtins', n) for n in ('set', 'frozenset', 'complex', 'slice', 'bytearray', 'range', 'object',
                                             'int', 'float', 'str', 'bool', 'bytes', 'list', 'dict', 'tuple')}
ALLOWED_GLOBALS |= {('collections', 'OrderedDict'), ('collections', 'defaultdict'), ('copyreg', '_reconstructor'),
                    ('_codecs', 'encode')}


class RecordingUnpickler(pickle.Unpickler):
    """pickle.Unpickler that records every global and refuses anything outside numpy / a few builtins."""

    def __init__(self, handle, seen):
        super().__init__(handle)
        self.seen = seen

    def find_class(self, module, name):
        self.seen.add((module, name))
        if module == 'numpy' or module.startswith('numpy.') or (module, name) in ALLOWED_GLOBALS:
            return super().find_class(module, name)
        raise pickle.UnpicklingError('global not allowed: %s.%s' % (module, name))


def load_pickle(data, seen):
    return RecordingUnpickler(io.BytesIO(data), seen).load()


def pickle_protocol(data):
    return data[1] if len(data) > 1 and data[0] == 0x80 else None


def module_from_bytes(name, data, want_sha, path_label):
    """Execute SHA-checked source bytes as module `name` (registered first: dataclasses look it up)."""
    if sha_bytes(data) != want_sha:
        raise ValueError('%s SHA %s differs from %s' % (name, sha_bytes(data), want_sha))
    module = types.ModuleType(name)
    module.__file__ = path_label
    sys.modules[name] = module
    exec(compile(data, path_label, 'exec'), module.__dict__)
    return module


def interpreter_record():
    rec = {'sys_executable': sys.executable, 'realpath': os.path.realpath(sys.executable), 'sys_version': sys.version,
           'sys_prefix': sys.prefix, 'sys_base_prefix': sys.base_prefix, 'sys_path': list(sys.path),
           'flags': {k: getattr(sys.flags, k) for k in ('dont_write_bytecode', 'isolated', 'no_site', 'ignore_environment',
                                                        'no_user_site', 'safe_path') if hasattr(sys.flags, k)},
           'dont_write_bytecode': sys.dont_write_bytecode,
           'env_python_vars': {k: v for k, v in os.environ.items() if k.startswith('PYTHON')},
           'pickle': {'HIGHEST_PROTOCOL': pickle.HIGHEST_PROTOCOL, 'DEFAULT_PROTOCOL': pickle.DEFAULT_PROTOCOL},
           'cwd': os.getcwd(), 'pid': os.getpid()}
    problems, modules = [], {}
    for name in ('numpy', 'h5py'):
        try:
            mod = __import__(name)
            modules[name] = {'version': getattr(mod, '__version__', None), 'file': getattr(mod, '__file__', None)}
        except Exception as exc:
            modules[name] = {'error': repr(exc)}
            problems.append('dependency %s missing: %r (nothing installed)' % (name, exc))
    if 'h5py' in modules and 'error' not in modules['h5py']:
        import h5py
        modules['h5py']['hdf5_version'] = h5py.version.hdf5_version
    for name in ('pickle', 'json', 'hashlib', 'zlib', 'base64', 'socket', 'io', 'subprocess', 'threading', 'types'):
        modules[name] = {'file': getattr(sys.modules.get(name), '__file__', None)}
    prefix = os.path.realpath(sys.prefix)
    for name in ('numpy', 'h5py'):
        f = modules[name].get('file')
        if f and not os.path.realpath(f).startswith(prefix + os.sep):
            problems.append('%s loaded from %s, outside the interpreter prefix %s' % (name, f, prefix))
    if os.path.realpath(sys.executable) != os.path.realpath(PAYLOAD['python']):
        problems.append('interpreter %s is not the bound %s' % (sys.executable, PAYLOAD['python']))
    rec['modules'] = modules
    return rec, problems


def status_rpc(endpoint):
    """RPC `status` only (the op is fixed here)."""
    sock = socket.socket(socket.AF_UNIX if endpoint['kind'] == 'unix' else socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(60)
    try:
        sock.connect(endpoint['path'] if endpoint['kind'] == 'unix' else (endpoint.get('host', '127.0.0.1'), int(endpoint['port'])))
        sock.sendall((json.dumps({'op': 'status'}, sort_keys=True) + '\n').encode('utf-8'))
        with sock.makefile('rb') as handle:
            return json.loads(handle.readline(64 * 1024 * 1024).decode('utf-8'))
    finally:
        sock.close()


def proc_scan():
    """Every process whose command line names the project root.  Only two kinds are not writers: this script's own
    parent shell (pid == getppid, `sh -c <python> -B -`) and the ledger daemon serving the status endpoint
    (`.../production_entry.py --config <cfg> serve`).  Any other project process counts as a writer / job."""
    me, parent = os.getpid(), os.getppid()
    project, writers = [], []
    for name in os.listdir('/proc'):
        if not name.isdigit() or int(name) == me:
            continue
        try:
            cmd = open('/proc/%s/cmdline' % name, 'rb').read().replace(b'\0', b' ').decode('utf-8', 'replace').strip()
            uid = os.stat('/proc/%s' % name).st_uid
        except OSError:
            continue
        if PAYLOAD['project_root'] in cmd:
            hits = [w for w in PAYLOAD['watch_names'] if w in cmd]
            words = cmd.split()
            if int(name) == parent and cmd == 'sh -c %s -B -' % PAYLOAD['python']:
                role = 'own_parent_shell'
            elif (len(words) == 6 and words[1] == '-B' and words[2].endswith('/production_entry.py')
                  and words[3] == '--config' and words[5] == 'serve'):
                role = 'ledger_daemon_serve'
            else:
                role = 'other_project_process'
            row = {'pid': int(name), 'uid': uid, 'cmdline': cmd[:2000], 'watch_hits': hits, 'role': role}
            project.append(row)
            if role == 'other_project_process':
                writers.append(row)
    return project, writers


def preflight():
    P = PAYLOAD
    problems, info = [], {}
    try:
        resp = status_rpc(P['endpoint'])
        rows = (resp.get('result') or {}).get('reservations') or []
        info['ledger'] = {'ok': resp.get('ok'), 'reservation_count': len(rows),
                          'states': {s: sum(1 for r in rows if r.get('state') == s) for s in sorted({str(r.get('state')) for r in rows})},
                          'active': [r for r in rows if r.get('state') == 'ACTIVE'],
                          'held': [r for r in rows if r.get('state') == 'HELD'],
                          'dev_v1_row': next((r for r in rows if r.get('token') == P['dev_token']), None),
                          'result_keys': sorted((resp.get('result') or {}).keys())}
        if resp.get('ok') is not True:
            problems.append('ledger status not ok')
        if info['ledger']['active']:
            problems.append('ACTIVE reservation(s) present: %s' % [r.get('token') for r in info['ledger']['active']])
        row = info['ledger']['dev_v1_row']
        if not row or row.get('state') != 'CLOSED_RESIDUAL':
            problems.append('dev-v1 ledger row state %s, want CLOSED_RESIDUAL' % (row and row.get('state')))
    except Exception as exc:
        problems.append('ledger status RPC failed: %r' % exc)

    project, writers = proc_scan()
    info['project_processes'], info['writer_processes'] = project, writers
    if writers:
        problems.append('writer / driver process(es) of this project present: %s' % [w['pid'] for w in writers])

    info['bound_sources'] = {}
    for label, item in sorted(P['bound_sources'].items()):
        try:
            got = sha_file(item['path'])
            info['bound_sources'][label] = {'path': item['path'], 'sha256': got, 'want': item['sha256'], 'ok': got == item['sha256']}
            if got != item['sha256']:
                problems.append('bound source %s SHA %s differs from %s' % (label, got, item['sha256']))
        except OSError as exc:
            info['bound_sources'][label] = {'path': item['path'], 'error': repr(exc)}
            problems.append('bound source %s unreadable: %r' % (label, exc))

    C = None
    try:
        C = module_from_bytes('cross_stage_ledger', read_bytes(P['cross_stage_ledger']['path']),
                              P['cross_stage_ledger']['sha256'], P['cross_stage_ledger']['path'])
    except Exception as exc:
        problems.append('cross_stage_ledger not loaded: %r' % exc)
    out = P['output_root']
    info['product_listing'] = listing(out) if os.path.isdir(out) and not os.path.islink(out) else None
    if C is not None:
        from pathlib import Path
        try:
            info['tree_state'] = C._tree_state(Path(out))
            if info['tree_state']['tree_state_sha256'] != P['tree_state_sha256']:
                problems.append('product tree_state %s differs from the bound %s' % (info['tree_state']['tree_state_sha256'], P['tree_state_sha256']))
        except Exception as exc:
            problems.append('tree_state failed: %r' % exc)
        try:
            info['product_references'] = C._processes_referencing(Path(out), {os.getpid()})
            if info['product_references']:
                problems.append('process(es) reference the product dir: %s' % info['product_references'])
        except Exception as exc:
            problems.append('product reference scan failed: %r' % exc)
    return problems, info, C


def chunked(kind, rows, size=2000, **kw):
    for start in range(0, len(rows), size):
        emit(kind, start=start, rows=rows[start:start + size], **kw)


def text(value):
    if hasattr(value, 'tolist') and not isinstance(value, (bytes, str)):
        value = value.tolist()
    if isinstance(value, bytes):
        return value.decode('utf-8', 'replace')
    return str(value)


def r1(C):
    from pathlib import Path
    out = PAYLOAD['output_root']
    before_listing = listing(out)
    h5s = sorted(n for n, r in before_listing.items() if n.endswith('.h5'))
    names = ['native.log', 'file_list.pkl', 'provenance.jsonl', 'checker_plan.json'] + h5s
    objects = {}
    for n in names:
        objects[n] = {'path': os.path.join(out, n), 'stat_before': stat_rec(os.path.join(out, n))}
    for n in names:
        PHASE['name'] = 'sha ' + n
        objects[n]['sha256'] = sha_file(objects[n]['path'])
        emit('object_sha', name=n, sha256=objects[n]['sha256'], stat_before=objects[n]['stat_before'])
    emit('objects_before', h5_shards=h5s, objects=objects, listing=before_listing)

    PHASE['name'] = 'native.log'
    data = read_bytes(objects['native.log']['path'])
    if sha_bytes(data) != objects['native.log']['sha256']:
        raise RuntimeError('native.log bytes read differ from the SHA pass')
    try:
        data.decode('utf-8')
        strict = True
    except UnicodeDecodeError:
        strict = False
    emit('native_log', sha256=sha_bytes(data), bytes=len(data), newline_count=data.count(b'\n'),
         splitlines_count=len(data.decode('utf-8', 'replace').splitlines()), strict_utf8=strict,
         ends_with_newline=data.endswith(b'\n'), zlib_b64=base64.b64encode(zlib.compress(data, 9)).decode('ascii'))

    raw = read_bytes(objects['checker_plan.json']['path'])
    if sha_bytes(raw) != objects['checker_plan.json']['sha256']:
        raise RuntimeError('checker_plan.json bytes read differ from the SHA pass')
    emit('checker_plan', sha256=sha_bytes(raw), content=json.loads(raw.decode('utf-8')))

    PHASE['name'] = 'provenance.jsonl'
    raw = read_bytes(objects['provenance.jsonl']['path'])
    if sha_bytes(raw) != objects['provenance.jsonl']['sha256']:
        raise RuntimeError('provenance.jsonl bytes read differ from the SHA pass')
    prov = []
    for line in raw.decode('utf-8').splitlines():
        x = json.loads(line)
        prov.append([x['group_name'], x['scenario_id'], x['center_objects_id'], x.get('n_valid_slots'), sorted(x)])
    emit('provenance_summary', sha256=sha_bytes(raw), lines=len(prov), key_sets=sorted({tuple(r[4]) for r in prov}))
    chunked('provenance_rows', [r[:4] for r in prov])

    PHASE['name'] = 'file_list.pkl'
    raw = read_bytes(objects['file_list.pkl']['path'])
    if sha_bytes(raw) != objects['file_list.pkl']['sha256']:
        raise RuntimeError('file_list.pkl bytes read differ from the SHA pass')
    seen = set()
    fl = load_pickle(raw, seen)
    h5_paths, value_keys, kd_shapes = {}, {}, {}
    for k, v in fl.items():
        hp = str(v.get('h5_path')) if isinstance(v, dict) else None
        h5_paths[hp] = h5_paths.get(hp, 0) + 1
        sig = ','.join(sorted(v)) if isinstance(v, dict) else type(v).__name__
        value_keys[sig] = value_keys.get(sig, 0) + 1
        kd = v.get('kalman_difficulty') if isinstance(v, dict) else None
        shp = str(getattr(kd, 'shape', None))
        kd_shapes[shp] = kd_shapes.get(shp, 0) + 1
    emit('file_list_summary', sha256=sha_bytes(raw), pickle_protocol=pickle_protocol(raw), type=type(fl).__name__,
         entries=len(fl), h5_path_counts=h5_paths, value_key_signatures=value_keys, kalman_difficulty_shapes=kd_shapes,
         unpickle_globals=sorted(seen))
    chunked('file_list_keys', [[k, str(v.get('h5_path')) if isinstance(v, dict) else None] for k, v in fl.items()])
    del fl

    import h5py
    for shard in h5s:
        PHASE['name'] = 'h5 ' + shard
        path = objects[shard]['path']
        sigs, rows, nongroups = {}, [], []
        with h5py.File(path, mode='r') as handle:
            root_attrs = {k: text(v) for k, v in handle.attrs.items()}
            keys = list(handle.keys())
            for i, name in enumerate(keys):
                PHASE['detail'] = {'shard': shard, 'group_index': i, 'groups': len(keys)}
                g = handle[name]
                if not isinstance(g, h5py.Group):
                    nongroups.append(name)
                    continue
                sig = tuple(sorted(g.keys()))
                sid = sigs.setdefault(sig, len(sigs))
                scen = text(g['scenario_id'][()]) if 'scenario_id' in g else None
                cent = text(g['center_objects_id'][()]) if 'center_objects_id' in g else None
                rows.append([name, scen, cent, sid])
        emit('h5_summary', shard=shard, groups=len(rows), top_level_keys=len(keys), non_group_keys=nongroups,
             root_attrs=root_attrs, dataset_signatures=[list(s) for s, _ in sorted(sigs.items(), key=lambda kv: kv[1])])
        chunked('h5_rows', rows, shard=shard)

    PHASE['name'] = 'after'
    after = {n: stat_rec(o['path']) for n, o in objects.items()}
    changed = [n for n in names if stat_key(after[n]) != stat_key(objects[n]['stat_before'])]
    after_listing = listing(out)
    ts_after = C._tree_state(Path(out))
    emit('objects_after', stat_after=after, changed=changed, listing_unchanged=after_listing == before_listing,
         listing_after=after_listing, tree_state_after=ts_after,
         tree_state_unchanged=ts_after['tree_state_sha256'] == PAYLOAD['tree_state_sha256'])
    return not changed and ts_after['tree_state_sha256'] == PAYLOAD['tree_state_sha256']


def r2():
    import numpy as np
    P = PAYLOAD
    E = module_from_bytes('eligibility_v1_0_1', base64.b64decode(P['eligibility']['b64']), P['eligibility']['sha256'],
                          'payload:eligibility_v1_0_1.py')
    manifest_raw = base64.b64decode(P['manifest']['b64'])
    if sha_bytes(manifest_raw) != P['manifest']['sha256']:
        raise RuntimeError('payload manifest SHA mismatch')
    server_manifest_sha = sha_file(P['manifest']['server_path'])
    if server_manifest_sha != P['manifest']['sha256']:
        raise RuntimeError('server manifest copy SHA %s differs' % server_manifest_sha)
    scenes = json.loads(manifest_raw.decode('utf-8'))['scenes']
    rc_raw = read_bytes(P['read_config']['path'])
    if sha_bytes(rc_raw) != P['read_config']['sha256']:
        raise RuntimeError('read config SHA mismatch')
    rc = json.loads(rc_raw.decode('utf-8'))
    starting_frame, past_len, future_len = int(rc['starting_frame']), int(rc['past_len']), int(rc['future_len'])
    interval = int(rc['trajectory_sample_interval'])
    wc = E.WINDOW_CONFIG
    current_time_index = past_len - 1  # base_dataset c190bd89 L315
    ending_frame = starting_frame + past_len + future_len  # L162-164
    anchor = starting_frame + current_time_index
    w0 = anchor - wc['ego_eval_anchor_index']
    w1 = w0 + wc['ego_eval_total_frames']
    axis = {'read_config_sha256': sha_bytes(rc_raw), 'starting_frame': starting_frame, 'past_len': past_len,
            'future_len': future_len, 'trajectory_sample_interval': interval, 'current_time_index': current_time_index,
            'ending_frame': ending_frame, 'anchor_scene_index': anchor, 'history_scene_indices': [starting_frame, anchor],
            'scoring_scene_indices': [anchor + 1, anchor + wc['ego_eval_future_frames']],
            'future_scene_indices': [anchor + 1, starting_frame + past_len + future_len - 1],
            'ego_eval_window_scene_indices': [w0, w1 - 1], 'eligibility_window_config': wc,
            'eligibility_version': E.VERSION, 'eligibility_sha256': P['eligibility']['sha256'],
            'server_manifest_sha256': server_manifest_sha}
    problems = []
    if interval != 1 or w0 < 0 or w1 > ending_frame or wc['ego_eval_past_frames_including_anchor'] != past_len:
        problems.append('time axis does not close: %s' % axis)
    emit('time_axis', ok=not problems, problems=problems, **axis)
    if problems:
        return False
    seen = set()
    meta_sigs, top_sigs = {}, {}
    ok_all = True
    for idx, row in enumerate(scenes):
        PHASE['name'] = 'scenes'
        PHASE['detail'] = {'index': idx, 'of': len(scenes)}
        rec = {'idx': idx, 'scenario_id': row['scenario_id'], 'path': row['path']}
        try:
            st0 = stat_rec(row['path'])
            data = read_bytes(row['path'])
            st1 = stat_rec(row['path'])
            rec.update(stat_before=st0, stat_after=st1, sha256=sha_bytes(data), bytes=len(data),
                       sha_eq_manifest=sha_bytes(data) == row['sha256'], stat_stable=stat_key(st0) == stat_key(st1),
                       pickle_protocol=pickle_protocol(data))
            if not rec['sha_eq_manifest'] or not rec['stat_stable']:
                rec['skipped'] = 'SHA differs from manifest' if not rec['sha_eq_manifest'] else 'stat changed during read'
                ok_all = False
                emit('scene', **rec)
                continue
            sc = load_pickle(data, seen)
            del data
            md = sc['metadata']
            top = tuple(sorted(map(str, sc)))
            msig = tuple(sorted(map(str, md)))
            rec['top_sig'] = top_sigs.setdefault(top, len(top_sigs))
            rec['meta_sig'] = meta_sigs.setdefault(msig, len(meta_sigs))
            sdc = str(md['sdc_id'])
            rec.update(metadata_scenario_id=str(md.get('scenario_id')), sdc_id=sdc, length_field=sc.get('length'))
            for k in ('sample_rate', 'timestep', 'dataset', 'scenario_extraction_info', 'track_length', 'current_time_index'):
                if k in md:
                    rec['md_' + k] = md[k]
            ts = np.asarray(md['ts'], dtype=np.float64).reshape(-1)
            rec['ts'] = [float(x) for x in ts]
            tracks = sc['tracks']
            rec['track_valid_lengths'] = sorted({int(len(t['state']['valid'])) for t in tracks.values()})
            ego = tracks.get(sdc)
            checks = {'metadata_scenario_id_eq_manifest': rec['metadata_scenario_id'] == row['scenario_id'],
                      'sdc_in_tracks': ego is not None}
            if ego is not None:
                valid = np.asarray(ego['state']['valid'])
                rec.update(ego_type=str(ego['type']), ego_state_keys=sorted(ego['state']), ego_valid_shape=list(valid.shape),
                           ego_valid_dtype=str(valid.dtype), ego_valid=''.join('1' if bool(v) else '0' for v in valid.reshape(-1)))
                summary = (md.get('object_summary') or {}).get(sdc)
                rec['ego_object_summary'] = summary
                checks['ego_valid_1d'] = valid.ndim == 1
                checks['ego_len_ge_ending_frame'] = valid.shape[0] >= ending_frame
            checks['ts_len_ge_ending_frame'] = len(ts) >= ending_frame
            if len(ts) >= ending_frame:
                dev_ = float(np.max(np.abs(ts[:ending_frame] - ts[0] - 0.1 * np.arange(ending_frame))))
                rec['ts_max_abs_dev_from_0_1_grid_s'] = dev_
                checks['ts_on_0_1_grid'] = dev_ <= 1e-3
            rec['time_axis_checks'] = checks
            rec['time_axis_closed'] = all(checks.values())
            if rec['time_axis_closed']:
                valid51 = np.asarray(ego['state']['valid']).reshape(-1)[w0:w1]
                ts51 = [int(round(float(x) * 1_000_000.0)) for x in ts[w0:w1]]
                scenario_in = {'metadata': {'sdc_id': md['sdc_id']},
                               'tracks': {sdc: {'type': ego['type'], 'state': {'valid': valid51}}}}
                res = E.ego_evaluation_eligibility(scenario_in, ts51)
                rec['T'] = {'eligible': bool(res['eligible']), 'reasons': list(res['reasons']),
                            'ego_track_id': res['ego_track_id'], 'history_valid_mask': res['history_valid_mask'],
                            'future_scoring_mask': res['future_scoring_mask'], 'ts51_us': ts51}
            else:
                rec['T'] = None
                rec['T_not_computed'] = 'time axis not closed for this scene'
            del sc
        except Exception as exc:
            rec['error'] = '%s: %s' % (type(exc).__name__, exc)
            ok_all = False
        emit('scene', **rec)
    emit('scene_signatures', top_level=[list(s) for s, _ in sorted(top_sigs.items(), key=lambda kv: kv[1])],
         metadata=[list(s) for s, _ in sorted(meta_sigs.items(), key=lambda kv: kv[1])], unpickle_globals=sorted(seen))
    return ok_all


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    emit('identity', user=(run(['id', '-un']).get('stdout') or '').strip(), host=(run(['hostname']).get('stdout') or '').strip(),
         mode=PAYLOAD['mode'])
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    stop = threading.Event()
    threading.Thread(target=heartbeat, args=(stop,), daemon=True).start()
    rec, iproblems = interpreter_record()
    emit('interpreter', ok=not iproblems, problems=iproblems, **rec)
    if iproblems:
        emit('done', result='STOPPED', reason='interpreter')
        sys.exit(3)
    PHASE['name'] = 'preflight'
    problems, info, C = preflight()
    emit('preflight', ok=not problems, problems=problems, info=info)
    if problems:
        emit('done', result='STOPPED', reason='preflight')
        sys.exit(3)
    ok = True
    try:
        if PAYLOAD['mode'] == 'R1':
            ok = r1(C)
        elif PAYLOAD['mode'] == 'R2':
            ok = r2()
    except Exception as exc:
        emit('error', phase=PHASE['name'], error='%s: %s' % (type(exc).__name__, exc))
        ok = False
    PHASE['name'] = 'end'
    try:
        resp = status_rpc(PAYLOAD['endpoint'])
        rows = (resp.get('result') or {}).get('reservations') or []
        emit('ledger_after', ok=resp.get('ok'), active=[r for r in rows if r.get('state') == 'ACTIVE'],
             reservation_count=len(rows), dev_v1_row=next((r for r in rows if r.get('token') == PAYLOAD['dev_token']), None))
    except Exception as exc:
        emit('ledger_after', ok=False, error=repr(exc))
    emit('server_clock_end', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    stop.set()
    emit('done', result='FINISHED' if ok else 'FINISHED_WITH_PROBLEMS', mode=PAYLOAD['mode'])
    sys.exit(0 if ok else 1)


if __name__ == '__main__':  # `python -` runs as __main__
    main()
