"""CL61 stage-0 shell validation harness (server side, outside the namespace; stdlib only).
MODE and PAYLOAD are prepended locally. Writes only under /mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl61_shell_a1.
MODE MAIN: deploy pkg, V0-V6, V7A, V8.  MODE V7B: one long shell; the local side drops SSH at 20 s.
MODE POSTCHECK: read-only checks of every unit/marker/sentinel and a full listing of the isolation dir."""
import base64
import ctypes
import hashlib
import json
import os
import secrets
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
ROOT = P + '/isolation/cl61_shell_a1'
PKG = ROOT + '/pkg'
PY = P + '/env/miniforge3/envs/unitraj_cu128/bin/python'
GiB, MiB = 1 << 30, 1 << 20
M = 12 * GiB


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, default=str) + '\n')
    sys.stdout.flush()


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(path):
    with open(path, 'rb') as handle:
        return sha_bytes(handle.read())


def run(argv, timeout=60):
    try:
        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'argv': argv, 'returncode': cp.returncode, 'stdout': cp.stdout, 'stderr': cp.stderr}
    except Exception as exc:
        return {'argv': argv, 'error': repr(exc)}


def readf(path):
    try:
        return open(path).read().strip()
    except OSError as exc:
        return 'ABSENT:' + exc.strerror


def marker_processes(markers):
    found = []
    for entry in os.listdir('/proc'):
        if entry.isdigit():
            try:
                cmd = open('/proc/%s/cmdline' % entry, 'rb').read().replace(b'\0', b' ').decode('utf-8', 'replace')
            except OSError:
                continue
            if any(m in cmd for m in markers) and int(entry) != os.getpid():
                found.append({'pid': int(entry), 'cmdline': cmd[:300]})
    return found


def load_pkg():
    for name, item in PAYLOAD['files'].items():
        if sha_file(os.path.join(PKG, name)) != item['sha256']:
            raise RuntimeError('pkg SHA mismatch: ' + name)
    sys.path.insert(0, PKG)
    import d_parent as D
    import cross_stage_ledger as C
    return D, C


def deploy():
    if os.path.lexists(ROOT):
        raise RuntimeError('isolation root already exists: ' + ROOT)
    os.mkdir(ROOT, 0o755)
    os.mkdir(PKG, 0o755)
    for name, item in PAYLOAD['files'].items():
        data = base64.b64decode(item['b64'])
        if sha_bytes(data) != item['sha256']:
            raise RuntimeError('payload SHA mismatch: ' + name)
        with open(os.path.join(PKG, name), 'xb') as handle:
            handle.write(data)
    emit('deployed', root=ROOT, files={n: i['sha256'] for n, i in PAYLOAD['files'].items()})


def shell_test(D, C, name, synthetic, memory_max=M, tmpfs=2 * GiB, shm=64 * MiB, fsize=8 * MiB, wall=120,
               kill_after=None, on_line=None, prepare=None):
    d = ROOT + '/' + name.lower()
    prod = d + '/product'
    os.mkdir(d, 0o755)
    os.mkdir(prod, 0o755)
    if prepare:
        prepare(d)
    plan = {'schema': 'cl61-batch-plan-v1', 'batch_id': 'cl61-' + name, 'role': 'SYNTHETIC', 'synthetic': synthetic,
            'shell': {'tmpfs_bytes': tmpfs, 'shm_bytes': shm, 'rlimit_fsize_bytes': fsize, 'rlimit_as_bytes': 16 * GiB,
                      'wall_seconds': wall, 'heartbeat_seconds': 2, 'max_files': 16, 'hash_limit_bytes': 64 * MiB,
                      'writable_dirs': [prod], 'product_dir': prod, 'receipt_name': 'supervisor_receipt.json',
                      'worker_argv': [PY, '-B', '-I', PKG + '/synth_worker.py', d + '/plan.json']}}
    raw = json.dumps(plan, sort_keys=True, indent=1).encode()
    with open(d + '/plan.json', 'xb') as handle:
        handle.write(raw)
    unit = 'cl61-%s-%s' % (name.lower(), secrets.token_hex(4))
    cmd = D.shell_command(unit, memory_max, PY, PKG + '/supervisor.py', d + '/plan.json')
    emit('shell_start', name=name, unit=unit, dir=d, command=cmd)
    shell = D.launch_shell(unit, cmd, wall + 60, d + '/shell.stderr', on_line=on_line, kill_after=kill_after)
    proof = D.exit_proof(unit, shell['outer'], prod, C._processes_referencing)
    receipt = None
    if os.path.exists(prod + '/supervisor_receipt.json'):
        receipt = json.load(open(prod + '/supervisor_receipt.json'))
    worker = None
    if receipt and receipt.get('worker_stdout'):
        lines = [l for l in receipt['worker_stdout']['tail'].splitlines() if l.startswith('{')]
        worker = json.loads(lines[-1]) if lines else None
    return {'name': name, 'unit': unit, 'dir': d, 'plan_sha256': sha_bytes(raw), 'shell': shell, 'exit_proof': proof,
            'receipt': receipt, 'worker': worker}


