"""CL v0.98 CSHA: the one start SSH.  Sent on stdin to the server's Python with -B -I -S.  Not approved until its own approval: it is not to be sent before that.

Order and stop points:
  1 nvidia-smi (recorded only, the card decides nothing here), identity, clock, boot id;
  2 read only: the ledger daemon answers status, nothing is ACTIVE, the free space stays above the floor, each adopted root has its ledger row with the registered token, state and path; KillUserProcesses and this account's linger state; each registered receipt, whole, against its SHA; a look (lstat, no open) at each target;
  3 make the new deploy directory, each file exclusive and read back, frozen files, then the job file, exclusively;
  4 start job_csha.py in its own session, stdin /dev/null, its output in the job directory; record its PID, start ticks, argv; end.

Writes: inside the new deploy directory only, exclusively, never overwritten, never removed.  The target files are not opened here.  The ledger gets one read-only status request."""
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
LEDGER = PAYLOAD['ledger']
CAPS = PAYLOAD['caps']
LOGIND = PAYLOAD['logind']
DDIR = DEPLOY['dir']
JOB_DIR = DDIR + '/job'
STATUS_REQUEST = b'{"op": "status"}\n'
BOOT_ID_FILE = '/proc/sys/kernel/random/boot_id'
KIB = 1024
TEXT_CAP = 64 * KIB
BUSCTL_KILL = ['busctl', '--system', 'get-property', 'org.freedesktop.login1', '/org/freedesktop/login1', 'org.freedesktop.login1.Manager', 'KillUserProcesses']
WHITELIST = (('nvidia-smi',), ('date',), ('ps',), tuple(BUSCTL_KILL))
KILL_LINE = re.compile(r'^\s*KillUserProcesses\s*=\s*(\S*)\s*$')
TRUE_WORDS, FALSE_WORDS = ('yes', 'true', 'on', '1'), ('no', 'false', 'off', '0')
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


def err(exc):
    return {'error': repr(exc)[:1500]}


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
    row.update(res)
    emit(section, row)
    return res


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_components(path):
    """lstat every component from the root down, never following a link; any symlink is an unauthorized link."""
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise Refused('unauthorized symlink component: %s' % cur)
    return s


def guard(path):
    if not isinstance(path, str) or not path.startswith('/') or os.path.normpath(path) != path:
        raise Refused('not a normal absolute path: %r' % (path,))
    if path not in EXTRA_READ:
        raise Refused('not on the read list: %s' % path)
    s = check_components(path)
    if not stat.S_ISREG(s.st_mode):
        raise Refused('not a regular file: %s' % path)
    return s


def bounded_read(path, cap):
    """A whole file or no content."""
    s = guard(path)
    meta = {'path': path, 'size': s.st_size, 'mode': oct(s.st_mode), 'cap_bytes': cap, 'complete': False, 'sha256': None}
    if s.st_size > cap:
        return None, meta
    with open(path, 'rb') as fh:
        data = fh.read(cap + 1)
    if len(data) != s.st_size:
        return None, meta
    meta.update(complete=True, sha256=sha(data))
    return data, meta


def run_cmd(argv, cap=TEXT_CAP):
    if not (bool(argv) and all(isinstance(a, str) for a in argv) and any(tuple(argv[:len(w)]) == w for w in WHITELIST)):
        raise ValueError('command not in the whitelist: %r' % (argv,))
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, env=env)
    except FileNotFoundError as exc:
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
    return {'argv': argv, 'returncode': rc, 'stdout': bufs['out'].decode('utf-8', 'replace'), 'stderr': bufs['err'].decode('utf-8', 'replace'), 'complete': totals['out'] <= cap and totals['err'] <= cap}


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
            return {'text': fh.read(TEXT_CAP).decode('utf-8', 'replace').strip()}
    item(S, 'boot_id', boot)


def exists_at_all(path):
    try:
        os.lstat(path)
    except FileNotFoundError:
        return False
    return True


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


def write_read_back(path, data):
    write_exclusive(path, data, 0o444)
    EXTRA_READ.add(path)
    back, meta = bounded_read(path, max(CAPS['other'], len(data)))
    if back != data:
        raise Refused('%s reads back differently' % path)
    return sha(data)


# ---------------------------------------------------------------- the ledger


