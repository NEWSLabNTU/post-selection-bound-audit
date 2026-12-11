"""CL v0.98 WK part A (the T8 read-back): the one start SSH.  Sent on stdin to the server's Python with -B -I -S.  Not approved until its own approval: it is not to be sent before that.

Order and stop points:
  1 identity, clock, boot id;
  2 read only: the ledger daemon answers status, the stage and the T8 run's settled row are as recorded, the free space stays over the floor; KillUserProcesses and this account's linger state; the T8 job has ended (its terminal and start records by SHA, its PID not running with its start ticks); each bound T8 file is there with its size;
  3 make the new deploy directory, each file exclusive and read back, then the job file, exclusively;
  4 start job_rb.py in its own session, stdin /dev/null, its output in the job directory; record its PID, start ticks, argv; end.

Writes: inside the new deploy directory only, exclusively, never overwritten, never removed.  Nothing is reserved: the read-back writes no run root and nothing billed."""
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
T8 = PAYLOAD['t8']
DDIR = DEPLOY['dir']
JOB_DIR = DDIR + '/job'
STATUS_REQUEST = b'{"op": "status"}\n'
BOOT_ID_FILE = '/proc/sys/kernel/random/boot_id'
KIB = 1024
TEXT_CAP = 64 * KIB
BUSCTL_KILL = ['busctl', '--system', 'get-property', 'org.freedesktop.login1', '/org/freedesktop/login1', 'org.freedesktop.login1.Manager', 'KillUserProcesses']
WHITELIST = (('date',), ('ps',), tuple(BUSCTL_KILL))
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
    """The daemon answers, the stage has its cap and fixed value, the T8 run's row is the settled one T8 read after the run, and the deployment stays over the floor.  Read here; the read-back reserves nothing, so nothing has to fit."""
    status = read_status()
    stage = (status.get('stages') or {}).get(LEDGER['stage'])
    rows = status.get('reservations') or []
    problems = []
    if not stage:
        problems.append('stage %s is not in the ledger' % LEDGER['stage'])
    elif stage.get('cap_bytes') != LEDGER['cap_bytes'] or stage.get('fixed_overhead_bytes') != LEDGER['fixed_overhead_bytes']:
        problems.append('stage cap or fixed overhead differs: %s' % stage)
    t8 = [r for r in rows if r.get('task_id') == LEDGER['t8_task_id']]
    if len(t8) != 1 or t8[0].get('state') != 'COMMITTED' or t8[0].get('token') != LEDGER['t8_token'] or t8[0].get('output_root') != T8['root']:
        problems.append('the T8 run row is %r; recorded one COMMITTED with its token at its root' % ([(r.get('state'), r.get('token'), r.get('output_root')) for r in t8],))
    free = status.get('current_free_bytes')
    if type(free) is not int or free - status.get('inflight_unwritten_bytes', 0) - LEDGER['deploy_ceiling_bytes'] < LEDGER['floor_bytes']:
        problems.append('free %r, in flight %r: the deployment does not stay over the floor' % (free, status.get('inflight_unwritten_bytes')))
    held = [r for r in rows if r.get('state') == 'HELD']
    emit('precheck', item='ledger', problems=problems, stage=stage, t8_row=t8, held=held, held_bytes=sum(int(r.get('reserved_bytes') or 0) for r in held), current_free_bytes=free, floor_bytes=LEDGER['floor_bytes'], reserves_bytes=0,
         note='the read-back makes no reservation; this reading is its budget record')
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


# ---------------------------------------------------------------- the T8 run


def check_t8():
    """The T8 job has ended and its root is there: its terminal and start records by SHA, its PID not running with its start ticks, each bound file a regular file of its size.  Content is hashed by the job, not here."""
    problems = []
    for key in ('terminal', 'started'):
        spec = T8[key]
        EXTRA_READ.add(spec['path'])
        try:
            data, meta = bounded_read(spec['path'], TEXT_CAP)
        except Exception as exc:
            problems.append('T8 %s record not read: %r' % (key, exc))
            continue
        if data is None or meta['sha256'] != spec['sha256']:
            problems.append('T8 %s record is %r, bound %s' % (key, meta.get('sha256'), spec['sha256']))
    try:
        with open('%s/%d/stat' % (T8['proc_root'], T8['pid']), 'rb') as fh:
            ticks = int(fh.read(TEXT_CAP).decode('ascii', 'replace').rsplit(')', 1)[1].split()[19])
        running = ticks == T8['start_ticks']
    except FileNotFoundError:
        ticks, running = None, False
    if running:
        problems.append('the T8 job %d is still running' % T8['pid'])
    files = []
    for f in T8['files']:
        try:
            s = check_components(f['path'])
            ok = stat.S_ISREG(s.st_mode) and s.st_size == f['size']
            files.append({'path': f['path'], 'size': s.st_size, 'ok': ok})
        except (OSError, ValueError) as exc:
            ok = False
            files.append({'path': f['path'], 'error': repr(exc)})
        if not ok:
            problems.append('T8 file %s is not there with %d bytes' % (f['path'], f['size']))
    emit('precheck', item='t8', problems=problems, pid=T8['pid'], pid_start_ticks_now=ticks, job_running=running, files=files)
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
    for name in ('logs', 'job'):
        os.mkdir(DDIR + '/' + name, 0o755)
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
    job = {'schema': 'cl98-wk-rb-job-v1', 'job_payload_sha256': PAYLOAD['job_payload_sha256'], 'created_ns': time.time_ns(), 'start_payload_sha256': PAYLOAD_SHA}
    job_bytes = (json.dumps(job, sort_keys=True, indent=1) + '\n').encode('utf-8')
    job_sha = write_read_back(JOB_DIR + '/job.json', job_bytes)
    argv = [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/job_rb.py', DDIR + '/job_payload.json', PAYLOAD['job_payload_sha256'], JOB_DIR + '/job.json', job_sha]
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
    s_identity(ctx)
    ident = ctx.get('identity') or {}
    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):
        emit('done', reached='identity', started=False, reason='account or host differs', tool_version=TOOL_VERSION)
        return
    try:
        problems = check_ledger() + check_logind() + check_t8()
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
    for name, spec in sorted(PAYLOAD['static'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256']:
            emit('done', reached='static', started=False, reason='static file %s differs from its SHA' % name, tool_version=TOOL_VERSION)
            return
        write_read_back(DDIR + '/' + spec['dir'] + name, data)
    running, rc = start_job()
    if not running:
        emit('done', reached='start', started=False, reason='the job ended at once with %r; see its stderr in the job directory' % (rc,), tool_version=TOOL_VERSION)
        return
    emit('done', reached='start', started=True, item_errors=dict(ITEM_ERRORS), tool_version=TOOL_VERSION, note='the job is running on its own; this SSH ends here; no result of the read-back is known yet')


if __name__ == '__main__':
    main()