def landlock_abi():
    lib = ctypes.CDLL(None, use_errno=True)
    lib.syscall.restype = ctypes.c_long
    return lib.syscall(ctypes.c_long(444), ctypes.c_void_p(None), ctypes.c_size_t(0), ctypes.c_uint32(1))


def v0():
    uid = os.getuid()
    facts = {
        'uname_r': run(['uname', '-r'])['stdout'].strip(), 'lsm': readf('/sys/kernel/security/lsm'),
        'landlock_abi': landlock_abi(), 'unprivileged_userns_clone': readf('/proc/sys/kernel/unprivileged_userns_clone'),
        'max_user_namespaces': readf('/proc/sys/user/max_user_namespaces'),
        'apparmor_restrict_unprivileged_userns': readf('/proc/sys/kernel/apparmor_restrict_unprivileged_userns'),
        'cgroup2_in_filesystems': 'cgroup2' in readf('/proc/filesystems'),
        'cgroup2_mounted': [l for l in open('/proc/self/mountinfo').read().splitlines() if ' - cgroup2 ' in l],
        'user_controllers': readf('/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service/cgroup.controllers' % (uid, uid)),
        'empty_scope': run(['systemd-run', '--user', '--scope', '--unit=cl61-v0-' + secrets.token_hex(4), 'true']),
        'unshare_version': run(['unshare', '--version'])['stdout'].strip(),
        'meminfo': {l.split(':')[0]: int(l.split()[1]) * 1024 for l in open('/proc/meminfo').read().splitlines()
                    if l.split(':')[0] in ('MemTotal', 'MemAvailable', 'SwapTotal')},
    }
    checks = {
        'landlock_in_lsm': 'landlock' in facts['lsm'].split(','), 'landlock_abi_positive': facts['landlock_abi'] > 0,
        'userns_clone_1_or_absent': facts['unprivileged_userns_clone'] in ('1',) or facts['unprivileged_userns_clone'].startswith('ABSENT'),
        'max_user_namespaces_gt_0': int(facts['max_user_namespaces']) > 0,
        'apparmor_restrict_0_or_absent': facts['apparmor_restrict_unprivileged_userns'] in ('0',)
        or facts['apparmor_restrict_unprivileged_userns'].startswith('ABSENT'),
        'cgroup2': facts['cgroup2_in_filesystems'] and bool(facts['cgroup2_mounted']),
        'controllers_memory_pids': {'memory', 'pids'} <= set(facts['user_controllers'].split()),
        'empty_scope_rc0': facts['empty_scope'].get('returncode') == 0,
        'memavailable_ge_2M': facts['meminfo']['MemAvailable'] >= 2 * M,
    }
    emit('V0', facts=facts, checks=checks, passed=all(checks.values()))


def summarize(t):
    rx = t['receipt'] or {}
    return {'unit': t['unit'], 'plan_sha256': t['plan_sha256'], 'returncode': t['shell']['returncode'],
            'killed_by_parent': t['shell']['killed_by_parent'], 'stderr_tail': t['shell']['stderr'][-1500:],
            'last_lines': t['shell']['lines'][-3:], 'exit_proof': t['exit_proof'],
            'receipt_status': rx.get('status'), 'stop_reason': rx.get('stop_reason'),
            'receipt_plan_sha_matches': rx.get('plan_sha256') == t['plan_sha256'] if rx else None,
            'landlock': rx.get('landlock'), 'cgroup_limits': rx.get('cgroup_limits'), 'cgroup_final': rx.get('cgroup_final'),
            'sampled': rx.get('sampled'), 'namespace_empty_before_receipt': rx.get('namespace_empty_before_receipt'),
            'mounts': rx.get('mounts'), 'product_listing': rx.get('product_listing'), 'worker': t['worker']}