def read_status():
    """The one socket send of this script: the read-only status request."""
    if not stat.S_ISSOCK(check_components(LEDGER['socket']).st_mode):
        raise Refused('the ledger endpoint is not a socket')
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(60)
    s.connect(LEDGER['socket'])
    s.sendall(STATUS_REQUEST)
    line = s.makefile('rb').readline(64 << 20)
    s.close()
    resp = json.loads(line)
    if resp.get('ok') is not True or not isinstance(resp.get('result'), dict):
        raise Refused('status refused: %r' % (resp.get('error'),))
    return resp['result']


def check_ledger():
    """The daemon answers, nothing is ACTIVE, the bound write ceiling leaves the free space over the floor, and each adopted root is the one registered: its token, state and path.  The job reserves nothing; the application says why."""
    status = read_status()
    rows = status.get('reservations') or []
    problems = []
    active = [r.get('task_id') for r in rows if r.get('state') == 'ACTIVE']
    if active:
        problems.append('ACTIVE reservations exist: %s' % active)
    free = status.get('current_free_bytes')
    if type(free) is not int or free - status.get('inflight_unwritten_bytes', 0) - LEDGER['write_ceiling_bytes'] < LEDGER['floor_bytes']:
        problems.append('free %r, in flight %r: the write ceiling does not stay over the floor' % (free, status.get('inflight_unwritten_bytes')))
    by_token = {}
    for r in rows:
        by_token.setdefault(r.get('token'), []).append(r)
    seen = []
    for root in PAYLOAD['roots']:
        found = by_token.get(root['token']) or []
        row = {'batch': root['batch'], 'token': root['token'], 'rows': len(found), 'state': found[0].get('state') if found else None, 'output_root': found[0].get('output_root') if found else None}
        seen.append(row)
        if len(found) != 1:
            problems.append('batch %s: %d ledger rows with token %s' % (root['batch'], len(found), root['token']))
        elif found[0].get('state') != root['ledger_state'] or found[0].get('output_root') != root['root']:
            problems.append('batch %s: ledger row %r, %r; registered %r, %r' % (root['batch'], found[0].get('state'), found[0].get('output_root'), root['ledger_state'], root['root']))
    emit('precheck', item='ledger', problems=problems, roots=seen, active=active, current_free_bytes=free, inflight_unwritten_bytes=status.get('inflight_unwritten_bytes'), floor_bytes=LEDGER['floor_bytes'], write_ceiling_bytes=LEDGER['write_ceiling_bytes'])
    return problems


# ---------------------------------------------------------------- logind


def conf_paths():
    """logind.conf, then every drop-in by file name across its directories; a later file overrides an earlier one, and a same-named file in an earlier directory masks a later one.  A directory that is not there holds nothing."""
    names = {}
    for directory in LOGIND['dropin_dirs']:
        try:
            listed = sorted(os.listdir(directory))
        except FileNotFoundError:
            continue
        for name in listed:
            if name.endswith('.conf') and name not in names:
                names[name] = directory + '/' + name
    return [LOGIND['main']] + [names[n] for n in sorted(names)]


def parse_kill_lines(text):
    """The uncommented KillUserProcesses values of one file, in order, under [Login]."""
    section, out = None, []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith('['):
            section = stripped
        elif section == '[Login]':
            m = KILL_LINE.match(line)
            if m and not stripped.startswith(('#', ';')):
                out.append(m.group(1).lower())
    return out


def word_to_bool(word):
    if word in TRUE_WORDS:
        return True
    if word in FALSE_WORDS:
        return False
    raise ValueError('KillUserProcesses value %r' % word)


def read_linger():
    path = LOGIND['linger_dir'] + '/' + PAYLOAD['account']
    try:
        os.lstat(path)
        return 'present'
    except FileNotFoundError:
        return 'absent'
    except OSError as exc:
        return 'read_failed: %r' % (exc,)


def read_effective_kill(raw):
    """What the running logind holds: the property, read over D-Bus.  None if it cannot be read."""
    try:
        result = run_cmd(BUSCTL_KILL)
    except (RuntimeError, ValueError, OSError) as exc:
        raw['busctl'] = {'argv': BUSCTL_KILL, 'error': repr(exc)}
        return None
    raw['busctl'] = result
    if result['returncode'] != 0 or not result['complete']:
        return None
    return {'b true': True, 'b false': False}.get(result['stdout'].strip())


