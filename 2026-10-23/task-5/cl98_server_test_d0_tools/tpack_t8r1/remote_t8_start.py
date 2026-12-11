"""CL v0.98 T8: the one start SSH.  Sent on stdin to the server's Python with -B -I -S.  Not approved until its own approval: it is not to be sent before that.

Order and stop points:
  1 nvidia-smi, identity, clock, boot id;
  2 read only: the ledger daemon answers status and the stage, its billing, its held reservations and this run fit, and every adopted root has its registered ledger row; the free space stays over the floor; KillUserProcesses and this account's linger state; each root's file_list.pkl, whole, keys and h5 path against the binding; a first look at the card, where only the states that would end the job stop here;
  3 make the new deploy directory and write domain, each file exclusive and read back, frozen files, then the job file, exclusively;
  4 start job_t7.py in its own session, stdin /dev/null, its output in the job directory; record its PID, start ticks, argv; end.

Writes: inside the new deploy directory and the new write domain, exclusively, never overwritten, never removed.  The job reserves nothing before a run starts."""
import base64
import hashlib
import io
import json
import os
import pickle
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
ROOTS = PAYLOAD['roots']
CAPS = PAYLOAD['caps']
LOGIND = PAYLOAD['logind']
DDIR = DEPLOY['dir']
WD = PAYLOAD['write_domain']
JOB_DIR = DDIR + '/job'
STATUS_REQUEST = b'{"op": "status"}\n'
BOOT_ID_FILE = '/proc/sys/kernel/random/boot_id'
KIB = 1024
TEXT_CAP = 64 * KIB
BUSCTL_KILL = ['busctl', '--system', 'get-property', 'org.freedesktop.login1', '/org/freedesktop/login1', 'org.freedesktop.login1.Manager', 'KillUserProcesses']
WHITELIST = (('nvidia-smi',), ('date',), ('ps',), tuple(BUSCTL_KILL))
GPU_CARDS = ['nvidia-smi', '--query-gpu=index,uuid,pci.bus_id,name,memory.used,memory.total,compute_mode', '--format=csv,noheader,nounits']
GPU_APPS = ['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory,process_name', '--format=csv,noheader,nounits']
GPU_TABLE = ['nvidia-smi']
TABLE_ROW = re.compile(r'^\|\s*(\d+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(\S+)\s+(.*?)\s*(\d+MiB|N/A)\s*\|$')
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
    """The daemon answers, the stage has its cap and fixed value, nothing ACTIVE, no reservation under these run identities, the input batch is still accepted, and these runs fit with what the stage already holds: read here, not taken from an earlier sum."""
    status = read_status()
    stage = (status.get('stages') or {}).get(LEDGER['stage'])
    rows = status.get('reservations') or []
    problems = []
    if not stage:
        problems.append('stage %s is not in the ledger' % LEDGER['stage'])
    elif stage.get('cap_bytes') != LEDGER['cap_bytes'] or stage.get('fixed_overhead_bytes') != LEDGER['fixed_overhead_bytes']:
        problems.append('stage cap or fixed overhead differs: %s' % stage)
    if [r for r in rows if r.get('state') == 'ACTIVE']:
        problems.append('ACTIVE reservations exist')
    known = {r.get('task_id'): r for r in rows}
    by_token = {}
    for r in rows:
        by_token.setdefault(r.get('token'), []).append(r)
    for root in ROOTS:
        found = by_token.get(root['token']) or []
        if len(found) != 1 or found[0].get('state') != root['ledger_state'] or found[0].get('output_root') != root['h5_dir']:
            problems.append('root %s: ledger rows %r; registered one with %s at %s' % (root['root_id'], [(r.get('state'), r.get('output_root')) for r in found], root['ledger_state'], root['h5_dir']))
    for run in PAYLOAD['run_reservations']:
        if '%s:%s' % (LEDGER['stage'], run['id']) in known:
            problems.append('run %s already has a reservation' % run['id'])
    total = sum(r['reservation'] for r in PAYLOAD['run_reservations'])
    held_rows = [r for r in rows if r.get('state') == 'HELD']
    held_bytes = sum(int(r.get('reserved_bytes') or 0) for r in held_rows)  # every HELD, whatever its stage: the safe side of the rule to count them all
    need = (stage.get('committed_bytes', 0) + stage.get('reserved_bytes', 0) + stage.get('fixed_overhead_bytes', 0) + held_bytes + total) if stage else None
    if stage and need > LEDGER['cap_bytes']:
        problems.append('stage billing, the held reservations and these runs are over the cap')
    free = status.get('current_free_bytes')
    if type(free) is not int or free - status.get('inflight_unwritten_bytes', 0) - total - LEDGER['deploy_ceiling_bytes'] < LEDGER['floor_bytes']:
        problems.append('free %r, in flight %r: this run and the deployment do not stay over the floor' % (free, status.get('inflight_unwritten_bytes')))
    emit('precheck', item='ledger', problems=problems, stage=stage, reservations=total, held=held_rows, held_bytes=held_bytes, needed_bytes=need, cap_bytes=LEDGER['cap_bytes'], current_free_bytes=free, floor_bytes=LEDGER['floor_bytes'])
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