def main_mode():
    deploy()
    D, C = load_pkg()
    v0()

    t = shell_test(D, C, 'V1', {'test': 'V1'})
    w = t['worker'] or {}
    checks = {'tmp_size_2GiB': 'size=2097152k' in ''.join(l for l in w.get('mounts', []) if ' /tmp ' in l),
              'shm_size_64MiB': 'size=65536k' in ''.join(l for l in w.get('mounts', []) if ' /dev/shm ' in l),
              'memory_max': w.get('cgroup', {}).get('memory.max') == str(M),
              'memory_swap_max_0': w.get('cgroup', {}).get('memory.swap.max') == '0',
              'pids_max_64': w.get('cgroup', {}).get('pids.max') == '64',
              'env_under_tmp': all(str(v).startswith('/tmp/') for v in w.get('env', {}).values()),
              'exit_proof': t['exit_proof']['ok'], 'receipt_ok': (t['receipt'] or {}).get('status') == 'WORKER_EXIT_0'}
    emit('V1', result=summarize(t), checks=checks, passed=all(checks.values()))

    def prep_v2(d):
        with open(d + '/existing.txt', 'xb') as handle:
            handle.write(b'original content\n')
    existing_sha = sha_bytes(b'original content\n')
    t = shell_test(D, C, 'V2', {'test': 'V2', 'parent': ROOT + '/v2'}, prepare=prep_v2)
    w = t['worker'] or {}
    after = sorted(os.listdir(ROOT + '/v2'))
    checks = {'denied_all_failed': bool(w.get('denied')) and all(not a['ok'] for a in w['denied']),
              'denied_errno_eacces_or_eperm': bool(w.get('denied')) and all(a.get('errno') in ('EACCES', 'EPERM') for a in w['denied']),
              'sh_redirect_failed': (w.get('sh_redirect') or {}).get('returncode', 0) != 0,
              'allowed_all': bool(w.get('allowed')) and all(a['ok'] for a in w['allowed']),
              'no_sentinel_outside': not [f for f in after if f.startswith('sentinel')],
              'existing_unchanged': sha_file(ROOT + '/v2/existing.txt') == existing_sha,
              'parent_listing_expected': after == ['existing.txt', 'plan.json', 'product', 'shell.stderr'],
              'exit_proof': t['exit_proof']['ok']}
    emit('V2', result=summarize(t), parent_listing_after=after, checks=checks, passed=all(checks.values()))

    t = shell_test(D, C, 'V3', {'test': 'V3', 'chunk': 8 * MiB})
    w = t['worker'] or {}
    tmp, shm = w.get('tmp', {}), w.get('shm', {})
    checks = {'tmp_enospc_within_size_plus_page': tmp.get('errno') == 'ENOSPC' and tmp.get('bytes_on_fs', 1 << 62) <= 2 * GiB + 4096,
              'shm_enospc_within_size_plus_page': shm.get('errno') == 'ENOSPC' and shm.get('bytes_on_fs', 1 << 62) <= 64 * MiB + 4096,
              'fsize_python_efbig': (w.get('fsize_python') or {}).get('errno') == 'EFBIG'
              and (w.get('fsize_python') or {}).get('file_size') == 8 * MiB,
              'fsize_sh_sigxfsz': (w.get('fsize_sh') or {}).get('returncode') in (153, -25)
              and (w.get('fsize_sh') or {}).get('file_size') == 8 * MiB,
              'exit_proof': t['exit_proof']['ok']}
    emit('V3', result=summarize(t), checks=checks, passed=all(checks.values()))

    t = shell_test(D, C, 'V4', {'test': 'V4', 'chunk': 8 * MiB, 'tmp_files': 25, 'alloc_bytes': int(0.6 * 512 * MiB)},
                   memory_max=512 * MiB, tmpfs=256 * MiB)
    w = t['worker'] or {}
    events = dict(l.split() for l in str(((t['receipt'] or {}).get('cgroup_final') or {}).get('memory.events', '')).splitlines() if l)
    sampled = (t['receipt'] or {}).get('sampled') or {}
    checks = {'tmpfs_charged_ge_190MiB': (w.get('memory.current.after_tmp', 0) - w.get('memory.current.before', 0)) >= 190 * MiB,
              'a_child_oom_killed': -9 in (w.get('children_returncodes') or []),
              'oom_kill_event': int(events.get('oom_kill', 0)) >= 1,
              'swap_zero_worker_sampled': w.get('swap_current_max_sampled') == 0,
              'swap_zero_supervisor_sampled': sampled.get('memory.swap.current_max') == 0,
              'swap_current_final_zero': str(((t['receipt'] or {}).get('cgroup_final') or {}).get('memory.swap.current')) == '0',
              'exit_proof': t['exit_proof']['ok']}
    emit('V4', result=summarize(t), checks=checks, passed=all(checks.values()))

    t = shell_test(D, C, 'V5', {'test': 'V5'})
    w = t['worker'] or {}
    checks = {'fork_failed_eagain': w.get('fork_error') == 'EAGAIN', 'spawned_lt_64': 0 < w.get('spawned', 0) < 64,
              'pids_max_64': w.get('pids_max') == '64', 'exit_proof': t['exit_proof']['ok']}
    emit('V5', result=summarize(t), checks=checks, passed=all(checks.values()))

    t = shell_test(D, C, 'V6', {'test': 'V6', 'marker_seconds': 3601})
    left = marker_processes(['sleep 3601'])
    checks = {'orphan_started': (t['worker'] or {}).get('orphan_started') is True,
              'namespace_empty_before_receipt': (t['receipt'] or {}).get('namespace_empty_before_receipt') is True,
              'no_orphan_left': not left, 'exit_proof': t['exit_proof']['ok']}
    emit('V6', result=summarize(t), marker_processes=left, checks=checks, passed=all(checks.values()))

    t = shell_test(D, C, 'V7A', {'test': 'V7A', 'marker_seconds': 3602}, kill_after=5, wall=300)
    left = marker_processes(['sleep 3602', 'sleep 3603'])
    checks = {'supervisor_killed_by_parent': str(t['shell']['killed_by_parent']).startswith('validation_kill_supervisor'),
              'no_marker_left': not left, 'exit_proof': t['exit_proof']['ok'],
              'recorded_as_failed_run': t['receipt'] is None or (t['receipt'] or {}).get('status') != 'WORKER_EXIT_0'}
    emit('V7A', result=summarize(t), marker_processes=left, checks=checks, passed=all(checks.values()))

    t = shell_test(D, C, 'V8', {'test': 'V8'})
    files = {}
    for name in ('f_1KiB.bin', 'f_1MiB.bin', 'f_7.9MiB.bin'):
        data = open(t['dir'] + '/product/' + name, 'rb').read()
        files[name] = {'bytes': len(data), 'sha256': sha_bytes(data), 'b64': base64.b64encode(data).decode()}
    listing = {r['rel']: r for r in ((t['receipt'] or {}).get('product_listing') or [])}
    regular = [r for r in listing.values() if r['type'] == 'file']
    checks = {'receipt_sha_matches_files': all(listing.get(n, {}).get('sha256') == f['sha256'] for n, f in files.items()),
              'sizes': [f['bytes'] for f in files.values()] == [1024, 1 << 20, int(7.9 * (1 << 20))],
              'file_count_le_16': len(os.listdir(t['dir'] + '/product')) <= 16 and len(regular) <= 16,
              'exit_proof': t['exit_proof']['ok'], 'receipt_ok': (t['receipt'] or {}).get('status') == 'WORKER_EXIT_0'}
    emit('V8', result=summarize(t), files=files, checks=checks, passed=all(checks.values()))
    emit('done', mode='MAIN')