def check_logind():
    """yes, or anything that cannot be determined, stops here.  Files say what is configured, the property says what the running logind holds; they must not disagree, and with neither there is no answer."""
    raw, files, explicit, problems = {}, [], None, []
    try:
        paths = conf_paths()
    except OSError as exc:
        paths = [LOGIND['main']]
        problems.append('a drop-in directory was not listed: %r' % (exc,))
    for path in paths:
        EXTRA_READ.add(path)
        try:
            data, meta = bounded_read(path, TEXT_CAP)
        except FileNotFoundError:
            files.append({'path': path, 'state': 'absent'})
            continue
        except Exception as exc:
            files.append({'path': path, 'state': 'read_failed', 'error': repr(exc)})
            problems.append('%s: not read' % path)
            continue
        if data is None:
            files.append(dict(meta, state='not_whole'))
            problems.append('%s: not read whole' % path)
            continue
        text = data.decode('utf-8', 'replace')
        values = parse_kill_lines(text)
        files.append(dict(meta, state='read', kill_values=values, kill_lines=[x for x in text.splitlines() if 'Kill' in x or 'RemoveIPC' in x]))
        for value in values:
            try:
                explicit = word_to_bool(value)
            except ValueError as exc:
                problems.append('%s: %r' % (path, exc))
    effective = read_effective_kill(raw)
    if explicit is True or effective is True:
        problems.append('KillUserProcesses is yes')
    elif explicit is not None and effective is not None and explicit != effective:
        problems.append('the files say %r and the running logind says %r' % (explicit, effective))
    elif explicit is None and effective is None:
        problems.append('KillUserProcesses cannot be determined: not set in any file read, and the running logind did not answer')
    linger = read_linger()
    emit('logind', files=files, explicit=explicit, effective=effective, linger=linger, problems=problems, raw=raw, note='linger is recorded and does not decide; the start report says what its absence means')
    return problems


# ---------------------------------------------------------------- the small files and the targets


def check_receipts():
    """The small read list: each registered receipt whole, under its cap and the group cap, against its registered SHA.  Only its SHA and a few fields come back; the job does not read these."""
    problems, total = [], 0
    for spec in PAYLOAD['receipts']:
        EXTRA_READ.add(spec['path'])
        row = {'batch': spec['batch'], 'path': spec['path'], 'registered_sha256': spec['sha256']}
        room = CAPS['receipts_total'] - total
        try:
            data, meta = bounded_read(spec['path'], min(CAPS['receipt'], room))
        except (OSError, ValueError) as exc:
            problems.append('receipt of batch %s: %r' % (spec['batch'], exc))
            emit('receipt', row, state='not_read', error=repr(exc))
            continue
        row.update(size=meta['size'], sha256=meta['sha256'], equal=meta['sha256'] == spec['sha256'])
        if data is None:
            problems.append('receipt of batch %s: %d bytes is over its cap' % (spec['batch'], meta['size']))
            emit('receipt', row, state='over_cap')
            continue
        total += len(data)
        if not row['equal']:
            problems.append('receipt of batch %s differs from its registered SHA' % spec['batch'])
        emit('receipt', row, state='read')
    emit('precheck', item='receipts', problems=problems, read_bytes=total, cap_bytes=CAPS['receipts_total'])
    return problems


def check_targets():
    """A look at each target, no open: a start that could not finish does not begin.  The job looks again before each read."""
    problems, rows = [], []
    for target in PAYLOAD['targets']:
        row = {'path': target['path'], 'registered_bytes': target['size']}
        try:
            s = check_components(target['path'])
            row.update(size=s.st_size, regular=stat.S_ISREG(s.st_mode))
            if not stat.S_ISREG(s.st_mode) or s.st_size != target['size']:
                problems.append('%s: %d bytes, regular %r; registered %d' % (target['path'], s.st_size, stat.S_ISREG(s.st_mode), target['size']))
        except (OSError, ValueError) as exc:
            row.update(error=repr(exc))
            problems.append('%s: %r' % (target['path'], exc))
        rows.append(row)
    emit('precheck', item='targets', problems=problems, targets=rows, registered_total_bytes=sum(t['size'] for t in PAYLOAD['targets']))
    return problems


# ---------------------------------------------------------------- deploy and start


