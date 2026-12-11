"""CL v0.75 stage C, server side (stdin to python -B -I -; the runner prepends PAYLOAD_B64).  One SSH.  Without -S:
the deployed v4_rules (imported by the driver's load_config / start_problems) needs numpy from site-packages; -B
keeps any bytecode from being written, -I keeps the user site and environment out.
  1. Observe, read-only: nvidia-smi first; identity; loginctl / user manager; the server config (SHA 0fb017ff...);
     the code dir (exactly the 15 files of the stage B manifest, 0444) and the control dir (exactly the config and the
     B-3 acceptance files, SHA each); RPC `status`; the isolation ledgers (v0.60/v0.72 rule: /proc references first,
     then mode=ro&immutable=1 only, stat before/after); statvfs free; the 18 product dirs from batch 9 on; every
     {path, sha256} binding of the config plus e_sha256 / unitraj_source_sha256 / cross_stage_ledger; the interpreter;
     the 2,915 dev scenes of the deployed dev manifest; the driver's own start_problems (resume: batches 6/7 COMMITTED,
     batch 8 ACCEPTANCE field by field) and commit_tokens of every remaining batch -- both imported from the deployed
     code (python -B: nothing written).
  2. Decide (criteria written beforehand, all must hold): see decide().  Four-gate dry run with the deployed
     shared_budget.evaluate: in-flight = RPC in-flight (the old HELD included) + max(configured external, fresh
     isolation total); (A) as the driver evaluates batch 9 (next = R9, future = batches after 9), (B) future = R9 +
     batches after 9 (= 9-20 + dev + 2-5 + 1, the prompt's wording); both must pass.
  3. Only if every criterion holds: the driver's own `launch` subcommand (start_new_session, stdin /dev/null, logs in
     the control dir) with start train-s02-batch-0009 through train-s02-batch-0001; PPID 1 / own session from /proc;
     first log lines; loginctl again.  Any criterion failing -> exit 3, nothing launched.
Sends no signal; writes nothing itself (the launched driver writes what stage C authorises)."""
import base64
import hashlib
import json
import os
import socket
import sqlite3
import stat
import subprocess
import sys
import time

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


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(8 << 20), b''):
            h.update(block)
    return h.hexdigest()


def stat_tuple(path):
    try:
        s = os.stat(path)
        return [s.st_ino, s.st_size, s.st_mtime_ns]
    except OSError:
        return None


def sha_stat(path):
    out = {'path': path, 'exists': os.path.lexists(path), 'is_symlink': os.path.islink(path)}
    try:
        if not os.path.isfile(path):
            out['is_file'] = False
            return out
        out['is_file'] = True
        before = stat_tuple(path)
        out.update(size=before[1], sha256=sha_file(path), stable=before == stat_tuple(path))
    except Exception as exc:
        out['error'] = repr(exc)
    return out


