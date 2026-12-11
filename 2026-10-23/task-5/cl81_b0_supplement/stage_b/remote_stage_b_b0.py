"""CL v0.76.2 stage B, B-0 version (tool fa3c6266), server side (stdin to python -B -I -S -; the runner prepends
PAYLOAD_B64).  One SSH.  Every path comes from the payload.
  1. nvidia-smi first; identity; server clock (CST).
  2. Pre-deploy checks, read-only (STAGE_B_ADDENDUM_B0.md §2 with PROMPT v0.76.2 stage B item 2):
     - target code dir P/code/task_CL76_supplement_v1/ and control-dir supplement/ must not exist; if either exists:
       its full listing (SHA, size, mode, mtime_ns) and the processes referencing it (/proc scan), then stop;
     - no serial_driver process and no other writer process of this project (bound code names on the command line);
     - ledger only by RPC `status`: no ACTIVE reservation; the two tokens COMMITTED, task / output_root / actual
       equal to the configured COMMITTED values;
     - the two COMMITTED receipts SHA-bound, status COMMITTED, token equal, receipt tree_state = configured;
       product dir tree_state (cross_stage_ledger._tree_state, the bound 81af7620) = configured COMMITTED tree_state;
     - the v4 code dir: the 15 files' SHA equal to the v4 PAYLOAD_MANIFEST (2afe0f9f).
     Any problem: exit 3, nothing created.
  3. Deploy: the 16 files of PAYLOAD_MANIFEST_B0 (81bc83a0) into the new code dir and the config beside them; each
     file SHA-checked before writing, written 'xb', fsync, re-read and SHA-checked, mode 0444.  Failure: exit 4,
     nothing more written, nothing removed.
  4. Post-deploy: `sha256sum` of every deployed file against the full manifest SHA; the code dir holds exactly those
     entries.  Any mismatch: exit 5, nothing launched (no re-upload, no change).
  5. supplement_committed.py run <config> <sha> started like B-3 (start_new_session, stdin /dev/null, close_fds,
     cwd = control dir, stdout/stderr in supplement/<first token>/run-launcher-<ns>/); blocking wait with a heartbeat
     line every 60 s; on timeout no kill, no signal (exit 6).  The tool itself runs batch 6 r2, then batch 7 only if
     batch 6 is not BLOCKED.
  6. After exit: every supplement/ file (SHA, size, mode; content packed up to 32 MB); write-scope check (new
     control-dir entries only under supplement/; pre-existing control entries, serial_config_v4.json, acceptance/,
     v4 code dir listing with mtime, both product dirs (listing and tree_state) unchanged; code dir unchanged since
     deploy); both ledger rows by RPC `status`.
The product dirs are never opened for writing; the ledger is never written; nothing is deleted, renamed or killed."""
import base64
import hashlib
import json
import os
import socket
import stat
import subprocess
import sys
import threading
import time
import zlib

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
LOCK = threading.Lock()


def emit(kind, **kw):
    line = json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n'
    with LOCK:
        sys.stdout.write(line)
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
    return {'zlib_b64': base64.b64encode(zlib.compress(data, 9)).decode('ascii'), 'raw_bytes': len(data),
            'sha256': sha_bytes(data)}


