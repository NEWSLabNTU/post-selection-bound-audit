"""CL v0.98 T2-T6, third merged revision, one SSH (notes 5d0f2669... part three, e297b6a3...; the read and write functions are copied from remote_t1_r2.py 78758155...).  Sent on stdin to the server's python -B -I -S - ; the runner prepends the line  PAYLOAD_B64 = '...' .

Order and stop points:
  1 nvidia-smi with compute-apps, identity, clock, boot id;
  2 prechecks, read only: the ledger has the stage D0 added, nothing ACTIVE, the input batch still accepted; the two cpu.py files parsed as text, the rule read from their functions; file_list.pkl of the one input root, keys only, nothing of its values is built or run; the new paths absent.  Any failure stops here with nothing written;
  3 make the new deploy directory, write each file exclusively, read each back;
  4 write the frozen files, then in order: T2, T3, T4 twice and compare, T5 and its refusals and compare, T6 and compare.  Each run through the deployed launcher, config by the rule of run_config().  The first step that does not give its expected result stops the group.

Writes: inside the deploy directory and the write domain, exclusively, never overwritten, never removed; the entry writes in its own new root and reserves through the ledger.  This script sends only the status request on the socket and no signal to any process.  When a wait limit passes, that is recorded and the group stops; the process is left as it is.
What the runs themselves may write beyond that is not bounded here: normal site, the .pth files and third-party imports can have side effects."""
import ast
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
ROOT = PAYLOAD['root']
CAPS = PAYLOAD['caps']
DDIR = DEPLOY['dir']
WD = PAYLOAD['write_domain']
RUNS_BY_ID = {r['id']: r for r in PAYLOAD['runs']}
STATUS_REQUEST = b'{"op": "status"}\n'
RECORD_NAMES = ('reservation.json', 'RUN_LINEAGE.jsonl', 'run_record.json', 'run_events.jsonl', 'step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'budget_log.jsonl', 'coverage.json', 'verification_records.jsonl')
BOOT_ID_FILE = '/proc/sys/kernel/random/boot_id'
PRESENT, ABSENT, FAILED, NOT_CHECKED = 'present', 'confirmed_absent', 'read_failed', 'not_checked'
KIB = 1024
TEXT_CAP = 64 * KIB
CHUNK = 1 << 20
WHITELIST = (('nvidia-smi',), ('date',))
GPU_CARDS = ['nvidia-smi', '--query-gpu=index,uuid,pci.bus_id,name,memory.used,memory.total', '--format=csv,noheader,nounits']
GPU_APPS = ['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory,process_name', '--format=csv,noheader,nounits']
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
    return EXTRA_READ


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
    names = sorted({n for r in PAYLOAD['runs'] for n in r['env']})
    ctx['process_env'] = {n: ({'state': 'set', 'value': os.environ.get(n)} if n in os.environ else {'state': 'unset'}) for n in names}
    emit(S, {'item': 'named_process_env', 'values': ctx['process_env'], 'note': 'only the named variables; the launcher sets each run its own and refuses another value'})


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
    for name in ('configs', 'frozen', 'logs'):
        os.mkdir(DDIR + '/' + name, 0o755)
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


def exists_at_all(path):
    try:
        os.lstat(path)
    except FileNotFoundError:
        return False
    return True


def write_read_back(path, data):
    write_exclusive(path, data, 0o444)
    EXTRA_READ.add(path)
    back, meta = bounded_read(path, max(CAPS['other'], len(data)))
    if back != data:
        raise Refused('%s reads back differently' % path)
    return sha(data)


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
    """D0 must have happened: the stage is there with its cap and fixed value, nothing ACTIVE, no reservation under these run identities, and the input batch is still accepted."""
    status = read_status()
    stage = (status.get('stages') or {}).get(LEDGER['stage'])
    rows = status.get('reservations') or []
    problems = []
    if not stage:
        problems.append('stage %s is not in the ledger: D0 has not been done' % LEDGER['stage'])
    elif stage.get('cap_bytes') != LEDGER['cap_bytes'] or stage.get('fixed_overhead_bytes') != LEDGER['fixed_overhead_bytes']:
        problems.append('stage cap or fixed overhead differs: %s' % stage)
    if [r for r in rows if r.get('state') == 'ACTIVE']:
        problems.append('ACTIVE reservations exist')
    known = {r.get('task_id'): r for r in rows}
    if (known.get(ROOT['acceptance_task_id']) or {}).get('state') != ROOT['acceptance_state']:
        problems.append('input batch %s is not %s' % (ROOT['acceptance_task_id'], ROOT['acceptance_state']))
    for run in PAYLOAD['runs']:
        if '%s:%s' % (LEDGER['stage'], run['id']) in known:
            problems.append('run %s already has a reservation' % run['id'])
    total = sum(r['reservation'] for r in PAYLOAD['runs'])
    if stage and stage.get('committed_bytes', 0) + stage.get('reserved_bytes', 0) + total > LEDGER['cap_bytes']:
        problems.append('stage billing plus these runs is over the cap')
    emit('precheck', item='ledger', problems=problems, stage=stage, reservations=total, held=[r for r in rows if r.get('state') == 'HELD'])
    return problems


def body_without_doc(node):
    body = list(node.body)
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
        body = body[1:]
    return body


def is_name(node, name):
    return isinstance(node, ast.Name) and node.id == name


def int_guard(node, arg):
    """`if not isinstance(arg, int) or arg <= 0: raise ...`, either order: this is what rejects a list and keeps the count 1."""
    if not (isinstance(node, ast.If) and isinstance(node.test, ast.BoolOp) and isinstance(node.test.op, ast.Or) and len(node.test.values) == 2 and len(node.body) == 1 and isinstance(node.body[0], ast.Raise) and not node.orelse):
        return False
    not_int = positive = False
    for value in node.test.values:
        if isinstance(value, ast.UnaryOp) and isinstance(value.op, ast.Not) and isinstance(value.operand, ast.Call) and is_name(value.operand.func, 'isinstance') and len(value.operand.args) == 2 and is_name(value.operand.args[0], arg) and is_name(value.operand.args[1], 'int'):
            not_int = True
        if isinstance(value, ast.Compare) and is_name(value.left, arg) and len(value.ops) == 1 and isinstance(value.ops[0], ast.LtE) and isinstance(value.comparators[0], ast.Constant) and value.comparators[0].value == 0:
            positive = True
    return not_int and positive


def fabric_rule_problem(text):
    """The parser itself, read from its statements: an optional branch that only rebinds the argument, the integer guard, then return of the argument.  Any other shape is not guessed at: the group stops."""
    tree = ast.parse(text)
    rows = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '_parse_cpu_cores']
    if len(rows) != 1 or len(rows[0].args.args) != 1:
        return '_parse_cpu_cores is not one function of one argument'
    arg = rows[0].args.args[0].arg
    body = body_without_doc(rows[0])
    if len(body) < 2 or not (isinstance(body[-1], ast.Return) and is_name(body[-1].value, arg)):
        return '_parse_cpu_cores does not end by returning its argument'
    if not int_guard(body[-2], arg):
        return '_parse_cpu_cores has no integer guard right before its return'
    for node in body[:-2]:
        if not (isinstance(node, ast.If) and not node.orelse and all(isinstance(s, ast.Assign) and len(s.targets) == 1 and is_name(s.targets[0], arg) for s in node.body)):
            return '_parse_cpu_cores does more than rebind its argument before the guard'
    return None


