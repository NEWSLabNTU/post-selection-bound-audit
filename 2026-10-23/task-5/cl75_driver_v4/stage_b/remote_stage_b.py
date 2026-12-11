"""CL v0.75 stage B, server side (stdin to python -B -I -S -; the runner prepends PAYLOAD_B64).  One SSH.
  1. nvidia-smi first; identity; server clock (CST).
  2. refuse (exit 3) if the v4 code dir or the CL75 control dir exists.
  3. deploy: 11 code files + inputs/ (4) into the code dir and the bound config into the control dir; each file
     SHA-checked before writing, written 'xb', re-read and SHA-checked, mode 0444.  Failure -> exit 4, nothing more
     deployed, nothing removed.
  4. read-only: the five places of the bound nuplan-devkit in the convert_nuplan environment (contract revision
     v0.74 §2.5) -- file SHA, stat, source text of the relevant definitions -- plus the editable-install evidence
     and nuplan_scenario.get_ego_state_at_iteration (supplementary).  Every semantic check of §2.5 must hold,
     including rear_axle_to_center = 1.461 m computed from the pacifica literals; otherwise exit 5: no acceptance.
  5. accept-residual for batch 8, started detached through the driver's own launch-accept (start_new_session,
     stdin /dev/null, logs in the control dir); PPID 1 / own session confirmed from /proc.
  6. wait for it in this same session (heartbeat lines keep the connection busy); then read back the acceptance
     folder, the ACCEPTANCE record, the driver logs and the token's ledger row (RPC status, read-only).
Nothing here touches the product dir, the ledger (other than status) or any existing file."""
import ast
import base64
import decimal
import glob
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import time
import zlib

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n')
    sys.stdout.flush()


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
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(8 << 20), b''):
            h.update(block)
    return h.hexdigest()


def pack(data):
    return {'zlib_b64': base64.b64encode(zlib.compress(data, 9)).decode('ascii'), 'raw_bytes': len(data), 'sha256': sha_bytes(data)}


