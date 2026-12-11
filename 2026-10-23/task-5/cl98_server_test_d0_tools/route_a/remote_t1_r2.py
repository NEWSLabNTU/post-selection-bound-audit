"""CL v0.98 route A, the next T0 + T1 unit: copy of remote_t0t1.py (e0cfd7b8...), which adds only the route-chain read groups of the rev4 entry (note dc8fa0db...).  One SSH with stop points (approval note 366c7006..., rulings 3479f038..., prompt e08c56ba...; earlier in this list wins).  Sent on stdin to the server's
python -B -I -S - ; the runner prepends the line  PAYLOAD_B64 = '...' , so this file holds no path or batch identity of its own.  The read functions are copied from CL v0.97
remote_lib_cl97.py (e924262a...), itself from CL96 and CL90: every component lstat'ed, any link refused, four read states, bounded reads, no change during the read.

Order and stop points:
  1 nvidia-smi with compute-apps, identity, clock, boot id, the two named process variables;
  2 make the new deploy directory, write each file exclusively, read each back: any difference stops here;
  3 T0, read only: named source files, the route-chain files, resolution-chain files, .pth files, the twelve batch receipts.  The target packages are not imported, no product is read, no directory is surveyed;
  4 generate the T1 config by t1_config(): any failed condition stops here and T1 does not run;
  5 T1, empty approval table, through the deployed launcher.  Its own output goes to files in the deploy directory, then is read back with a limit.

Writes: only inside the deploy directory, exclusively, never overwritten, never removed.  This script sends nothing to any process.  When the T1 wait limit passes, that is recorded and this script
ends; the T1 process is left as it is.  What T1 itself may write is not bounded here: normal site, the .pth files and third-party imports can have side effects."""
import base64
import hashlib
import json
import os
import re
import selectors
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
PAYLOAD_SHA = hashlib.sha256(PAYLOAD_B64.encode('ascii')).hexdigest()  # noqa: F821
TOOL_VERSION = PAYLOAD['tool_version']
DEPLOY = PAYLOAD['deploy']
T0 = PAYLOAD['t0']
T1 = PAYLOAD['t1']
CAPS = PAYLOAD['caps']
DDIR = DEPLOY['dir']
T1DIR = DDIR + '/' + DEPLOY['t1_subdir']
BOOT_ID_FILE = '/proc/sys/kernel/random/boot_id'
PRESENT, ABSENT, FAILED, NOT_CHECKED = 'present', 'confirmed_absent', 'read_failed', 'not_checked'
KIB = 1024
TEXT_CAP = 64 * KIB
CHUNK = 1 << 20
WHITELIST = (('nvidia-smi',), ('date',))
PLACEHOLDER = '__PENDING_DECISION__'
ITEM_ERRORS = {}
EXTRA_READ = set()


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    sys.stdout.write(json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


class Refused(ValueError):
    pass


def state_of(exc):
    """confirmed_absent only for ENOENT; a refusal was not looked at; every other failure says nothing about existence."""
    if isinstance(exc, Refused):
        return NOT_CHECKED
    if isinstance(exc, FileNotFoundError):
        return ABSENT
    return FAILED


def err(exc):
    out = {'error': repr(exc), 'state': state_of(exc)}
    if isinstance(exc, Refused):
        out['refused'] = True
    if isinstance(exc, OSError):
        out.update(errno=exc.errno, strerror=exc.strerror, filename=exc.filename)
    return out


def item(section, label, fn, **extra):
    """One read; its result (a dict) or its exception becomes one row; never raises on a read failure."""
    row = {'item': label}
    row.update(extra)
    try:
        res = fn()
    except Exception as exc:
        ITEM_ERRORS[section] = ITEM_ERRORS.get(section, 0) + 1
        row.update(err(exc))
        emit(section, row)
        return None
    if res is not None:
        row.update(res)
        if 'error' in res:
            ITEM_ERRORS[section] = ITEM_ERRORS.get(section, 0) + 1
    emit(section, row)
    return res


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_components(path):
    """lstat every component from the root down, never following a link; any symlink is an unauthorized link.  ENOENT and permission errors propagate as they are."""
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise Refused('unauthorized symlink component: %s' % cur)
    return s


def exact_files():
    return {r['path'] for r in T0['files']} | {r['path'] for r in T0['receipts']} | EXTRA_READ


def guard(path):
    """The only way to a file: the name is judged as text against the list, then the path is verified component by component."""
    if not isinstance(path, str) or not path.startswith('/') or os.path.normpath(path) != path:
        raise Refused('not a normal absolute path: %r' % (path,))
    if path not in exact_files():
        raise Refused('not on the read list: %s' % path)
    s = check_components(path)
    if not stat.S_ISREG(s.st_mode):
        raise Refused('not a regular file: %s' % path)
    return s


def bounded_read(path, cap):
    """A whole file or no content: over the cap nothing is read; changed during the read, no content.  Returns (data or None, meta)."""
    s = guard(path)
    meta = {'path': path, 'state': PRESENT, 'size': s.st_size, 'mode': oct(s.st_mode), 'mtime_ns': s.st_mtime_ns, 'cap_bytes': cap, 'complete': False, 'cap_hit': False, 'sha256': None}
    if s.st_size > cap:
        meta.update(cap_hit=True, incomplete_reason='over_cap')
        return None, meta
    with open(path, 'rb') as fh:
        st = os.fstat(fh.fileno())
        if (st.st_dev, st.st_ino) != (s.st_dev, s.st_ino):
            raise Refused('the file changed between its check and its open')
        data = fh.read(cap + 1)
        after = os.fstat(fh.fileno())
    final = check_components(path)
    if len(data) != s.st_size or (after.st_size, after.st_mtime_ns) != (s.st_size, s.st_mtime_ns) or (final.st_ino, final.st_size, final.st_mtime_ns) != (s.st_ino, s.st_size, s.st_mtime_ns):
        meta.update(incomplete_reason='changed_during_read')
        return None, meta
    meta.update(complete=True, sha256=sha(data))
    return data, meta


def send_parts(section, label, data):
    """Content in base64 parts; the runner joins them and compares the SHA."""
    parts = (len(data) + CHUNK - 1) // CHUNK
    for i in range(parts):
        emit(section, {'item': label, 'part': i, 'parts': parts, 'b64': base64.b64encode(data[i * CHUNK:(i + 1) * CHUNK]).decode('ascii')})


def allowed(argv):
    return bool(argv) and all(isinstance(a, str) for a in argv) and any(tuple(argv[:len(w)]) == w for w in WHITELIST)


def run_cmd(argv, cap=TEXT_CAP):
    if not allowed(argv):
        raise ValueError('command not in the whitelist: %r' % (argv,))
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, env=env)
    except FileNotFoundError as exc:  # a missing program is a failed read, not a statement about the thing it would read
        raise RuntimeError('command not found: %s' % argv[0]) from exc
    bufs, totals = {'out': b'', 'err': b''}, {'out': 0, 'err': 0}
    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ, 'out')
    sel.register(proc.stderr, selectors.EVENT_READ, 'err')
    open_pipes = 2
    while open_pipes:
        for key, _ in sel.select():
            data = os.read(key.fileobj.fileno(), 65536)
            if not data:
                sel.unregister(key.fileobj)
                open_pipes -= 1
            else:
                totals[key.data] += len(data)
                if len(bufs[key.data]) < cap:
                    bufs[key.data] += data[:cap - len(bufs[key.data])]
    sel.close()
    rc = proc.wait()
    proc.stdout.close()
    proc.stderr.close()
    return {'argv': argv, 'returncode': rc, 'stdout': bufs['out'].decode('utf-8', 'replace'), 'stdout_bytes': totals['out'], 'stderr': bufs['err'].decode('utf-8', 'replace'), 'stderr_bytes': totals['err'],
            'cap_bytes': cap, 'cap_hit': totals['out'] > cap or totals['err'] > cap, 'complete': totals['out'] <= cap and totals['err'] <= cap}