# ---------------------------------------------------------------- the card: one look, the same rule the job uses


class QueryUnknown(ValueError):
    pass


class CardMismatch(ValueError):
    pass


def gpu_lines(argv, raw, key):
    raw[key] = {'argv': argv, 'error': 'did not return'}
    result = run_cmd(argv)
    raw[key] = {k: result.get(k) for k in ('argv', 'returncode', 'stdout', 'stderr', 'complete')}
    if result['returncode'] != 0 or not result['complete']:
        raise QueryUnknown('%s returned %r, complete %r' % (key, result['returncode'], result['complete']))
    return result['stdout'].splitlines()


def table_rows(lines):
    heads = [i for i, x in enumerate(lines) if 'Processes:' in x]
    if len(heads) != 1:
        raise QueryUnknown('%d process tables' % len(heads))
    rows, in_body = [], False
    for line in lines[heads[0] + 1:]:
        if line.startswith('|='):
            in_body = True
        elif line.startswith('+-'):
            if in_body:
                return rows
        elif in_body and 'No running processes found' not in line:
            m = TABLE_ROW.match(line)
            if not m:
                raise QueryUnknown('a process table row has another form: %r' % line)
            rows.append({'gpu': m.group(1), 'pid': m.group(4), 'type': m.group(5), 'name': m.group(6)})
    raise QueryUnknown('the process table did not end')


def gpu_owner(pid, target):
    with open('%s/%d/status' % (target['proc_root'], pid), 'rb') as fh:
        found = [x.split()[1:] for x in fh.read().decode('ascii', 'replace').splitlines() if x.startswith('Uid:')]
    if len(found) != 1 or len(found[0]) != 4:
        raise ValueError('no Uid line for pid %d' % pid)
    return sorted({int(x) for x in found[0]})