def pl_rule_problem(text):
    """The accelerator's parse_devices must hand its argument straight to the parser above, imported from the fabric module."""
    tree = ast.parse(text)
    imported = [n for n in tree.body if isinstance(n, ast.ImportFrom) and n.module == 'lightning_fabric.accelerators.cpu' and any(a.name == '_parse_cpu_cores' and a.asname is None for a in n.names)]
    if not imported:
        return '_parse_cpu_cores is not imported from the fabric module'
    methods = [m for c in tree.body if isinstance(c, ast.ClassDef) and c.name == 'CPUAccelerator' for m in c.body if isinstance(m, ast.FunctionDef) and m.name == 'parse_devices']
    if len(methods) != 1 or len(methods[0].args.args) != 1:
        return 'CPUAccelerator.parse_devices is not one method of one argument'
    arg = methods[0].args.args[0].arg
    body = body_without_doc(methods[0])
    if len(body) != 1 or not isinstance(body[0], ast.Return) or not isinstance(body[0].value, ast.Call) or not is_name(body[0].value.func, '_parse_cpu_cores') or len(body[0].value.args) != 1 or not is_name(body[0].value.args[0], arg):
        return 'CPUAccelerator.parse_devices does not return _parse_cpu_cores of its argument'
    return None


def check_cpu_sources():
    """The cpu form of devices: the two files the connector hands it to.  Parsed as text, nothing imported or run: the rule is read from the functions, not from words appearing somewhere.  If they do not show it, the group stops before T2.  No trial run settles this."""
    problems = []
    for label, judge in (('fabric', fabric_rule_problem), ('pl', pl_rule_problem)):
        path = PAYLOAD['purelib'] + '/' + PAYLOAD['cpu_sources'][label]
        EXTRA_READ.add(path)
        try:
            data, meta = bounded_read(path, CAPS['other'])
        except Exception as exc:
            emit('precheck', err(exc), item='cpu_source', path=path)
            problems.append('%s: not read' % path)
            continue
        problem = 'not read whole' if data is None else None
        if data is not None:
            try:
                problem = judge(data.decode('utf-8'))
            except (SyntaxError, ValueError) as exc:
                problem = 'does not parse: %r' % (exc,)
        emit('precheck', item='cpu_source', path=path, sha256=meta['sha256'], size=meta['size'], problem=problem, first_read=True)
        retrieve(path, data)
        if problem:
            problems.append('%s: %s' % (path, problem))
    return problems