def s_gpu(section):
    item(section, 'nvidia-smi', lambda: run_cmd(['nvidia-smi']))
    item(section, 'query-compute-apps', lambda: run_cmd(['nvidia-smi', '--query-compute-apps=pid,process_name,used_memory', '--format=csv']))


def s_identity(ctx):
    S = 'identity_time'

    def ident():
        import pwd
        uid = os.getuid()
        return {'uid': uid, 'euid': os.geteuid(), 'user': pwd.getpwuid(uid).pw_name, 'hostname': socket.gethostname(), 'tool_version': TOOL_VERSION, 'payload_sha256': PAYLOAD_SHA, 'remote_script_sha256': PAYLOAD.get('remote_script_sha256'),
                'python': sys.version, 'executable': sys.executable, 'flags_no_site': sys.flags.no_site, 'pid': os.getpid(), 'python_localtime': time.strftime('%Y-%m-%dT%H:%M:%S%z %Z', time.localtime()), 'time_ns': time.time_ns()}
    ctx['identity'] = item(S, 'identity', ident)
    item(S, 'date', lambda: run_cmd(['date', '+%Y-%m-%dT%H:%M:%S%z %Z']))

    def boot():
        with open(BOOT_ID_FILE, 'rb') as fh:
            return {'state': PRESENT, 'text': fh.read(TEXT_CAP).decode('utf-8', 'replace').strip()}
    res = item(S, 'boot_id', boot)
    ctx['boot_id'] = (res or {}).get('text')
    names = sorted(T1['required_process_env'])
    ctx['process_env'] = {n: ({'state': 'set', 'value': os.environ.get(n)} if n in os.environ else {'state': 'unset'}) for n in names}
    emit(S, {'item': 'named_process_env', 'values': ctx['process_env'], 'note': 'only the named variables; the launcher sets an unset one and refuses another value'})