def listing(root):
    out = {}
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for n in sorted(dirs) + sorted(names):
            p = os.path.join(base, n)
            st = os.lstat(p)
            kind = 'f' if stat.S_ISREG(st.st_mode) else 'd' if stat.S_ISDIR(st.st_mode) else 'l' if stat.S_ISLNK(st.st_mode) else 'o'
            rec = {'kind': kind, 'size': st.st_size, 'mode': oct(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if kind == 'f':
                rec['sha256'] = sha_file(p)
            out[os.path.relpath(p, root)] = rec
    return out


def status_rpc(endpoint):
    """RPC `status` only (the op is fixed here)."""
    kind = endpoint['kind']
    sock = socket.socket(socket.AF_UNIX if kind == 'unix' else socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(60)
    try:
        sock.connect(endpoint['path'] if kind == 'unix' else (endpoint.get('host', '127.0.0.1'), int(endpoint['port'])))
        sock.sendall((json.dumps({'op': 'status'}, sort_keys=True) + '\n').encode('utf-8'))
        with sock.makefile('rb') as handle:
            return json.loads(handle.readline(64 * 1024 * 1024).decode('utf-8'))
    finally:
        sock.close()


def proc_refs(paths):
    if not os.path.isdir('/proc'):
        return None
    wanted, found = set(paths), []
    for entry in os.listdir('/proc'):
        if not entry.isdigit():
            continue
        try:
            fds = os.listdir('/proc/%s/fd' % entry)
        except OSError:
            continue
        for fd in fds:
            try:
                target = os.readlink('/proc/%s/fd/%s' % (entry, fd))
            except OSError:
                continue
            if target.endswith(' (deleted)'):
                target = target[:-10]
            if target in wanted:
                found.append({'pid': int(entry), 'path': target})
    return found


def isolation_ledger(db):
    side = {s: stat_tuple(db + s) for s in ('', '-wal', '-shm', '-journal')}
    out = {'path': db, 'stat_before': side, 'open': 'mode=ro&immutable=1'}
    try:
        con = sqlite3.connect('file:' + db + '?mode=ro&immutable=1', uri=True, isolation_level=None)
        try:
            tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")]
            out['tables'] = sorted(tables)
            if 'reservations' in tables:
                out['active_held_reserved_sum'] = con.execute(
                    "SELECT COALESCE(SUM(reserved_bytes),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
                out['active_held_unwritten_sum'] = con.execute(
                    "SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) FROM reservations "
                    "WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
        finally:
            con.close()
    except Exception as exc:
        out['error'] = repr(exc)
    out['stat_after'] = {s: stat_tuple(db + s) for s in ('', '-wal', '-shm', '-journal')}
    return out


def bindings(cfg):
    found = {}

    def walk(n):
        if isinstance(n, dict):
            if isinstance(n.get('path'), str) and isinstance(n.get('sha256'), str):
                found.setdefault(n['path'], set()).add(n['sha256'])
            for v in n.values():
                walk(v)
        elif isinstance(n, list):
            for v in n:
                walk(v)
    walk(cfg)
    for name, digest in cfg['e_sha256'].items():
        found.setdefault(cfg['e_dir'] + '/' + name, set()).add(digest)
    for rel, digest in cfg['unitraj_source_sha256'].items():
        found.setdefault(cfg['unitraj_root'] + '/' + rel, set()).add(digest)
    found.setdefault(cfg['c_dir'] + '/cross_stage_ledger.py', set()).add(cfg['cross_stage_ledger_sha256'])
    return {p: sorted(s) for p, s in sorted(found.items())}


def loginctl(user):
    show = run(['loginctl', 'show-user', user]) if user else {'error': 'no user'}
    lines = (show.get('stdout') or '').splitlines()
    return {'returncode': show.get('returncode'), 'fields': [l for l in lines if not l.startswith('Sessions=')],
            'session_count': len(next((l for l in lines if l.startswith('Sessions=')), 'Sessions=').split('=', 1)[1].split()),
            'user_manager': run(['systemctl', '--user', 'is-system-running']).get('stdout', '').strip()}


def observe():
    obs = {}
    obs['nvidia_smi'] = run(['nvidia-smi'])
    emit('nvidia_smi', **obs['nvidia_smi'])
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, python_version=sys.version, host=run(['hostname']).get('stdout', '').strip())
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    obs['user'] = user
    obs['loginctl'] = loginctl(user)
    emit('loginctl_before', **obs['loginctl'])
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    cfg_path = os.path.join(control, PAYLOAD['config_name'])
    raw = open(cfg_path, 'rb').read()
    obs['config'] = {'path': cfg_path, 'sha256': hashlib.sha256(raw).hexdigest(), 'size': len(raw)}
    cfg = json.loads(raw)
    obs['code_listing'] = listing(code)
    obs['control_listing'] = listing(control)
    emit('config_and_dirs', config=obs['config'], code_listing=obs['code_listing'], control_listing=obs['control_listing'])

    sys.path[:0] = [code, cfg['c_dir']]
    import serial_driver as S
    import d_parent as D
    import shared_budget
    import cross_stage_ledger as C
    try:
        S.load_config(cfg_path, obs['config']['sha256'])
        obs['load_config'] = 'ok'
    except BaseException as exc:
        obs['load_config'] = '%s: %s' % (type(exc).__name__, exc)
    seq = cfg['sequence']
    idx0 = S.ORDER.index(PAYLOAD['start'])
    obs['seq_ids'] = [e['batch_id'] for e in seq]
    obs['idx0'] = idx0
    try:
        resp = status_rpc(cfg['endpoint'])
        obs['status_ok'] = resp.get('ok') is True
        obs['status'] = resp.get('result') or {}
    except Exception as exc:
        obs['status_ok'] = False
        obs['status'] = {}
        obs['status_error'] = repr(exc)
    emit('ledger_status', ok=obs['status_ok'], status=obs['status'], error=obs.get('status_error'))

    iso = PAYLOAD['isolation_root']
    found = []
    for root, dirs, files in os.walk(iso):
        depth = root[len(iso):].count('/')
        dirs[:] = sorted(d for d in dirs if d not in ('scenarios',) and depth < 6)
        found += [os.path.join(root, n) for n in sorted(files) if n.endswith(('.sqlite3', '.sqlite'))]
    found.sort()
    refs = proc_refs([db + s for db in found for s in ('', '-wal', '-shm', '-journal')])
    obs['isolation_files'] = {'count': len(found), 'proc_refs': refs}
    held = {r['path'] for r in (refs or [])}
    obs['isolation'] = []
    for db in found:
        if refs is None or held & {db + s for s in ('', '-wal', '-shm', '-journal')}:
            obs['isolation'].append({'path': db, 'open': 'NOT_OPENED_ACTIVE_REFERENCE_OR_PROC_UNAVAILABLE'})
        else:
            obs['isolation'].append(isolation_ledger(db))
    emit('isolation_ledgers', root=iso, files=obs['isolation_files'], ledgers=obs['isolation'])

    v = os.statvfs(cfg['project_root'])  # the driver's free_bytes()
    obs['free'] = v.f_bavail * v.f_frsize
    emit('free_bytes', path=cfg['project_root'], f_bavail_x_f_frsize=obs['free'], f_bfree_x_f_frsize=v.f_bfree * v.f_frsize)
    obs['products'] = {e['batch_id']: {'output_root': e['output_root'], 'exists': os.path.lexists(e['output_root'])}
                       for e in seq[idx0:]}
    emit('product_dirs', products=obs['products'])

    t0 = time.time()
    obs['bound'] = [{**sha_stat(p), 'expected_sha256': s} for p, s in bindings(cfg).items()]
    obs['interpreter'] = {'path': cfg['python'], 'exists': os.path.lexists(cfg['python']), 'is_file': os.path.isfile(cfg['python']),
                          'executable': os.access(cfg['python'], os.X_OK), 'realpath': os.path.realpath(cfg['python'])}
    emit('bound_files', files=obs['bound'], interpreter=obs['interpreter'], seconds=round(time.time() - t0, 1))
    t0 = time.time()
    dev = json.load(open(os.path.join(code, 'inputs', 'dev_scene_manifest.json'), encoding='utf-8'))
    obs['dev'] = []
    for s in dev['scenes']:
        r = sha_stat(s['path'])
        obs['dev'].append({'path': s['path'], 'ok': r.get('is_file') is True and r.get('sha256') == s['sha256'] and r.get('stable') is True})
    emit('dev_scenes', count=len(obs['dev']), bad=[d['path'] for d in obs['dev'] if not d['ok']][:50],
         bad_count=sum(not d['ok'] for d in obs['dev']), seconds=round(time.time() - t0, 1))

    t0 = time.time()
    try:
        obs['start_problems'] = S.start_problems(cfg, seq, idx0, __import__('pathlib').Path(control), obs['status'], D, C)
    except BaseException as exc:
        obs['start_problems'] = ['start_problems raised %s: %s' % (type(exc).__name__, exc)]
    emit('start_problems', problems=obs['start_problems'], seconds=round(time.time() - t0, 1))
    obs['commit_tokens'] = {}
    for e in seq[idx0:]:
        try:
            obs['commit_tokens'][e['batch_id']] = S.commit_tokens(e, obs['status'])
        except BaseException as exc:
            obs['commit_tokens'][e['batch_id']] = {'ok': False, 'error': '%s: %s' % (type(exc).__name__, exc)}
    emit('commit_tokens', per_batch={b: {k: v for k, v in t.items() if k != 'states'} for b, t in obs['commit_tokens'].items()})
    return obs, cfg, S, D, shared_budget


def four_gates(status, free, external, seq, idx0, S, D, shared_budget):
    nxt = S.reservation_of(seq[idx0], D)
    after = S.future_obligations(seq, idx0, D)
    sums = {'unwritten': status['inflight_unwritten_bytes'] + external,
            'artifacts': [{'stage': s, 'actual_allocated_bytes': v['committed_bytes']} for s, v in status['stages'].items()],
            'reservations': [r for r in status['reservations'] if r['state'] in ('ACTIVE', 'HELD')]}
    budgets = {s: {'cap_bytes': v['cap_bytes'], 'fixed_overhead_bytes': v['fixed_overhead_bytes']} for s, v in status['stages'].items()}
    gcfg = {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets}
    out = {'next_batch': seq[idx0]['batch_id'], 'next_reservation': nxt, 'future_after_next': after['total'],
           'future_items': after['items'], 'production_inflight': status['inflight_unwritten_bytes'], 'external': external}
    for label, future in (('A_driver', after['total']), ('B_including_next', after['total'] + nxt)):
        r = shared_budget.evaluate(sums, gcfg, free, {'autobot_h5': future}, {'autobot_h5': nxt})
        st = r['stages']['autobot_h5']
        base = st['committed'] + st['reserved'] + st['fixed']
        out[label] = {'passed': r['passed'], 'future': future,
                      'readings': {'realtime_free_minus_inflight_minus_next': r['projected_realtime_free'],
                                   'completion_free_minus_inflight_minus_future': r['projected_completion_free'],
                                   'stage_committed_reserved_fixed_plus_future': base + st['future'],
                                   'stage_committed_reserved_fixed_plus_next': base + st['next'],
                                   'floor': shared_budget.FLOOR, 'cap': st['cap']},
                      'evaluate': r}
    return out


def decide(obs, cfg, S, D, shared_budget, payload):
    """Every criterion of stage C (prompt + the B-3 state), each with its numbers; all must hold to launch."""
    checks = {}

    def check(name, ok, **detail):
        checks[name] = {'ok': bool(ok), **detail}
    nv = obs['nvidia_smi']
    check('nvidia_smi_rc0', nv.get('returncode') == 0)
    check('config_sha', obs['config']['sha256'] == payload['config_sha256'], got=obs['config']['sha256'])
    check('load_config', obs['load_config'] == 'ok', result=obs['load_config'])
    check('config_code_sha256_is_v4', cfg['code_sha256'] == payload['code_files'], differ=sorted(
        k for k in set(cfg['code_sha256']) | set(payload['code_files']) if cfg['code_sha256'].get(k) != payload['code_files'].get(k)))
    check('config_resume_start_is_batch9', cfg['resume']['start'] == payload['start'] == 'train-s02-batch-0009', start=cfg['resume']['start'])
    want = {**payload['code_files'], **{'inputs/' + n: s for n, s in payload['inputs'].items()}}
    cl = obs['code_listing']
    files = {k: v for k, v in cl.items() if v['kind'] != 'd'}
    bad = [k for k, s in want.items() if (files.get(k) or {}).get('sha256') != s or (files.get(k) or {}).get('mode') != '0o100444'
           or (files.get(k) or {}).get('kind') != 'f']
    check('code_dir_exact', set(files) == set(want) and {k for k, v in cl.items() if v['kind'] == 'd'} == {'inputs'} and not bad,
          extra=sorted(set(files) - set(want)), missing=sorted(set(want) - set(files)), bad=bad)
    ctl = obs['control_listing']
    cfiles = {k: v.get('sha256') for k, v in ctl.items() if v['kind'] != 'd'}
    wantc = {payload['config_name']: payload['config_sha256'], **payload['control_files']}
    cdirs = sorted(k for k, v in ctl.items() if v['kind'] == 'd')
    check('control_dir_is_b3_state', cfiles == wantc and cdirs == sorted(payload['control_dirs'])
          and all(v['kind'] in ('f', 'd') for v in ctl.values()),
          extra=sorted(set(cfiles) - set(wantc)), missing=sorted(set(wantc) - set(cfiles)),
          changed=sorted(k for k in set(cfiles) & set(wantc) if cfiles[k] != wantc[k]),
          dirs=cdirs, expected_dirs=sorted(payload['control_dirs']))
    rec = 'acceptance/ACCEPTANCE_%s.json' % payload['accepted_token']
    check('acceptance_record_sha', cfiles.get(rec) == payload['acceptance_sha256'], got=cfiles.get(rec))
    st = obs['status']
    check('ledger_status_rpc', obs['status_ok'] and bool(st), error=obs.get('status_error'))
    res = {r['token']: r for r in st.get('reservations', [])}
    nonterm = [r for r in st.get('reservations', []) if r['state'] not in ('COMMITTED', 'CLOSED_RESIDUAL')]
    check('non_terminal_only_old_held', [r['token'] for r in nonterm] == [payload['old_held']], non_terminal=nonterm)
    check('batch8_closed_residual', (res.get(payload['accepted_token']) or {}).get('state') == 'CLOSED_RESIDUAL',
          row=res.get(payload['accepted_token']))
    check('resume_start_problems_empty', obs['start_problems'] == [], problems=obs['start_problems'])
    check('commit_tokens_all_ok', all(t.get('ok') is True for t in obs['commit_tokens'].values()) and len(obs['commit_tokens']) == 18,
          not_ok=[b for b, t in obs['commit_tokens'].items() if t.get('ok') is not True])
    check('product_dirs_absent', len(obs['products']) == 18 and not any(p['exists'] for p in obs['products'].values()),
          existing=[b for b, p in obs['products'].items() if p['exists']])
    iso = obs['isolation']
    opened = [r for r in iso if r.get('open') == 'mode=ro&immutable=1']
    fresh = sum(r.get('active_held_reserved_sum', 0) for r in opened)
    changed = [r['path'] for r in opened if r.get('stat_before') != r.get('stat_after')]
    check('isolation_no_reference_all_opened_unchanged', obs['isolation_files']['proc_refs'] == [] and len(opened) == len(iso)
          and not any('error' in r for r in opened) and not changed, files=len(iso), opened=len(opened), changed=changed,
          errors=[r for r in opened if 'error' in r])
    configured = cfg['external_inflight_bytes']
    check('isolation_fresh_not_above_configured', fresh <= configured, fresh_active_held_reserved_total=fresh, configured=configured,
          fresh_unwritten_total=sum(r.get('active_held_unwritten_sum', 0) for r in opened))
    bound = obs['bound']
    badb = [b['path'] for b in bound if not (b.get('is_file') and b.get('stable') is True and b.get('sha256') in b['expected_sha256'])]
    check('bound_files_present_and_equal', not badb and len(bound) == payload['bound_count'], count=len(bound), bad=badb)
    it = obs['interpreter']
    check('interpreter_present', it['is_file'] and it['executable'], **it)
    check('dev_scenes_present_and_equal', len(obs['dev']) == 2915 and all(d['ok'] for d in obs['dev']),
          count=len(obs['dev']), bad=sum(not d['ok'] for d in obs['dev']))
    check('user_manager_running', obs['loginctl'].get('user_manager') == 'running', user_manager=obs['loginctl'].get('user_manager'))
    gates = None
    if st:
        external = max(configured, fresh)
        gates = four_gates(st, obs['free'], external, cfg['sequence'], obs['idx0'], S, D, shared_budget)
        gates['external_basis'] = {'configured': configured, 'fresh_immutable': fresh, 'used': external, 'rule': 'max (contract §8.4)'}
    check('four_gates_A_driver', bool(gates) and gates['A_driver']['passed'] is True)
    check('four_gates_B_including_next', bool(gates) and gates['B_including_next']['passed'] is True)
    stop = [k for k, v in checks.items() if not v['ok']]
    return {'all_pass': not stop, 'stop_reasons': stop, 'checks': checks, 'four_gate_dry_run': gates}


def stat_fields(pid):
    try:
        raw = open('/proc/%d/stat' % pid).read()
        rest = raw[raw.rfind(')') + 2:].split()
        return {'state': rest[0], 'ppid': int(rest[1]), 'pgid': int(rest[2]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}
    except (OSError, ValueError, IndexError):
        return None


def launch(cfg, obs):
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    argv = [cfg['python'], '-B', '-I', os.path.join(code, 'serial_driver.py'), 'launch', obs['config']['path'],
            obs['config']['sha256'], PAYLOAD['start'], PAYLOAD['through']]
    res = run(argv)
    emit('launch_command', **res)
    try:
        info = json.loads([l for l in res['stdout'].splitlines() if l.startswith('{')][-1])
        pid = int(info['pid'])
    except Exception as exc:
        emit('launch_failed', error=repr(exc))
        emit('done', launched=False)
        sys.exit(5)
    first = fields = stat_fields(pid)
    deadline = time.time() + 15
    while fields and fields['ppid'] != 1 and time.time() < deadline:
        time.sleep(0.5)
        fields = stat_fields(pid) or fields  # keep the last observation if the driver has already exited
    time.sleep(5)
    fields = stat_fields(pid) or fields
    logs = sorted(n for n in os.listdir(control) if n.startswith(info.get('logs', 'driver-')))

    def head(name):
        try:
            return open(os.path.join(control, name), 'rb').read(8192).decode('utf-8', 'replace')
        except OSError:
            return None
    try:
        cmdline = open('/proc/%d/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode()
    except OSError:
        cmdline = None
    emit('driver_started', pid=pid, launch_info=info, first_stat=first, stat=fields, alive=stat_fields(pid) is not None,
         ppid_is_1=bool(fields) and fields['ppid'] == 1, own_session=bool(fields) and fields['sid'] == pid, cmdline=cmdline,
         logs=logs, log_heads={n: head(n) for n in logs}, control_listing=sorted(os.listdir(control)))
    emit('loginctl_after', **loginctl(obs['user']))


def main():
    obs, cfg, S, D, shared_budget = observe()
    verdict = decide(obs, cfg, S, D, shared_budget, PAYLOAD)
    emit('preflight_verdict', **verdict)
    if not verdict['all_pass'] or not PAYLOAD.get('launch'):
        emit('done', launched=False, reason='preflight' if not verdict['all_pass'] else 'launch disabled in payload')
        sys.exit(3 if not verdict['all_pass'] else 0)
    launch(cfg, obs)
    emit('server_clock_end', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    emit('done', launched=True)


if __name__ == '__main__':  # `python -` runs as __main__
    main()