class _Anything:
    """What a stored value becomes here: its class is never looked up, nothing of it runs."""

    def __init__(self, *args, **kwargs):
        pass

    def __setstate__(self, state):
        pass


class _KeysOnly(pickle.Unpickler):
    def find_class(self, module, name):
        return _Anything


def file_list_keys(data):
    table = _KeysOnly(io.BytesIO(data)).load()
    if not isinstance(table, dict) or not all(isinstance(k, str) for k in table):
        raise Refused('file_list.pkl is not a table with string keys')
    return list(table)


def canonical_row(row):
    return json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def read_frozen():
    """The test input, from the one accepted root: the keys of its file_list.pkl.  Nothing is decided from their content: the count must be the registered one, each key must have the batch's form, and the entry later hashes the H5 and this file against these values."""
    root = ROOT
    path = root['h5_dir'] + '/file_list.pkl'
    EXTRA_READ.add(path)
    data, meta = bounded_read(path, CAPS['file_list'])
    if data is None:
        raise Refused('file_list.pkl was not read whole: %s' % meta.get('incomplete_reason'))
    keys = file_list_keys(data)
    pattern = re.compile(root['key_pattern'])
    bad = [k for k in keys if not pattern.match(k)]
    problems = []
    if len(keys) != root['h_count'] or len(set(keys)) != len(keys):
        problems.append('file_list.pkl has %d keys, %d distinct; registered %d' % (len(keys), len(set(keys)), root['h_count']))
    if bad:
        problems.append('%d keys have another form, first %s' % (len(bad), bad[0]))
    manifest = ''.join(canonical_row({'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'], 'h5_name': '0.h5', 'record_key': k}) + '\n' for k in sorted(keys)).encode('utf-8')
    record = {'schema': 'cl94-frozen-roots-v1', 'roots': [{'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'], 'h5_name': '0.h5', 'file_list_sha256': meta['sha256'], 'acceptance': {'state': root['acceptance_state'], 'basis': root['basis']}}]}
    record_bytes = (json.dumps(record, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    emit('frozen', file_list_sha256=meta['sha256'], file_list_size=meta['size'], keys=len(keys), first_keys=sorted(keys)[:3], last_keys=sorted(keys)[-3:], manifest_sha256=sha(manifest), record_sha256=sha(record_bytes), problems=problems, note='from the keys only; this is a test input for one batch, not a training set freeze')
    return problems, manifest, record_bytes


def retrieve(path, data):
    emit('retrieved_meta', path=path, sha256=None if data is None else sha(data), size=None if data is None else len(data))
    if data is not None:
        send_parts('retrieved', path, data)


def config_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')


def run_config(run, ctx, step):
    """The deterministic rule, written out in the application: the common fields, then this run's.  Every other field stays as the template has it."""
    output = PAYLOAD['write_domain'] + '/' + run['id']
    frozen = DDIR + '/frozen/'
    values = dict(PAYLOAD['common'])
    values.update(run_identity=run['id'], exp_name=run['id'], output_dir=output, accelerator=run['accelerator'], devices=run['devices'], required_process_env=run['env'], budget_reservation_bytes=run['reservation'],
                  test_application={'path': frozen + 'test_application.json', 'sha256': ctx['frozen_sha']['test_application.json']}, frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': ctx['frozen_sha']['frozen_h_manifest.jsonl']}, frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': ctx['frozen_sha']['frozen_roots.json']},
                  train_roots=[{'root_id': ROOT['root_id'], 'artifact_sha256': ROOT['artifact_sha256'], 'train_data_path': ROOT['train_data_path'], 'h5_dir': ROOT['h5_dir'], 'h_count': ROOT['h_count'], 'max_data_num': None, 'starting_frame': 0}],
                  segment={'max_epochs': run['epochs'], 'sample_indices_file': {'path': frozen + 'segment_indices.json', 'sha256': ctx['frozen_sha']['segment_indices.json']}, 'compare_checkpoint_epochs': [run['epochs']]})
    if step.get('parent'):
        parent = ctx['done_runs'][step['parent']]
        values.update(parent_roots=[{'root_id': step['parent'], 'path': parent['output_dir'], 'lineage_sha256': hash_file(parent['lineage'])}], verification_roots=[], approved_verification_rule_version=PAYLOAD['rule_version'])
    values.update(step.get('over') or {})
    doc = json.loads(json.dumps(PAYLOAD['template']))
    doc['status'] = 'TPACK_SERVER_TEST_CONFIG'
    doc['notice'] = 'Generated by the approved rule for one test run: not a training config, not a freeze, approves nothing else.'
    for name, value in values.items():
        doc['fields'][name]['value'] = value
    return doc


def hash_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        while True:
            block = fh.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def hash_tree(root):
    out = {}
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for name in sorted(names):
            full = os.path.join(base, name)
            out[os.path.relpath(full, root)] = hash_file(full)
    return out


def lineage_rows(path):
    with open(path, 'rb') as fh:
        return [json.loads(line) for line in fh if line.strip()]


def origin_row(parent, epoch):
    rows = [r for r in lineage_rows(parent['lineage']) if r.get('kind') == 'checkpoint_complete' and r.get('epoch') == epoch]
    if len(rows) != 1:
        raise Refused('the parent registers epoch %r %d times' % (epoch, len(rows)))
    return rows[0]


def resume_args(step, ctx, fault=None):
    origin = origin_row(ctx['done_runs'][step['parent']], step['epoch'])
    checkpoint, digest, run_id = origin['checkpoint_path'], origin['checkpoint_sha256'], origin['run_id']
    if fault == 'wrong_sha':
        digest = '0' * 64
    elif fault == 'wrong_run':
        run_id = 'not-the-run'
    elif fault == 'unregistered':
        checkpoint, digest = ctx['configs'][step['of']][0], ctx['configs'][step['of']][1]
    return ['--resume-checkpoint', checkpoint, '--resume-sha256', digest, '--resume-run-id', run_id, '--resume-root-id', step['parent']]


def start_wait(step_id, argv, env, limit):
    """One start, stdin /dev/null, output in two exclusive files, its own session.  Waits with a limit; sends nothing, and a process still running is left as it is."""
    out_path, err_path = DDIR + '/logs/' + step_id + '.stdout', DDIR + '/logs/' + step_id + '.stderr'
    emit('step_start', id=step_id, argv=argv, wait_seconds=limit)
    out_fd = os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True, env=env)
    finally:
        os.close(out_fd)
        os.close(err_fd)
    deadline = time.monotonic() + limit
    rc = None
    while rc is None and time.monotonic() < deadline:
        rc = proc.poll()
        if rc is None:
            time.sleep(PAYLOAD['wait']['poll'])
    if rc is None:
        rc = proc.poll()
    EXTRA_READ.update((out_path, err_path))
    output = {}
    for label, path in (('stdout', out_path), ('stderr', err_path)):
        data, meta = bounded_read(path, CAPS['run_output'])
        retrieve(path, data)
        output[label] = data
    return proc.pid, rc, output


