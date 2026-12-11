"""Replacement of the old runner's CPU client transport and assertion only."""


def parse_client_transcript(rc, stdout, stderr, *, timed_out=False):
    def text(value):
        return value.decode('utf-8', errors='replace') if isinstance(value, bytes) else (value or '')

    stdout, stderr = text(stdout), text(stderr)
    events, identity, failure = [], None, None
    for line in stderr.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if not isinstance(row, dict) or row.get('source') != 'cpu_client_fix1' or 'value' not in row:
            continue
        events.append(row)
        if row.get('event') == 'CLIENT_IDENTITY':
            identity = row['value']
        if row.get('event') == 'CLIENT_FAILURE':
            failure = row['value']
    data = None
    error = None
    if timed_out:
        error = 'CPU client exceeded its bound'
    elif rc != 0:
        error = failure['reason'] if isinstance(failure, dict) and 'reason' in failure else 'CPU client returned nonzero'
    else:
        try:
            data = json.loads(stdout)
        except ValueError as exc:
            error = 'success stdout is not a single JSON object: ' + str(exc)
        checked = {row['value']['name']: row['value']['ok'] for row in events
                   if row.get('event') == 'CHECK' and isinstance(row['value'], dict)
                   and 'name' in row['value'] and 'ok' in row['value']}
        fields = ('hello_field_scope', 'host_inner_birth', 'namespaces_vs_pid1_and_ready', 'private_self_vs_host',
                  'effective_id_present', 'effective_id_matches_once', 'effective_mountpoint_is_proc', 'effective_fstype_is_proc',
                  'no_host_proc_alias', 'cgroup_vs_ready', 'private_gate_device_inode', 'cpu_gpu_rows_refused',
                  'private_client_completed')
        if error is None and (not isinstance(data, dict) or data.get('status') != 'PASS' or not identity
                              or data.get('identity') != identity or not all(checked.get(key) is True for key in fields)):
            error = 'successful report missing a bound identity or a required check'
    return {'rc': rc, 'stdout': stdout, 'stderr': stderr, 'timeout': timed_out, 'diagnostics': events,
            'identity': identity, 'data': data, 'error': error}


def bind_observed_client(identity, ready, bindings):
    if not isinstance(identity, dict):
        return False
    uid_list = identity.get('uids', [])
    pair = identity.get('nspid', [])
    pid, ticks = identity.get('pid'), identity.get('ticks')
    if not (type(pid) is int and pid > 1 and type(ticks) is int and ticks > 0
            and isinstance(pair, list) and len(pair) == 2 and pair[0] == pid and type(pair[1]) is int and pair[1] > 1
            and isinstance(uid_list, list) and len(uid_list) == 4 and uid_list[1] == UID and identity.get('boot') == ready['boot_id']
            and identity.get('namespace') == ready['private_pid_view'] and identity.get('attempt') == ROOT.name):
        return False
    bindings['cpu_client'] = identity
    return True


def probe(ready, bindings):
    path = ROOT / 'control/identity.sock'
    denied = socket_empty(path)
    emit('HOST_PEER_SCOPE', {'observed': 'REFUSED' if denied else 'ADMITTED', 'expected': 'REFUSED'})
    need(denied, 'host peer was unexpectedly admitted')
    pid = bindings['private_pid1']['pid']
    env = {'PATH': '/usr/bin:/bin', 'LC_ALL': 'C', 'HOME': str(ROOT), **GPU_FLAGS,
           'CL417_HOST_PID_VIEW': ready['host_pid_view'], 'CL417_HOST_WITNESS_PID': str(ready['host_witness_pid']),
           'CL417_HOST_WITNESS_TICKS': str(ready['host_witness_ticks'])}
    argv = ['/usr/bin/nsenter', '--target', str(pid), '--user', '--mount', '--net', '--pid', '--preserve-credentials',
            PYTHON, '-I', '-B', '-S', str(ROOT / 'control/cpu_client.py'), str(ROOT)]
    try:
        done = subprocess.run(argv, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=15, check=False)
        result = parse_client_transcript(done.returncode, done.stdout, done.stderr)
    except subprocess.TimeoutExpired as exc:
        result = parse_client_transcript(None, exc.stdout, exc.stderr, timed_out=True)
    emit('NAMESPACE_CPU_CLIENT', {'argv': argv, 'rc': result['rc'], 'stdout': result['stdout'], 'stderr': result['stderr'],
                                  'timeout': result['timeout']})
    for row in result['diagnostics']:
        emit('CPU_CLIENT_DIAGNOSTIC', row)
    bound = bind_observed_client(result['identity'], ready, bindings)
    emit('CLIENT_BIRTH_FOR_EXIT', {'bound': bound, 'value': bindings.get('cpu_client')})
    if result['error'] is not None:
        raise ValueError(result['error'])
    data = result['data']
    need(bound and data['pre_hold_gate'] == 'ENTERED', 'private entry gate did not enter or client birth not bound')
    need(data['uid'] == UID and data['namespaces'] == ready['live_namespaces'], 'client landed on a different scope')
    lock = (ROOT / 'control/launch_gate.lock').stat()
    need(data['lock_device_inode'] == [lock.st_dev, lock.st_ino], 'private and host launch locks are different files')
    emit('CROSS_SCOPE_GATE_INODE', {'host': [lock.st_dev, lock.st_ino], 'private': data['lock_device_inode']})
    emit('GPU_ROWS_DISABLED_AND_HOST_PEER_REFUSED', {'host_peer': 'REFUSED', 'private_rows': data['gpu_rows_during_cpu_prepare']})