def listing(root, with_sha=lambda rel: True):
    """Every entry under root (root itself excluded): kind, size, mode, mtime_ns, SHA for selected regular files."""
    out = {}
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for n in sorted(dirs) + sorted(names):
            p = os.path.join(base, n)
            st = os.lstat(p)
            rel = os.path.relpath(p, root)
            kind = 'f' if stat.S_ISREG(st.st_mode) else 'd' if stat.S_ISDIR(st.st_mode) else 'l' if stat.S_ISLNK(st.st_mode) else 'o'
            rec = {'kind': kind, 'size': st.st_size, 'mode': oct(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if kind == 'f' and with_sha(rel):
                rec['sha256'] = sha_file(p)
            out[rel] = rec
    return out


def lstat_rec(path):
    st = os.lstat(path)
    return {'mode': oct(st.st_mode), 'size': st.st_size, 'mtime_ns': st.st_mtime_ns, 'is_link': os.path.islink(path)}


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


def ledger_rows():
    resp = status_rpc(PAYLOAD['endpoint'])
    return resp, (resp.get('result') or {}).get('reservations') or []


def proc_scan():
    """Processes whose command line names this project and one of the bound code files (read-only /proc)."""
    me = os.getpid()
    found = []
    for name in os.listdir('/proc'):
        if not name.isdigit() or int(name) == me:
            continue
        try:
            cmd = open('/proc/%s/cmdline' % name, 'rb').read().replace(b'\0', b' ').decode('utf-8', 'replace').strip()
            uid = os.stat('/proc/%s' % name).st_uid
        except OSError:
            continue
        hits = [w for w in PAYLOAD['watch_names'] if w in cmd]
        if hits and PAYLOAD['project_root'] in cmd:
            found.append({'pid': int(name), 'uid': uid, 'cmdline': cmd[:2000], 'names': hits})
    return found


def import_ledger_module():
    path = os.path.join(PAYLOAD['c_dir'], 'cross_stage_ledger.py')
    digest = sha_file(path)
    if digest != PAYLOAD['cross_stage_ledger_sha256']:
        return None, 'cross_stage_ledger.py SHA %s differs from %s' % (digest, PAYLOAD['cross_stage_ledger_sha256'])
    sys.path.insert(0, PAYLOAD['c_dir'])
    import cross_stage_ledger as C  # stdlib only; -B: no __pycache__
    return C, None


def control_sha(rel):
    return rel == 'serial_config_v4.json' or rel.split(os.sep)[0] == 'acceptance'


def product_state(C, out):
    from pathlib import Path
    if not os.path.isdir(out) or os.path.islink(out):
        return None, None
    return C._tree_state(Path(out)), listing(out, with_sha=lambda rel: False)


def preflight(C):
    P = PAYLOAD
    problems, info = [], {}
    code, control = P['code_dir'], P['control_dir']
    sup = os.path.join(control, 'supplement')
    from pathlib import Path
    existing = {}
    for label, path in (('code_dir', code), ('control_supplement', sup)):
        if os.path.lexists(path):
            rec = {'path': path, 'lstat': lstat_rec(path)}
            if os.path.isdir(path) and not os.path.islink(path):
                rec['listing'] = listing(path)
            rec['process_references'] = C._processes_referencing(Path(path), {os.getpid()}) if C else 'not scanned'
            existing[label] = rec
            problems.append('%s %s already exists (stop: no overwrite, no removal)' % (label, path))
    info['existing_targets'] = existing

    procs = proc_scan()
    info['processes'] = procs
    drv = [p['pid'] for p in procs if 'serial_driver' in p['cmdline']]
    if drv:
        problems.append('serial_driver process(es) present: %s' % drv)
    others = [p['pid'] for p in procs if p['pid'] not in drv]
    if others:
        problems.append('other writer/driver process(es) of this project present: %s' % others)

    try:
        resp, rows = ledger_rows()
        info['ledger_ok'] = resp.get('ok')
        active = [r for r in rows if r.get('state') == 'ACTIVE']
        info['ledger_non_terminal'] = [r for r in rows if r.get('state') in ('ACTIVE', 'HELD')]
        info['ledger_reservation_count'] = len(rows)
        if resp.get('ok') is not True:
            problems.append('ledger status not ok')
        if active:
            problems.append('ACTIVE reservation(s) present: %s' % [r.get('token') for r in active])
        by_token = {r.get('token'): r for r in rows}
    except Exception as exc:
        problems.append('ledger status RPC failed: %r' % exc)
        by_token = {}

    info['batches'] = {}
    for b in P['batches']:
        bi = {}
        row = by_token.get(b['token'])
        bi['ledger_row'] = row
        if not row or row.get('state') != 'COMMITTED':
            problems.append('%s: ledger state %s, want COMMITTED' % (b['batch_id'], row and row.get('state')))
        else:
            if row.get('task_id') != b['task_id'] or row.get('output_root') != os.path.realpath(b['output_root']):
                problems.append('%s: ledger task/output differs from the config' % b['batch_id'])
            if row.get('actual_written_bytes') != b['committed_actual_bytes']:
                problems.append('%s: ledger actual differs from the configured COMMITTED actual' % b['batch_id'])
        try:
            raw = open(b['receipt']['path'], 'rb').read()
            bi['receipt_sha256'] = sha_bytes(raw)
            if bi['receipt_sha256'] != b['receipt']['sha256']:
                problems.append('%s: receipt SHA differs from the binding' % b['batch_id'])
            rx = json.loads(raw)
            snaps = next((s for s in rx.get('steps', []) if s.get('step') == 'two_snapshots'), None) or {}
            bi['receipt_status'], bi['receipt_token'] = rx.get('status'), rx.get('token')
            if rx.get('status') != 'COMMITTED' or rx.get('token') != b['token']:
                problems.append('%s: receipt is not the COMMITTED receipt of the token' % b['batch_id'])
            if snaps.get('second') != b['committed_tree_state']:
                problems.append('%s: receipt tree_state differs from the configured one' % b['batch_id'])
        except (OSError, ValueError) as exc:
            problems.append('%s: receipt unreadable: %r' % (b['batch_id'], exc))
        try:
            ts, lst = product_state(C, b['output_root'])
        except Exception as exc:
            ts, lst = None, None
            problems.append('%s: product tree_state failed: %r' % (b['batch_id'], exc))
        bi['product_tree_state'], bi['product_listing'] = ts, lst
        if ts is None:
            problems.append('%s: product dir missing or a symlink' % b['batch_id'])
        elif ts != b['committed_tree_state']:
            problems.append('%s: product tree_state differs from the COMMITTED receipt' % b['batch_id'])
        info['batches'][b['batch_id']] = bi

    v4 = P['v4_code_dir']
    if os.path.isdir(v4) and not os.path.islink(v4):
        v4_list = listing(v4)
        info['v4_code_listing'] = v4_list
        for rel, digest in sorted(P['v4_files'].items()):
            rec = v4_list.get(rel)
            if not rec or rec.get('sha256') != digest:
                problems.append('v4 code file %s SHA %s differs from the v4 manifest' % (rel, rec and rec.get('sha256')))
        info['v4_extra_entries'] = sorted(k for k, v in v4_list.items() if v['kind'] != 'd' and k not in P['v4_files'])
    else:
        problems.append('v4 code dir missing')

    if os.path.isdir(control) and not os.path.islink(control):
        info['control_listing'] = listing(control, with_sha=control_sha)
    else:
        problems.append('control dir missing')
    return problems, info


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


def deploy():
    code = PAYLOAD['code_dir']
    written = []
    os.mkdir(code, 0o755)
    for rel in sorted(PAYLOAD['files']):
        parent = os.path.dirname(os.path.join(code, rel))
        if not os.path.isdir(parent):
            os.mkdir(parent, 0o755)
        written.append(put(os.path.join(code, rel), PAYLOAD['files'][rel]))
    cfg = PAYLOAD['config']
    written.append(put(os.path.join(code, cfg['name']), cfg))
    return written


def verify_deployed():
    code = PAYLOAD['code_dir']
    want = {rel: v['sha256'] for rel, v in PAYLOAD['files'].items()}
    want[PAYLOAD['config']['name']] = PAYLOAD['config']['sha256']
    problems = []
    lst = listing(code)
    files = {k: v for k, v in lst.items() if v['kind'] != 'd'}
    dirs = sorted(k for k, v in lst.items() if v['kind'] == 'd')
    want_dirs = sorted({os.path.dirname(r) for r in want if os.path.dirname(r)})
    if dirs != want_dirs:
        problems.append('code dir directories %s, want %s' % (dirs, want_dirs))
    if set(files) != set(want):
        problems.append('code dir entries differ: extra %s, missing %s' % (sorted(set(files) - set(want)), sorted(set(want) - set(files))))
    paths = [os.path.join(code, rel) for rel in sorted(want)]
    s = run(['sha256sum', '--'] + paths)
    by_path = {}
    for line in (s.get('stdout') or '').splitlines():
        digest, _, p = line.partition('  ')
        by_path[p] = digest
    rows = []
    for rel in sorted(want):
        p = os.path.join(code, rel)
        rec = files.get(rel) or {}
        row = {'file': rel, 'manifest_sha256': want[rel], 'sha256sum': by_path.get(p), 'python_sha256': rec.get('sha256'),
               'size': rec.get('size'), 'mode': rec.get('mode'), 'mtime_ns': rec.get('mtime_ns')}
        row['ok'] = row['sha256sum'] == row['python_sha256'] == want[rel] and rec.get('kind') == 'f' and rec.get('mode') == '0o100444'
        if not row['ok']:
            problems.append('%s: sha256sum %s / mode %s differs from the manifest %s' % (rel, row['sha256sum'], row['mode'], want[rel]))
        rows.append(row)
    if s.get('returncode') != 0:
        problems.append('sha256sum returncode %s' % s.get('returncode'))
    return problems, rows, lst, s


def proc_stat(pid):
    try:
        raw = open('/proc/%d/stat' % pid).read()
        rest = raw[raw.rfind(')') + 2:].split()
        return {'state': rest[0], 'ppid': int(rest[1]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}
    except (OSError, ValueError, IndexError):
        return None


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, python_version=sys.version, host=run(['hostname']).get('stdout', '').strip())
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    P = PAYLOAD
    code, control = P['code_dir'], P['control_dir']

    C, err = import_ledger_module()
    if C is None:
        emit('preflight', ok=False, problems=[err], info=None)
        emit('done', supplement='NOT_RUN', reason='preflight')
        sys.exit(3)
    problems, info = preflight(C)
    emit('preflight', ok=not problems, problems=problems, info=info)
    if problems:
        emit('done', supplement='NOT_RUN', reason='preflight')
        sys.exit(3)

    try:
        written = deploy()
    except Exception as exc:
        emit('deploy_failed', error='%s: %s' % (type(exc).__name__, exc))
        emit('done', supplement='NOT_RUN', reason='deploy')
        sys.exit(4)
    emit('deployed', code_dir=code, files=written)

    vproblems, rows, code_list, s = verify_deployed()
    emit('deploy_verified', ok=not vproblems, problems=vproblems, rows=rows, sha256sum=s)
    if vproblems:
        emit('done', supplement='NOT_RUN', reason='deploy verification')
        sys.exit(5)

    cfg_path = os.path.join(code, P['config']['name'])
    argv = [P['python'], '-B', '-I', os.path.join(code, 'supplement_committed.py'), 'run', cfg_path, P['config']['sha256']]
    logdir = os.path.join(control, 'supplement', P['batches'][0]['token'], 'run-launcher-%d' % time.time_ns())
    os.makedirs(logdir)
    out = open(os.path.join(logdir, 'tool.stdout.log'), 'xb')
    errf = open(os.path.join(logdir, 'tool.stderr.log'), 'xb')
    try:
        child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=errf, cwd=control,
                                 start_new_session=True, close_fds=True)
    finally:
        out.close()
        errf.close()
    seen = proc_stat(child.pid)
    emit('supplement_started', pid=child.pid, argv=argv, logdir=logdir, stat=seen,
         own_session=bool(seen) and seen['sid'] == child.pid, parent_pid=os.getpid())

    t0 = time.time()
    stop = threading.Event()

    def beat():
        while not stop.wait(60):
            try:
                emit('heartbeat', elapsed_seconds=round(time.time() - t0))
            except Exception:
                return
    threading.Thread(target=beat, daemon=True).start()
    try:
        rc = child.wait(timeout=P['wait_seconds'])
    except subprocess.TimeoutExpired:
        stop.set()
        emit('wait_timeout', seconds=round(time.time() - t0), note='the supplement keeps running in its own session; no kill, no signal')
        emit('done', supplement='STILL_RUNNING')
        sys.exit(6)
    stop.set()
    emit('supplement_exited', returncode=rc, elapsed_seconds=round(time.time() - t0))

    sup = os.path.join(control, 'supplement')
    collected = []
    for rel, rec in sorted(listing(sup).items()):
        if rec['kind'] != 'f':
            continue
        p = os.path.join(sup, rel)
        item = {'path': p, 'size': rec['size'], 'mode': rec['mode'], 'mtime_ns': rec['mtime_ns'], 'sha256': rec['sha256']}
        if rec['size'] <= 32 << 20:
            item['content'] = pack(open(p, 'rb').read())
        collected.append(item)
    emit('control_files', root=sup, files=collected)

    before = info['control_listing']
    after = listing(control, with_sha=control_sha)
    new = sorted(set(after) - set(before))
    outside = [k for k in new if k.split(os.sep)[0] != 'supplement']
    changed = sorted(k for k in before if after.get(k) != before[k])
    code_after = listing(code)
    v4_after = listing(P['v4_code_dir'])
    products = {}
    for b in P['batches']:
        ts, lst = product_state(C, b['output_root'])
        pb = info['batches'][b['batch_id']]
        products[b['batch_id']] = {'tree_state_after': ts, 'tree_state_unchanged': ts == pb['product_tree_state'] == b['committed_tree_state'],
                                   'listing_unchanged': lst == pb['product_listing'], 'listing_after': lst}
    ok = (not outside and not changed and code_after == code_list and v4_after == info['v4_code_listing']
          and all(v['tree_state_unchanged'] and v['listing_unchanged'] for v in products.values()))
    emit('write_scope', ok=ok, new_control_entries=new, outside_scope=outside, changed_preexisting_control_entries=changed,
         code_dir_unchanged_since_deploy=code_after == code_list, v4_code_dir_unchanged=v4_after == info['v4_code_listing'],
         products=products)
    try:
        resp, rows = ledger_rows()
        tokens = {b['token'] for b in P['batches']}
        emit('ledger_after', ok=resp.get('ok'), token_rows=[r for r in rows if r.get('token') in tokens],
             non_terminal=[r for r in rows if r.get('state') in ('ACTIVE', 'HELD')], reservation_count=len(rows))
    except Exception as exc:
        emit('ledger_after', ok=False, error=repr(exc))
    records = {b['token']: os.path.isfile(os.path.join(sup, 'SUPPLEMENT_%s.json' % b['token'])) for b in P['batches']}
    emit('server_clock_end', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    emit('done', supplement='FINISHED', tool_returncode=rc, records=records, write_scope_ok=ok)
    sys.exit(0 if rc == 0 and all(records.values()) and ok else 1)


if __name__ == '__main__':  # `python -` runs as __main__
    main()