def report_of(data):
    rows = [l for l in (data or b'').decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    return json.loads(rows[-1]) if rows else None


def environment_problem(report):
    """T2 opens with the same table: every entry must match and there must be nothing new.  A stop past imports does not print the table result, so the run record speaks: without it the result is not known, and that is a stop too."""
    run_dir = (report or {}).get('run_dir')
    try:
        with open(run_dir + '/run_record.json', 'rb') as fh:
            environment = json.loads(fh.read())['import_report']['environment']
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return 'the run record does not show the table result: %r' % (exc,)
    wanted = len(PAYLOAD['common']['approved_environment_exceptions'])
    matched, unmatched, unused = environment.get('matched') or [], environment.get('unmatched') or [], environment.get('unused_approved_entries') or []
    if len(matched) != wanted or unmatched or unused:
        return 'environment table: %d of %d matched, %d unmatched, %d unused' % (len(matched), wanted, len(unmatched), len(unused))
    return None


def optimizer_problem(report):
    """Note 2875e012... point 3: T2's real configure_optimizers() must show in its events, clean.  The record, whatever it says, and what is wrong with it."""
    run_dir = (report or {}).get('run_dir')
    try:
        with open(run_dir + '/run_events.jsonl', 'rb') as fh:
            found = [r for r in (json.loads(x) for x in fh.read().splitlines()) if r.get('kind') == 'optimizer_construction_check']
    except (OSError, TypeError, ValueError) as exc:
        return None, 'the run events do not show the optimizer check: %r' % (exc,)
    if len(found) != 1:
        return None, '%d optimizer checks in the run events' % len(found)
    record = found[0]
    if record.get('problems') != [] or record.get('scheduler_type') != PAYLOAD['scheduler_type'] or record.get('scheduler_bound_to_optimizer') is not True or record.get('optimizer_state_entries') != 0:
        return record, 'the optimizer check does not show the real scheduler on an untouched optimizer'
    return record, None


def retrieve_root(output):
    """The small records of a run, each under its cap; checkpoints only by name, size and SHA."""
    listing = []
    for base, dirs, names in os.walk(output):
        dirs.sort()
        for name in sorted(names):
            full = os.path.join(base, name)
            size = os.lstat(full).st_size
            listing.append({'path': full, 'size': size, 'sha256': hash_file(full)})
            if name in RECORD_NAMES:
                EXTRA_READ.add(full)
                data, meta = bounded_read(full, CAPS['run_file'])
                retrieve(full, data)
    emit('run_tree', root=output, files=listing, total_bytes=sum(r['size'] for r in listing))


def record_selection(report):
    """T3: the actual order of this root and the keys the selection rule picks, indices 0 up to the sample count of that order.  Registered here, so the eight samples are bound by key and not only by index."""
    path = (report.get('run_dir') or '') + '/sample_manifest.jsonl'
    EXTRA_READ.add(path)
    data, meta = bounded_read(path, CAPS['run_file'])
    if data is None:
        return None, None, 'the ordered sample list was not read whole'
    retrieve(path, data)
    rows = [json.loads(line) for line in data.splitlines() if line.strip()]
    if len(rows) != ROOT['h_count']:
        return None, len(rows), 'the ordered sample list has %d rows, registered %d' % (len(rows), ROOT['h_count'])
    return [{'index': i, 'record_key': rows[i]['record_key']} for i in range(PAYLOAD['samples'])], len(rows), None


def gpu_lines(argv, raw, key):
    raw[key] = {'argv': argv, 'error': 'did not return'}
    result = run_cmd(argv)
    raw[key] = {k: result.get(k) for k in ('argv', 'returncode', 'stdout', 'stderr', 'complete')}
    if result['returncode'] != 0 or not result['complete']:
        raise ValueError('%s returned %r, complete %r' % (key, result['returncode'], result['complete']))
    return [x for x in result['stdout'].splitlines() if x.strip()]


def gpu_owner(pid, target):
    """Every uid of the process, from its status file.  Anything else raises: a process that cannot be read has no known owner."""
    with open('%s/%d/status' % (target['proc_root'], pid), 'rb') as fh:
        found = [x.split()[1:] for x in fh.read().decode('ascii', 'replace').splitlines() if x.startswith('Uid:')]
    if len(found) != 1 or len(found[0]) != 4:
        raise ValueError('no Uid line for pid %d' % pid)
    return sorted({int(x) for x in found[0]})


def target_gpu_check(run):
    """Note 00057a1e... points 2-5.  Only the card this run is bound to; what is on other cards does not count.  free, occupied_other, occupied_own or unknown, and only free lets the run start.
    One observation at this moment: no waiting, no retry, no other card, nobody else's process touched, and it says nothing about the card during the run."""
    target = PAYLOAD['gpu_target']
    raw, unknown, processes, card = {}, [], [], None
    env = run['env']
    if env.get('CUDA_VISIBLE_DEVICES') != target['visible'] or env.get('CUDA_DEVICE_ORDER') != target['order'] or run['devices'] != [target['logical']]:
        unknown.append('the run environment does not map to the target card')
    try:
        cards = [[f.strip() for f in x.split(',')] for x in gpu_lines(GPU_CARDS, raw, 'cards')]
        if any(len(f) != 6 for f in cards):
            raise ValueError('a card row has another form')
        rows = [f for f in cards if f[0] == str(target['index'])]
        if len(rows) != 1:
            raise ValueError('%d cards with index %r' % (len(rows), target['index']))
        card = dict(zip(('index', 'uuid', 'bus_id', 'name', 'memory_used_mib', 'memory_total_mib'), rows[0]))
        if card['bus_id'].lower() != target['bus_id'] or card['name'] != target['name']:
            raise ValueError('index %r is bus %r, %r' % (target['index'], card['bus_id'], card['name']))
        if sorted(f[2].lower() for f in cards)[int(target['visible'])] != target['bus_id']:
            raise ValueError('in bus order, visible %r is not the target card' % target['visible'])
        used = int(card['memory_used_mib'])
        apps = [[f.strip() for f in x.split(',', 3)] for x in gpu_lines(GPU_APPS, raw, 'apps')]
        if any(len(f) != 4 for f in apps):
            raise ValueError('a process row has another form')
        known = {f[1] for f in cards}
        for uuid, pid, memory, name in apps:
            if uuid not in known:
                unknown.append('process %s on a card not in the list: %s' % (pid, uuid))
            elif uuid == card['uuid']:
                row = {'pid': pid, 'memory_mib': memory, 'name': name, 'uids': None}
                processes.append(row)
                try:
                    row['uids'] = gpu_owner(int(pid), target)
                except (OSError, ValueError) as exc:
                    unknown.append('owner of process %s not known: %r' % (pid, exc))
        if not processes and used > target['unattributed_mib']:
            unknown.append('%d MiB used with no compute process listed' % used)
    except (OSError, ValueError, RuntimeError, IndexError) as exc:
        unknown.append('query or card match failed: %r' % (exc,))
    own = os.getuid()
    other = [r for r in processes if r['uids'] and r['uids'] != [own]]
    mine = [r for r in processes if r['uids'] == [own]]
    state = 'occupied_other' if other else 'unknown' if unknown else 'occupied_own' if mine else 'free'
    why = (['%d processes of other accounts on the target card' % len(other)] if other else []) + unknown + (['%d processes of this account on the target card' % len(mine)] if mine else [])
    return {'run': run['id'], 'state': state, 'why': why, 'target': target, 'card': card, 'processes': processes, 'own_uid': own, 'raw': raw, 'scope': 'an observation before this run; not exclusive use during it'}


def do_run(step, ctx):
    run = RUNS_BY_ID[step['id']]
    if run['accelerator'] == 'gpu':  # before its config, its reservation and its root
        check = target_gpu_check(run)
        emit('gpu_gate', check)
        if check['state'] != 'free':
            ctx['gpu_stop'] = {'run': run['id'], 'state': check['state'], 'why': check['why']}
            emit('step_result', id=step['id'], kind='run', step=run['step'], ok=False, returncode=None, expected=step['expect'], why=check['why'], wait_limit_passed=False, not_started=True, gpu_state=check['state'])
            return False
    doc = run_config(run, ctx, step)
    data = config_bytes(doc)
    path = DDIR + '/configs/' + run['id'] + '.json'
    config_sha = write_read_back(path, data)
    ctx['configs'][run['id']] = (path, config_sha)
    retrieve(path, data)
    parent_before = hash_tree(ctx['done_runs'][step['parent']]['output_dir']) if step.get('parent') else None
    args = list(step['args']) + (resume_args(step, ctx) if step.get('parent') else [])
    env = {k: v for k, v in os.environ.items() if k not in run['env']}
    pid, rc, output = start_wait(run['id'], [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', step['mode'], '--config', path, '--config-sha256', config_sha] + args, env, PAYLOAD['wait']['run'])
    report = report_of(output['stdout'])
    why = []
    if rc is None:
        why.append('wait limit passed')
    elif rc != step['expect']:
        why.append('returned %r, expected %r' % (rc, step['expect']))
    if rc == 0 and report is None:
        why.append('no report')
    if step.get('check_environment') and rc == 0 and report:
        problem = environment_problem(report)
        if problem:
            why.append(problem)
    optimizer_check = None
    if step.get('check_optimizer') and rc == 0 and report:
        optimizer_check, problem = optimizer_problem(report)
        if problem:
            why.append(problem)
    unchanged = None
    if parent_before is not None:
        unchanged = hash_tree(ctx['done_runs'][step['parent']]['output_dir']) == parent_before
        if not unchanged:
            why.append('the parent root changed')
    output_dir = PAYLOAD['write_domain'] + '/' + run['id']
    if os.path.isdir(output_dir):
        retrieve_root(output_dir)
    selected, rows_seen = None, None
    if step.get('record_selection') and rc == 0 and report:
        selected, rows_seen, problem = record_selection(report)
        if problem:
            why.append(problem)
    if rc == 0 and report:
        ctx['done_runs'][run['id']] = {'output_dir': output_dir, 'lineage': report.get('lineage'), 'run_dir': report.get('run_dir'), 'root_id': report.get('root_id')}
    emit('step_result', id=step['id'], kind='run', step=run['step'], ok=not why, returncode=rc, expected=step['expect'], why=why, wait_limit_passed=rc is None, pid=pid, config_sha256=config_sha, optimizer_check=optimizer_check, parent_unchanged=unchanged, selected_samples=selected, manifest_rows=rows_seen, report_status=(report or {}).get('status'))
    return not why


def do_refusal(step, ctx):
    """A bad resume argument on the config of the run that comes next: it must be refused before any reservation, with no root made.  Its config is written once, with the same content the run then gets."""
    run = RUNS_BY_ID[step['of']]
    if step['of'] not in ctx['configs']:
        data = config_bytes(run_config(run, ctx, dict(step, parent=step['parent'])))
        path = DDIR + '/configs/' + run['id'] + '.refusals.json'
        ctx['configs'][step['of']] = (path, write_read_back(path, data))
        retrieve(path, data)
    path, config_sha = ctx['configs'][step['of']]
    env = {k: v for k, v in os.environ.items() if k not in run['env']}
    pid, rc, output = start_wait(step['id'], [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', 'resume', '--config', path, '--config-sha256', config_sha] + resume_args(step, ctx, step['fault']), env, PAYLOAD['wait']['run'])
    why = []
    if rc != step['expect']:
        why.append('returned %r, expected %r' % (rc, step['expect']))
    if exists_at_all(PAYLOAD['write_domain'] + '/' + run['id']):
        why.append('a refused run left a root')
    emit('step_result', id=step['id'], kind='refusal', step=run['step'], ok=not why, returncode=rc, expected=step['expect'], why=why, wait_limit_passed=rc is None, pid=pid, config_sha256=config_sha, fault=step['fault'])
    return not why


def do_compare(step, ctx):
    left = ctx['done_runs'][step['left']]
    if step['mode'] == 'milestone':
        spec = {'mode': 'milestone', 'run_a': left['run_dir'], 'milestone': step['milestone'], 'steps_per_epoch': step['steps_per_epoch'], 'gamma': step['gamma'], 'final_epoch': step['final_epoch']}
        spec.update(lineage_a=left['lineage'], saved_state_epochs=step['saved_state_epochs'])
        right = None
    else:
        right = ctx['done_runs'][step['right']]
        spec = {'mode': step['mode'], 'run_a': left['run_dir'], 'run_b': right['run_dir'], 'lineage_a': left['lineage'], 'lineage_b': right['lineage']}
    if step['mode'] == 'runs':
        spec.update(epochs=step['epochs'], declared=PAYLOAD['common']['coverage_declared'])
    elif step['mode'] == 'resume':
        roots = [(step['parent'], ctx['done_runs'][step['parent']]), (step['right'], right)]
        spec.update(from_epoch=step['from_epoch'], final_epoch=step['final_epoch'], root_b=step['right'], bound_roots=[{'root_id': name, 'path': r['output_dir'], 'lineage_sha256': hash_file(r['lineage'])} for name, r in roots])
    env = {k: v for k, v in os.environ.items()}
    env['CUDA_VISIBLE_DEVICES'] = ''
    pid, rc, output = start_wait(step['id'], [PAYLOAD['interpreter'], '-B', DDIR + '/tpack_compare.py', '--spec', json.dumps(spec, sort_keys=True)], env, PAYLOAD['wait']['compare'])
    report = report_of(output['stdout'])
    differences = (report or {}).get('differences')
    why = []
    if rc != 0:
        why.append('returned %r' % (rc,))
    if differences is None:
        why.append('no comparison result')
    elif differences:
        why.append('%d differences' % len(differences))
    emit('step_result', id=step['id'], kind='compare', ok=not why, returncode=rc, expected=0, why=why, wait_limit_passed=rc is None, pid=pid, differences=(differences or [])[:50], conclusion=(report or {}).get('conclusion'), lr_by_epoch=(report or {}).get('lr_by_epoch'))
    return not why


def main():
    ctx = {'frozen_sha': {}, 'done_runs': {}, 'configs': {}}
    s_gpu('nvidia_smi')
    s_identity(ctx)
    ident = ctx.get('identity') or {}
    if (ident.get('user'), ident.get('hostname')) != (PAYLOAD['account'], PAYLOAD['hostname']):
        emit('done', reached='identity', all_expected=False, reason='account or host differs', tool_version=TOOL_VERSION)
        return
    try:
        problems = check_ledger() + check_cpu_sources()
        frozen_problems, manifest, record = read_frozen()
        problems += frozen_problems
        for path in (DDIR, WD):
            if exists_at_all(path):
                problems.append('already exists: %s' % path)
    except Exception as exc:
        emit('precheck', err(exc), item='exception')
        emit('done', reached='precheck', all_expected=False, reason=repr(exc)[:1500], tool_version=TOOL_VERSION)
        return
    if problems:
        emit('done', reached='precheck', all_expected=False, reason='; '.join(problems)[:3000], tool_version=TOOL_VERSION)
        return
    if not s_deploy(ctx):
        emit('done', reached='deploy', all_expected=False, reason='deploy stop point', tool_version=TOOL_VERSION)
        return
    os.mkdir(WD, 0o755)
    for name, spec in sorted(PAYLOAD['static'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256']:
            emit('done', reached='frozen', all_expected=False, reason='static file %s differs from its SHA' % name, tool_version=TOOL_VERSION)
            return
        ctx['frozen_sha'][name] = write_read_back(DDIR + '/frozen/' + name, data)
    ctx['frozen_sha']['frozen_h_manifest.jsonl'] = write_read_back(DDIR + '/frozen/frozen_h_manifest.jsonl', manifest)
    ctx['frozen_sha']['frozen_roots.json'] = write_read_back(DDIR + '/frozen/frozen_roots.json', record)
    retrieve(DDIR + '/frozen/frozen_h_manifest.jsonl', manifest)
    retrieve(DDIR + '/frozen/frozen_roots.json', record)
    reached = 'frozen'
    for step in PAYLOAD['steps']:
        try:
            ok = {'run': do_run, 'refusal': do_refusal, 'compare': do_compare}[step['kind']](step, ctx)
        except Exception as exc:
            emit('step_result', err(exc), id=step['id'], kind=step['kind'], ok=False, why=[repr(exc)[:1500]], returncode=None)
            ok = False
        reached = step['id']
        if not ok:
            s_gpu('nvidia_smi_after')
            emit('done', reached=reached, all_expected=False, reason='step %s did not give its expected result' % step['id'], gpu_stop=ctx.get('gpu_stop'), item_errors=dict(ITEM_ERRORS), tool_version=TOOL_VERSION, note='the group stops here: no retry, no signal, no cleanup; a reservation left open or held is for a person')
            return
    s_gpu('nvidia_smi_after')
    emit('done', reached=reached, all_expected=True, item_errors=dict(ITEM_ERRORS), tool_version=TOOL_VERSION, note='every step gave its expected result; this approves no training')


if __name__ == '__main__':
    main()