def s_deploy():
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
    os.mkdir(JOB_DIR, 0o755)
    for name, spec in sorted(DEPLOY['files'].items()):
        path = DDIR + '/' + name
        try:
            data = base64.b64decode(spec['b64'])
            if sha(data) != spec['sha256']:
                raise Refused('payload bytes of %s differ from the bound SHA' % name)
            written = write_read_back(path, data)
            emit(S, {'item': 'file', 'name': name, 'path': path, 'sha256': written, 'bound_sha256': spec['sha256'], 'equal': written == spec['sha256']})
        except Exception as exc:
            emit(S, err(exc), item='file', name=name, path=path, equal=False, note='not removed, not repaired')
            return False
    return True


def process_facts(pid):
    """Ticks and argv from /proc, the start time from ps: what the status tool later compares, so a reused PID is not read as this job."""
    with open('/proc/%d/stat' % pid, 'rb') as fh:
        ticks = int(fh.read(TEXT_CAP).decode('ascii', 'replace').rsplit(')', 1)[1].split()[19])
    with open('/proc/%d/cmdline' % pid, 'rb') as fh:
        argv = fh.read(TEXT_CAP).decode('utf-8', 'replace').split('\0')[:-1]
    with open('/proc/%d/cgroup' % pid, 'rb') as fh:
        cgroup = fh.read(TEXT_CAP).decode('utf-8', 'replace').strip()
    listed = run_cmd(['ps', '-o', 'lstart=', '-p', str(pid)])
    return {'pid': pid, 'start_ticks': ticks, 'argv_seen': argv, 'cgroup': cgroup, 'lstart': listed['stdout'].strip()}


def start_job():
    """The job file first, exclusively: a second start of this directory cannot get past it.  Then one start, in its own session, nothing of this SSH attached."""
    job = {'schema': 'cl98-csha-job-v1', 'job_payload_sha256': PAYLOAD['job_payload_sha256'], 'created_ns': time.time_ns(), 'start_payload_sha256': PAYLOAD_SHA}
    job_bytes = (json.dumps(job, sort_keys=True, indent=1) + '\n').encode('utf-8')
    job_sha = write_read_back(JOB_DIR + '/job.json', job_bytes)
    argv = [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/job_csha.py', DDIR + '/job_payload.json', PAYLOAD['job_payload_sha256'], JOB_DIR + '/job.json', job_sha]
    out_fd = os.open(JOB_DIR + '/rows.jsonl', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(JOB_DIR + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True)
    finally:
        os.close(out_fd)
        os.close(err_fd)
    try:
        facts = process_facts(proc.pid)
    except Exception as exc:
        facts = dict(err(exc), pid=proc.pid)
    facts.update(argv=argv, job_file_sha256=job_sha, time_ns=time.time_ns())
    write_read_back(JOB_DIR + '/job_started.json', (json.dumps(facts, sort_keys=True, indent=1) + '\n').encode('utf-8'))
    time.sleep(PAYLOAD['settle_s'])
    rc = proc.poll()
    emit('job_started', facts, still_running=rc is None, returncode=rc)
    return rc is None, rc


def main():
    ctx = {}
    item('nvidia_smi', 'nvidia-smi', lambda: run_cmd(['nvidia-smi']), note='recorded only; this job uses no card')
    s_identity(ctx)
    ident = ctx.get('identity') or {}
    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):
        emit('done', reached='identity', started=False, reason='account or host differs', tool_version=TOOL_VERSION)
        return
    try:
        problems = check_ledger() + check_logind() + check_receipts() + check_targets()
        if exists_at_all(DDIR):
            problems.append('already exists: %s' % DDIR)
    except Exception as exc:
        emit('precheck', err(exc), item='exception')
        emit('done', reached='precheck', started=False, reason=repr(exc)[:1500], tool_version=TOOL_VERSION)
        return
    if problems:
        emit('done', reached='precheck', started=False, reason='; '.join(problems)[:3000], tool_version=TOOL_VERSION)
        return
    if not s_deploy():
        emit('done', reached='deploy', started=False, reason='deploy stop point', tool_version=TOOL_VERSION)
        return
    running, rc = start_job()
    if not running:
        emit('done', reached='start', started=False, reason='the job ended at once with %r; see its stderr and terminal state in the job directory' % (rc,), tool_version=TOOL_VERSION)
        return
    emit('done', reached='start', started=True, item_errors=dict(ITEM_ERRORS), tool_version=TOOL_VERSION, note='the job is running on its own; this SSH ends here; no digest is known yet')


if __name__ == '__main__':
    main()