def card_stop():
    """The states that would end the job also stop its start.  Low or unattributed memory does not: that is what the job waits for."""
    target = PAYLOAD['gpu_target']
    raw, stops, card, processes = {}, {}, None, []
    try:
        cards = [[f.strip() for f in x.split(',')] for x in gpu_lines(GPU_CARDS, raw, 'cards') if x.strip()]
        if any(len(f) != 7 for f in cards):
            raise QueryUnknown('a card row has another form')
        rows = [f for f in cards if f[0] == str(target['index'])]
        if len(rows) != 1:
            raise CardMismatch('%d cards with index %r' % (len(rows), target['index']))
        card = dict(zip(('index', 'uuid', 'bus_id', 'name', 'memory_used_mib', 'memory_total_mib', 'compute_mode'), rows[0]))
        if card['bus_id'].lower() != target['bus_id'] or card['name'] != target['name']:
            raise CardMismatch('index %r is bus %r, %r' % (target['index'], card['bus_id'], card['name']))
        if sorted(f[2].lower() for f in cards)[int(target['visible'])] != target['bus_id']:
            raise CardMismatch('in bus order, visible %r is not the target card' % target['visible'])
        try:
            int(card['memory_used_mib']), int(card['memory_total_mib'])
        except ValueError as exc:
            raise QueryUnknown('target memory: %r' % (exc,))
        apps = [[f.strip() for f in x.split(',', 3)] for x in gpu_lines(GPU_APPS, raw, 'apps') if x.strip()]
        if any(len(f) != 4 for f in apps):
            raise QueryUnknown('a process row has another form')
        types = [r for r in table_rows(gpu_lines(GPU_TABLE, raw, 'table')) if r['gpu'] == str(target['index'])]
        known = {f[1] for f in cards}
        for uuid, pid, memory, name in apps:
            if uuid not in known:
                stops.setdefault('card_mismatch', []).append('process %s on a card not in the list: %s' % (pid, uuid))
            elif uuid == card['uuid']:
                row = {'pid': pid, 'memory_mib': memory, 'name': name, 'uids': None}
                processes.append(row)
                try:
                    row['uids'] = gpu_owner(int(pid), target)
                except (OSError, ValueError) as exc:
                    stops.setdefault('owner_unknown', []).append('owner of process %s not known: %r' % (pid, exc))
        if any('M' in r['type'] or PAYLOAD['mps_name'] in r['name'] for r in types) or any(PAYLOAD['mps_name'] in r['name'] for r in processes):
            stops.setdefault('mps', []).append('an MPS process is on the target card')
        if card['compute_mode'] != 'Default':
            stops.setdefault('compute_mode', []).append('compute mode is %r' % card['compute_mode'])
    except (QueryUnknown, OSError, RuntimeError, IndexError, ValueError) as exc:
        if isinstance(exc, CardMismatch):
            stops.setdefault('card_mismatch', []).append(str(exc))
        else:
            stops.setdefault('query_unknown', []).append('query failed: %r' % (exc,))
    own = os.getuid()
    mine = [r for r in processes if r['uids'] and own in r['uids']]
    if mine:
        stops.setdefault('own_process', []).append('%d processes of this account on the target card' % len(mine))
    emit('card', card=card, processes=processes, stops=stops, raw=raw, scope='a first look before the job exists; each run has its own')
    return ['card: %s: %s' % (k, v) for k, v in sorted(stops.items())]


# ---------------------------------------------------------------- the input


class _Anything:
    """What a stored value becomes here: its class is never looked up, nothing of it runs."""

    def __init__(self, *args, **kwargs):
        pass

    def __setstate__(self, state):
        pass


class _KeysOnly(pickle.Unpickler):
    def find_class(self, module, name):
        return _Anything


def file_list_rows(data):
    """Key and h5 path of each row.  Everything else stored in a row becomes the stand-in above; nothing of it runs."""
    table = _KeysOnly(io.BytesIO(data)).load()
    if not isinstance(table, dict) or not all(isinstance(k, str) for k in table):
        raise Refused('file_list.pkl is not a table with string keys')
    return [(k, v.get('h5_path') if isinstance(v, dict) else None) for k, v in table.items()]