def v7b_mode():
    D, C = load_pkg()
    t = shell_test(D, C, 'V7B', {'test': 'V7B', 'marker_seconds': 3604}, wall=600,
                   on_line=lambda row: emit('supervisor_line', row=row))
    emit('V7B_unexpected_return', result=summarize(t))


def postcheck_mode():
    out = {}
    for unit in PAYLOAD['units']:
        show = run(['systemctl', '--user', 'show', unit + '.scope', '-p', 'ActiveState', '-p', 'LoadState'])
        members = []
        for entry in os.listdir('/proc'):
            if entry.isdigit():
                try:
                    if ('/' + unit + '.scope') in open('/proc/%s/cgroup' % entry).read():
                        members.append(int(entry))
                except OSError:
                    pass
        out[unit] = {'show': show.get('stdout', '').strip(), 'members': members}
    emit('units', units=out)
    emit('markers', processes=marker_processes(['sleep 3601', 'sleep 3602', 'sleep 3603', 'sleep 3604', 'sleep 3605',
                                                 'cl61_shell_a1']))
    v2 = ROOT + '/v2'
    emit('v2_parent', listing=sorted(os.listdir(v2)) if os.path.isdir(v2) else None,
         existing_sha256=sha_file(v2 + '/existing.txt') if os.path.exists(v2 + '/existing.txt') else None)
    rows = []
    for base, dirs, files in os.walk(ROOT):
        dirs.sort()
        for name in sorted(dirs) + sorted(files):
            full = os.path.join(base, name)
            s = os.lstat(full)
            rows.append({'path': full, 'type': 'dir' if os.path.isdir(full) else 'file', 'size': s.st_size,
                         'allocated': s.st_blocks * 512, 'mode': oct(s.st_mode),
                         'sha256': sha_file(full) if os.path.isfile(full) and not os.path.islink(full) else None})
    emit('isolation_listing', root=ROOT, entries=rows, files=sum(r['type'] == 'file' for r in rows),
         allocated=sum(r['allocated'] for r in rows) + os.lstat(ROOT).st_blocks * 512)
    emit('done', mode='POSTCHECK')


emit('nvidia_smi', **run(['nvidia-smi']))
{'MAIN': main_mode, 'V7B': v7b_mode, 'POSTCHECK': postcheck_mode}[MODE]()