def write_exclusive(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def s_deploy(ctx):
    """Exclusive directory, exclusive files, each read back.  Returns True only if every file is what the payload bound.  What was made stays, whatever happens."""
    S = 'deploy'
    parent = os.path.dirname(DDIR)
    try:
        if not stat.S_ISDIR(check_components(parent).st_mode):
            raise Refused('not a directory: %s' % parent)
        if os.path.normpath(DDIR) != DDIR or not DDIR.startswith(PAYLOAD['project_root'] + '/'):
            raise Refused('deploy directory outside the project root: %s' % DDIR)
        os.mkdir(DDIR, 0o755)
    except Exception as exc:
        emit(S, err(exc), item='directory', path=DDIR, made=False, note='nothing written; nothing overwritten')
        return False
    emit(S, {'item': 'directory', 'path': DDIR, 'made': True})
    ok = True
    for name, spec in sorted(DEPLOY['files'].items()):
        path = DDIR + '/' + name
        try:
            data = base64.b64decode(spec['b64'])
            if sha(data) != spec['sha256']:
                raise Refused('payload bytes of %s differ from the bound SHA' % name)
            write_exclusive(path, data, 0o444)
            EXTRA_READ.add(path)
            back, meta = bounded_read(path, max(CAPS['other'], len(data)))
            equal = back is not None and meta['sha256'] == spec['sha256'] and stat.S_IMODE(int(meta['mode'], 8)) == 0o444
            emit(S, {'item': 'file', 'name': name, 'path': path, 'sha256': meta['sha256'], 'bound_sha256': spec['sha256'], 'mode': meta['mode'], 'size': meta['size'], 'equal': equal})
            ok = ok and equal
        except Exception as exc:
            emit(S, err(exc), item='file', name=name, path=path, equal=False, note='not removed, not repaired')
            ok = False
        if not ok:
            break
    return ok


def s_t0(ctx):
    """Every named file: a complete read with its SHA, or a state saying why not.  Absent is only what ENOENT says."""
    rows = {}
    for spec in T0['files']:
        want = spec.get('cl92_sha256')
        row = {'path': spec['path'], 'group': spec['group'], 'rel': spec['rel'], 'cl92_sha256': want, 'first_read': want is None, 'sha256': None, 'complete': False}
        data = None
        try:
            data, meta = bounded_read(spec['path'], CAPS['other'])
            row.update(meta)
            row['equal_to_cl92'] = None if want is None or meta['sha256'] is None else meta['sha256'] == want
        except Exception as exc:
            ITEM_ERRORS['t0_file'] = ITEM_ERRORS.get('t0_file', 0) + 1
            row.update(err(exc))
        emit('t0_file', row, item=spec['path'])
        rows[spec['path']] = row
        if data is not None:
            send_parts('t0_content', spec['path'], data)
    ctx['t0_rows'] = rows


def scan_pth(purelib):
    """The .pth names of the purelib, no link followed, nothing opened.  Bounded; over the limit says so."""
    if not stat.S_ISDIR(check_components(purelib).st_mode):
        raise Refused('not a directory: %s' % purelib)
    names, seen, hit = [], 0, False
    with os.scandir(purelib) as it:
        for entry in it:
            seen += 1
            if seen > T0['purelib_entry_cap']:
                hit = True
                break
            if entry.name.endswith('.pth'):
                names.append(entry.name)
    return {'state': PRESENT, 'pth_names': sorted(names), 'entries_seen': seen, 'cap_hit': hit, 'complete': not hit}


def s_receipts(ctx):
    """The twelve named receipts.  A SHA different from the registered one is registered and nothing is extracted or looked up further; the content goes out only on an equal SHA."""
    for spec in T0['receipts']:
        def one(spec=spec):
            data, meta = bounded_read(spec['path'], CAPS['receipt'])
            meta.update(batch=spec['batch'], registered_sha256=spec['sha256'], equal_to_registered=None if meta['sha256'] is None else meta['sha256'] == spec['sha256'])
            if meta['equal_to_registered'] is True:
                send_parts('receipt_content', spec['batch'], data)
            return meta
        item('receipt', spec['batch'], one, path=spec['path'])


def t1_config(template, approved, rows, pth_scan, process_env, entry_code, interpreter_seen):
    """The deterministic generation rule, written out in the application.  (config document or None, stop reasons, record).  Only the fields T1 reads are filled; every other field stays as the template has it.
    A file bound in CL92 is filled only if T0 read the same SHA.  A file CL92 has no value for is filled as first read and listed apart.  An incomplete read of a file T1 itself needs stops T1;
    an incomplete read of a file only later tests need stays a listed gap (18:26 point 3)."""
    stops, gaps, first_read, compared, optional_absent = [], [], [], [], []
    if interpreter_seen != approved['interpreter_path']:
        stops.append('the running interpreter %s is not the approved one' % interpreter_seen)
    for name, value in sorted(approved['required_process_env'].items()):
        seen = process_env.get(name) or {}
        if seen.get('state') == 'set' and seen.get('value') != value:
            stops.append('%s is already set to another value in this session' % name)
    if not pth_scan or pth_scan.get('complete') is not True:
        stops.append('the purelib .pth listing is not complete')
    elif pth_scan['pth_names'] != sorted(approved['accepted_pth']):
        stops.append('.pth files in the purelib differ from the accepted four: %s' % pth_scan['pth_names'])
    filled = {'pth': {}, 'source': {}, 'import': {}}
    for path, row in sorted(rows.items()):
        group, rel, want, got = row.get('group'), row.get('rel'), row.get('cl92_sha256'), row.get('sha256')
        needed_by_t1 = group in ('pth', 'source', 'route_chain', 'route_chain_optional')
        complete = row.get('complete') is True and isinstance(got, str)
        if want is not None:
            compared.append({'path': path, 'cl92': want, 't0': got})
            if complete and got != want:
                stops.append('%s: CL92 read %s, T0 read %s; the environment may have changed, or a binding is wrong' % (path, want, got))
                continue
            if row.get('state') == ABSENT:
                stops.append('%s: CL92 read it, T0 finds it absent' % path)
                continue
        if group == 'route_chain_optional' and row.get('state') == ABSENT:
            optional_absent.append(rel)
            continue
        if not complete:
            if needed_by_t1:
                stops.append('%s: T1 needs this file and T0 has no complete read (%s)' % (path, row.get('state')))
            else:
                gaps.append({'path': path, 'group': group, 'state': row.get('state'), 'reason': row.get('incomplete_reason') or row.get('error')})
            continue
        if want is None:
            first_read.append({'path': path, 'group': group, 'sha256': got})
        filled['pth' if group == 'pth' else 'source' if group in ('source', 'route_chain', 'route_chain_optional') else 'import'][rel] = got
    if set(filled['pth']) != set(approved['accepted_pth']) and not any('.pth' in s for s in stops):
        stops.append('the four .pth files are not all bound')
    if not filled['import']:
        stops.append('no bound import file has a complete read')
    if approved['base_dataset_rel'] not in filled['source']:
        stops.append('the bound base_dataset has no complete read')
    if approved['approved_environment_exceptions'] != []:
        stops.append('the approval table must be empty')
    if approved['accelerator'] != 'cpu' or approved['run_phase'] != 'server_test':
        stops.append('this T1 is accelerator cpu, run_phase server_test')
    record = {'gaps': gaps, 'route_chain_optional_absent': optional_absent, 'first_read': first_read, 'compared_to_cl92': compared, 'stops': stops, 'filled_counts': {k: len(v) for k, v in filled.items()},
              'evidence_level': 'first-read values let T1 check against this same observation; they do not independently prove compatibility (18:26 point 3)'}
    if stops:
        return None, stops, record
    doc = json.loads(json.dumps(template))
    doc['status'] = 'T1_IMPORT_CHECK_ONLY'
    doc['notice'] = 'Generated by the approved rule for one import check: not a training config, not a freeze, approves nothing else.'
    values = {'run_phase': approved['run_phase'], 'accelerator': approved['accelerator'], 'approved_environment_exceptions': [], 'interpreter_path': approved['interpreter_path'],
              'site_pth_bindings': {'purelib': approved['purelib'], 'files': filled['pth']}, 'entry_code_sha256': entry_code, 'bound_import_sha256': filled['import'],
              'required_process_env': approved['required_process_env'], 'unitraj_root': approved['unitraj_root'], 'bound_source_sha256': filled['source']}
    for name, value in values.items():
        doc['fields'][name]['value'] = value
    return doc, [], record


def config_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')


def s_t1(ctx, config_path, config_sha):
    """One start of the deployed launcher, cwd the deploy directory, stdin /dev/null, its output in two exclusive files, its own session.  Waits with a limit; sends nothing."""
    out_path, err_path = T1DIR + '/t1.stdout', T1DIR + '/t1.stderr'
    argv = [T1['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', 'segment', '--config', config_path, '--config-sha256', config_sha, '--stop-after', 'imports']
    emit('t1_start', argv=argv, wait_seconds=T1['wait_seconds'], note='from here this T1 counts as run, whatever follows')
    out_fd = os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True)
    finally:
        os.close(out_fd)
        os.close(err_fd)
    deadline = time.monotonic() + T1['wait_seconds']
    rc = None
    while rc is None and time.monotonic() < deadline:
        rc = proc.poll()
        if rc is None:
            time.sleep(T1['poll_seconds'])
    if rc is None:
        rc = proc.poll()
    emit('t1_end', pid=proc.pid, returncode=rc, wait_limit_passed=rc is None, note='a process still running is left as it is; nothing is sent to it')
    EXTRA_READ.update((out_path, err_path))
    for label, path in (('stdout', out_path), ('stderr', err_path)):
        def one(path=path):
            data, meta = bounded_read(path, CAPS['t1_output'])
            if data is not None:
                send_parts('t1_output_content', label, data)
            return meta
        item('t1_output', label, one)
    return rc


def main():
    ctx = {}
    s_gpu('nvidia_smi')
    s_identity(ctx)
    ident = ctx.get('identity') or {}
    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):
        emit('done', reached='identity', t1_run=False, reason='account or host differs', tool_version=TOOL_VERSION)
        return
    if not s_deploy(ctx):
        emit('done', reached='deploy', t1_run=False, reason='deploy stop point', tool_version=TOOL_VERSION)
        return
    s_t0(ctx)
    pth_scan = item('t0_purelib', 'pth_scan', lambda: scan_pth(T0['purelib']))
    s_receipts(ctx)
    doc, stops, record = t1_config(T1['template'], T1['approved'], ctx['t0_rows'], pth_scan, ctx['process_env'], {n: s['sha256'] for n, s in DEPLOY['files'].items()}, sys.executable)
    emit('t1_config_rule', record)
    if stops:
        emit('done', reached='t1_config', t1_run=False, reason='config stop point', stops=stops, tool_version=TOOL_VERSION)
        return
    data = config_bytes(doc)
    config_path = T1DIR + '/' + DEPLOY['config_name']
    try:
        os.mkdir(T1DIR, 0o755)
        write_exclusive(config_path, data, 0o444)
        EXTRA_READ.add(config_path)
        back, meta = bounded_read(config_path, max(CAPS['other'], len(data)))
        if back != data:
            raise Refused('the config reads back differently')
    except Exception as exc:
        emit('t1_config', err(exc), written=False, note='not removed, not repaired')
        emit('done', reached='t1_config', t1_run=False, reason='config could not be written', tool_version=TOOL_VERSION)
        return
    config_sha = sha(data)
    emit('t1_config', written=True, path=config_path, sha256=config_sha, size=len(data), mode=meta['mode'], approved_environment_exceptions=doc['fields']['approved_environment_exceptions']['value'])
    send_parts('t1_config_content', 'config', data)
    rc = s_t1(ctx, config_path, config_sha)
    s_gpu('nvidia_smi_after')
    emit('done', reached='t1', t1_run=True, t1_returncode=rc, item_errors=dict(ITEM_ERRORS), tool_version=TOOL_VERSION, note='this says what happened; rc 0 of T1 is an import check on this observation, not a compatibility or training statement')


if __name__ == '__main__':
    main()