def canonical_row(row):
    return json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def read_frozen():
    """The training input, from the adopted roots: the keys of each file_list.pkl.  Each count must be the registered one, each key of the batch's form and in no other root, each row must open the root's own 0.h5, and the file must be the one bound.  The entry later hashes each H5 and this file against these values.  Here is where the index-to-identity mapping first meets the real list."""
    lines, sha_by_root, problems, seen = [], {}, [], set()
    for root in ROOTS:
        path = root['h5_dir'] + '/file_list.pkl'
        EXTRA_READ.add(path)
        data, meta = bounded_read(path, CAPS['file_list'])
        if data is None:
            problems.append('%s: file_list.pkl was not read whole, %d bytes' % (root['root_id'], meta['size']))
            continue
        rows = file_list_rows(data)
        keys = [k for k, _p in rows]
        pattern = re.compile(root['key_pattern'])
        bad = [k for k in keys if not pattern.match(k)]
        if len(keys) != root['h_count'] or len(set(keys)) != len(keys):
            problems.append('%s: file_list.pkl has %d keys, %d distinct; registered %d' % (root['root_id'], len(keys), len(set(keys)), root['h_count']))
        if bad:
            problems.append('%s: %d keys have another form, first %s' % (root['root_id'], len(bad), bad[0]))
        shared = seen.intersection(keys)
        if shared:
            problems.append('%s: %d keys also in an earlier root, first %s: the dict merge would collapse them' % (root['root_id'], len(shared), sorted(shared)[0]))
        seen.update(keys)
        opens = {p for _k, p in rows}
        if opens != {root['h5_dir'] + '/0.h5'}:
            problems.append('%s: the rows open %s' % (root['root_id'], sorted(str(p) for p in opens)[:3]))
        if meta['sha256'] != root['file_list_sha256']:
            problems.append('%s: file_list.pkl SHA %s differs from the bound one' % (root['root_id'], meta['sha256']))
        sha_by_root[root['root_id']] = meta['sha256']
        lines.extend(canonical_row({'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'], 'h5_name': '0.h5', 'record_key': k}) for k in sorted(keys))
        emit('frozen_root', root_id=root['root_id'], file_list_sha256=meta['sha256'], file_list_size=meta['size'], keys=len(keys))
    manifest = ''.join(x + '\n' for x in lines).encode('utf-8')
    if len(lines) != PAYLOAD['samples']:
        problems.append('the roots hold %d samples, N is %d' % (len(lines), PAYLOAD['samples']))
    record = {'schema': 'cl94-frozen-roots-v1', 'roots': [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'h5_name': '0.h5', 'file_list_sha256': sha_by_root.get(r['root_id']), 'acceptance': {'state': r['acceptance_state'], 'basis': r['basis']}} for r in ROOTS]}
    record_bytes = (json.dumps(record, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    emit('frozen', samples=len(lines), manifest_sha256=sha(manifest), manifest_bytes=len(manifest), record_sha256=sha(record_bytes), problems=problems, note='from the keys only; the freeze record and its signature are the basis of this input, not this row')
    return problems, manifest, record_bytes


def segment_indices():
    """The whole list in dataset order, made here from the rule and held to the SHA bound locally: 5 MiB of integers do not travel on stdin."""
    spec = PAYLOAD['segment_indices']
    data = (json.dumps(list(range(spec['n'])), ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    if sha(data) != spec['sha256']:
        raise Refused('the index list made from the rule differs from its bound SHA')
    return data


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
    for name in ('configs', 'frozen', 'logs', 'job'):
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


def start_job(frozen_sha):
    """The job file first, exclusively: a second start of this directory cannot get past it.  Then one start, in its own session, nothing of this SSH attached."""
    job = {'schema': 'cl98-t8-job-v1', 'frozen_sha': frozen_sha, 'job_payload_sha256': PAYLOAD['job_payload_sha256'], 'created_ns': time.time_ns(), 'start_payload_sha256': PAYLOAD_SHA}
    job_bytes = (json.dumps(job, sort_keys=True, indent=1) + '\n').encode('utf-8')
    job_sha = write_read_back(JOB_DIR + '/job.json', job_bytes)
    argv = [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/job_t8.py', DDIR + '/job_payload.json', PAYLOAD['job_payload_sha256'], JOB_DIR + '/job.json', job_sha]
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
    item('nvidia_smi', 'nvidia-smi', lambda: run_cmd(['nvidia-smi']))
    s_identity(ctx)
    ident = ctx.get('identity') or {}
    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):
        emit('done', reached='identity', started=False, reason='account or host differs', tool_version=TOOL_VERSION)
        return
    try:
        problems = check_ledger() + check_logind() + card_stop()
        frozen_problems, manifest, record = read_frozen()
        problems += frozen_problems
        for path in (DDIR, WD):
            if exists_at_all(path):
                problems.append('already exists: %s' % path)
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
    os.mkdir(WD, 0o755)
    frozen_sha = {}
    for name, spec in sorted(PAYLOAD['static'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256']:
            emit('done', reached='frozen', started=False, reason='static file %s differs from its SHA' % name, tool_version=TOOL_VERSION)
            return
        written = write_read_back(DDIR + '/' + spec['dir'] + name, data)
        if spec['dir'] == 'frozen/':
            frozen_sha[name] = written
    frozen_sha['segment_indices.json'] = write_read_back(DDIR + '/frozen/segment_indices.json', segment_indices())
    frozen_sha['frozen_h_manifest.jsonl'] = write_read_back(DDIR + '/frozen/frozen_h_manifest.jsonl', manifest)
    frozen_sha['frozen_roots.json'] = write_read_back(DDIR + '/frozen/frozen_roots.json', record)
    running, rc = start_job(frozen_sha)
    if not running:
        emit('done', reached='start', started=False, reason='the job ended at once with %r; see its stderr in the job directory' % (rc,), tool_version=TOOL_VERSION)
        return
    emit('done', reached='start', started=True, item_errors=dict(ITEM_ERRORS), tool_version=TOOL_VERSION, note='the job is running on its own; this SSH ends here; no result of any run is known yet')


if __name__ == '__main__':
    main()