def put(path, item):
    data = base64.b64decode(item['b64'])
    if sha_bytes(data) != item['sha256']:
        raise ValueError('payload SHA mismatch before write: ' + path)
    with open(path, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if sha_file(path) != item['sha256']:
        raise ValueError('SHA mismatch after write: ' + path)
    os.chmod(path, 0o444)
    s = os.lstat(path)
    return {'path': path, 'size': s.st_size, 'mode': oct(s.st_mode), 'sha256': item['sha256']}


def stat_fields(pid):
    try:
        raw = open('/proc/%d/stat' % pid).read()
        rest = raw[raw.rfind(')') + 2:].split()
        return {'state': rest[0], 'ppid': int(rest[1]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}
    except (OSError, ValueError, IndexError):
        return None


# ---------- §2.5 devkit reading ----------
def node_source(text, tree, cls, name):
    for node in ast.walk(tree):
        if cls is None and isinstance(node, ast.FunctionDef) and node.name == name:
            return ast.get_source_segment(text, node), node.lineno, node.end_lineno
        if isinstance(node, ast.ClassDef) and node.name == cls:
            if name is None:
                return ast.get_source_segment(text, node), node.lineno, node.end_lineno
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and item.name == name:
                    return ast.get_source_segment(text, item), item.lineno, item.end_lineno
    return None, None, None


def has(pattern, text):
    return bool(text) and re.search(pattern, text, re.S) is not None


def devkit_read(root):
    files = {'queries': 'nuplan/database/nuplan_db/nuplan_scenario_queries.py',
             'ego_state': 'nuplan/common/actor_state/ego_state.py', 'waypoint': 'nuplan/common/actor_state/waypoint.py',
             'car_footprint': 'nuplan/common/actor_state/car_footprint.py',
             'vehicle_parameters': 'nuplan/common/actor_state/vehicle_parameters.py',
             'scenario_supplementary': 'nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py'}
    wanted = {'queries': [(None, 'get_ego_state_for_lidarpc_token_from_db')],
              'ego_state': [('EgoState', 'waypoint'), ('EgoState', 'car_footprint'), ('EgoState', 'build_from_rear_axle'),
                            ('EgoState', '__init__')],
              'waypoint': [('Waypoint', '__init__'), ('Waypoint', 'x'), ('Waypoint', 'y'), ('Waypoint', 'center')],
              'car_footprint': [('CarFootprint', None), ('CarFootprint', 'build_from_rear_axle')],
              'vehicle_parameters': [('VehicleParameters', None), (None, 'get_pacifica_parameters')],
              'scenario_supplementary': [('NuPlanScenario', 'get_ego_state_at_iteration')]}
    out, seg = {}, {}
    for key, rel in files.items():
        path = os.path.join(root, rel)
        rec = {'path': path, 'exists': os.path.isfile(path)}
        if rec['exists']:
            raw = open(path, 'rb').read()
            text = raw.decode('utf-8')
            tree = ast.parse(text)
            rec.update(sha256=sha_bytes(raw), size=len(raw), mtime_ns=os.stat(path).st_mtime_ns, definitions={})
            for cls, name in wanted[key]:
                src, a, b = node_source(text, tree, cls, name)
                label = '%s.%s' % (cls or '<module>', name or '<class>')
                rec['definitions'][label] = {'lines': [a, b], 'source': src}
                seg[(key, label)] = src
        out[key] = rec
    g = lambda k, l: seg.get((k, l)) or ''
    q = g('queries', '<module>.get_ego_state_for_lidarpc_token_from_db')
    wp = g('ego_state', 'EgoState.waypoint')
    vp = g('vehicle_parameters', 'VehicleParameters.<class>')

    def defines(attr, expr):
        # `self.<attr> = <expr>` (e.g. in __init__) or a property `def <attr>(self): ... return <expr>`: same definition
        return has(r'(self\.%s\s*(:[^=\n]+)?=|def\s+%s\(\s*self\s*\)[^:]*:(?:(?!\bdef\s).)*?\breturn)\s*\(?\s*%s'
                   % (attr, attr, expr), vp)

    def center_coord(axis):
        # Waypoint.<axis> returns oriented_box.center.<axis>, directly or through a `center` property returning it
        own = g('waypoint', 'Waypoint.%s' % axis)
        return (has(r'return\s+self\._?oriented_box\.center\.%s\b' % axis, own)
                or (has(r'return\s+self\.center\.%s\b' % axis, own)
                    and has(r'return\s+self\._?oriented_box\.center\b', g('waypoint', 'Waypoint.center'))))

    checks = {
        'queries: selects ego_pose rows': has(r'from\s+ego_pose(\s+as)?\s+\w+', q.lower()),
        'queries: joined on lidar_pc.ego_pose_token':
            has(r'\w+\.ego_pose_token\s*=\s*\w+\.token', q) and has(r'from\s+lidar_pc\b|join\s+lidar_pc\b', q.lower()),
        'queries: EgoState.build_from_rear_axle(StateSE2(row[x], row[y], ...))':
            has(r'EgoState\.build_from_rear_axle\(\s*StateSE2\(\s*row\[[\'"]x[\'"]\]\s*,\s*row\[[\'"]y[\'"]\]', q),
        'ego_state: waypoint = Waypoint(oriented_box=<car footprint>)':
            has(r'Waypoint\(.*oriented_box\s*=\s*self\._?car_footprint', wp),
        'ego_state: car_footprint property returns self._car_footprint':
            has(r'return\s+self\._car_footprint\b', g('ego_state', 'EgoState.car_footprint')),
        'ego_state: build_from_rear_axle builds CarFootprint.build_from_rear_axle(rear_axle_pose, ...)':
            has(r'CarFootprint\.build_from_rear_axle\(\s*(rear_axle_pose\s*=\s*)?rear_axle_pose', g('ego_state', 'EgoState.build_from_rear_axle')),
        'waypoint: x = oriented_box.center.x': center_coord('x'),
        'waypoint: y = oriented_box.center.y': center_coord('y'),
        'car_footprint: CarFootprint is an OrientedBox': has(r'class\s+CarFootprint\(\s*OrientedBox\s*\)', g('car_footprint', 'CarFootprint.<class>')),
        'car_footprint: center = translate_longitudinally(rear_axle_pose, rear_axle_to_center)':
            has(r'center\s*=\s*translate_longitudinally\(\s*rear_axle_pose\s*,\s*vehicle_parameters\.rear_axle_to_center\s*\)',
                g('car_footprint', 'CarFootprint.build_from_rear_axle')),
        'vehicle_parameters: length = front_length + rear_length':
            defines('length', r'(self\.)?front_length\s*\+\s*(self\.)?rear_length\b'),
        'vehicle_parameters: half_length = length / 2':
            defines('half_length', r'self\.length\s*(/\s*2(\.0)?|\*\s*0\.5)(?![\d.])'),
        'vehicle_parameters: rear_axle_to_center = half_length - rear_length':
            defines('rear_axle_to_center', r'(self\.half_length|\(\s*self\.length\s*/\s*2(\.0)?\s*\)|self\.length\s*/\s*2(\.0)?)'
                                           r'\s*-\s*(self\.)?rear_length\b'),
    }
    pacifica = {}
    src = g('vehicle_parameters', '<module>.get_pacifica_parameters')
    try:
        call = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'VehicleParameters')
        for kw in call.keywords:
            pacifica[kw.arg] = ast.get_source_segment(src, kw.value)
        front, rear = decimal.Decimal(pacifica['front_length']), decimal.Decimal(pacifica['rear_length'])
        value = (front + rear) / 2 - rear
        pacifica['rear_axle_to_center_computed'] = str(value)
        checks['pacifica: rear_axle_to_center = (front_length + rear_length)/2 - rear_length = 1.461 m'] = value == decimal.Decimal('1.461')
    except Exception as exc:
        pacifica['error'] = repr(exc)
        checks['pacifica: rear_axle_to_center = (front_length + rear_length)/2 - rear_length = 1.461 m'] = False
    sup = g('scenario_supplementary', 'NuPlanScenario.get_ego_state_at_iteration')
    supplementary = {'get_ego_state_at_iteration_calls_queries_function': has(r'get_ego_state_for_lidarpc_token_from_db\(', sup)}
    return out, checks, pacifica, supplementary


def editable_evidence(env_root, devkit_root):
    rows = []
    for sp in sorted(glob.glob(os.path.join(env_root, 'lib', 'python3*', 'site-packages'))):
        for name in sorted(os.listdir(sp)):
            low = name.lower()
            if 'nuplan' in low or low.endswith('.pth') or low.endswith('.egg-link'):
                p = os.path.join(sp, name)
                item = {'path': p, 'is_file': os.path.isfile(p)}
                if os.path.isfile(p) and os.path.getsize(p) < 65536:
                    text = open(p, 'rb').read().decode('utf-8', 'replace')
                    item['text'] = text[:4000]
                    item['mentions_devkit_src'] = devkit_root in text or 'nuplan-devkit' in text
                rows.append(item)
    return rows


def rpc(endpoint, op):
    kind = endpoint['kind']
    sock = socket.socket(socket.AF_UNIX if kind == 'unix' else socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(60)
    try:
        sock.connect(endpoint['path'] if kind == 'unix' else (endpoint.get('host', '127.0.0.1'), int(endpoint['port'])))
        sock.sendall((json.dumps({'op': op}) + '\n').encode('utf-8'))
        with sock.makefile('rb') as handle:
            return json.loads(handle.readline(64 * 1024 * 1024).decode('utf-8'))
    finally:
        sock.close()


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, host=run(['hostname']).get('stdout', '').strip())
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    existing = [p for p in (code, control) if os.path.lexists(p)]
    if existing:
        emit('refused', reason='already exists', paths=existing)
        sys.exit(3)
    written = []
    try:
        os.mkdir(code, 0o755)
        for name in sorted(PAYLOAD['code_files']):
            written.append(put(os.path.join(code, name), PAYLOAD['code_files'][name]))
        os.mkdir(os.path.join(code, 'inputs'), 0o755)
        for name in sorted(PAYLOAD['inputs']):
            written.append(put(os.path.join(code, 'inputs', name), PAYLOAD['inputs'][name]))
        emit('code_deployed', code_dir=code, files=written)
        os.mkdir(control, 0o755)
        cfg_path = os.path.join(control, PAYLOAD['config']['name'])
        emit('config_written', **put(cfg_path, PAYLOAD['config']))
    except Exception as exc:
        emit('deploy_failed', error='%s: %s' % (type(exc).__name__, exc), written=written)
        sys.exit(4)

    files, checks, pacifica, supplementary = devkit_read(PAYLOAD['devkit_root'])
    emit('devkit_five_places', root=PAYLOAD['devkit_root'], files=files, checks=checks, pacifica=pacifica,
         supplementary=supplementary, editable_install=editable_evidence(PAYLOAD['convert_env_root'], PAYLOAD['devkit_root']))
    if not all(checks.values()):
        emit('devkit_mismatch', failing=[k for k, v in checks.items() if not v])
        emit('done', acceptance='NOT_RUN')
        sys.exit(5)

    a = PAYLOAD['accept']
    argv = [PAYLOAD['python'], '-B', '-I', os.path.join(code, 'serial_driver.py'), 'launch-accept', cfg_path,
            PAYLOAD['config']['sha256'], a['batch_id'], a['token'], a['output_root'], a['tree_state'], a['manifest_sha256']]
    launch = run(argv)
    emit('launch_command', **launch)
    try:
        info = json.loads([l for l in launch['stdout'].splitlines() if l.startswith('{')][-1])
        pid = int(info['pid'])
    except Exception as exc:
        emit('launch_failed', error=repr(exc))
        emit('done', acceptance='NOT_STARTED')
        sys.exit(6)
    deadline = time.time() + 15
    first = fields = stat_fields(pid)
    while fields and fields['ppid'] != 1 and time.time() < deadline:
        time.sleep(0.5)
        fields = stat_fields(pid)
    # first: the observation right after the launcher returned; stat: after waiting (<= 15 s) for re-parenting
    emit('accept_started', pid=pid, first_stat=first, stat=fields, ppid_is_1=bool(fields) and fields['ppid'] == 1,
         own_session=bool(fields) and fields['sid'] == pid, launcher_view={k: info.get(k) for k in ('ppid', 'sid', 'own_session')},
         logs=info.get('logs'))
    ticks = (fields or first) and (fields or first)['start_ticks']
    t0, last_beat = time.time(), 0.0
    while True:
        f = stat_fields(pid)
        if not f or f['start_ticks'] != ticks or f['state'] == 'Z':
            break
        if time.time() - t0 > PAYLOAD['wait_seconds']:
            emit('wait_timeout', seconds=round(time.time() - t0), note='the detached acceptance keeps running')
            emit('done', acceptance='STILL_RUNNING')
            return
        if time.time() - last_beat >= 60:
            emit('heartbeat', elapsed_seconds=round(time.time() - t0))
            last_beat = time.time()
        time.sleep(5)
    emit('accept_exited', elapsed_seconds=round(time.time() - t0))

    collected = []
    for root, dirs, names in os.walk(control):
        dirs.sort()
        for n in sorted(names):
            p = os.path.join(root, n)
            item = {'path': p, 'size': os.path.getsize(p), 'sha256': sha_file(p)}
            if item['size'] <= 32 << 20:
                item['content'] = pack(open(p, 'rb').read())
            collected.append(item)
    emit('control_files', files=collected)
    try:
        cfg = json.load(open(cfg_path, encoding='utf-8'))
        resp = rpc(cfg['endpoint'], 'status')
        res = (resp.get('result') or {}).get('reservations') or []
        emit('ledger_after', ok=resp.get('ok'), token_rows=[r for r in res if r.get('token') == a['token']],
             non_terminal=[r for r in res if r.get('state') in ('ACTIVE', 'HELD')])
    except Exception as exc:
        emit('ledger_after', ok=False, error=repr(exc))
    out = a['output_root']
    emit('product_listing_after', names=sorted(os.listdir(out)) if os.path.isdir(out) else None,
         sizes={n: os.lstat(os.path.join(out, n)).st_size for n in sorted(os.listdir(out))} if os.path.isdir(out) else None)
    emit('server_clock_end', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    emit('done', acceptance='FINISHED')


if __name__ == '__main__':  # `python -` runs as __main__
    main()
