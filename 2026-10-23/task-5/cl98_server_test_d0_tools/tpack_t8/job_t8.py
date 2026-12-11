"""CL v0.98 T8 job: one complete training epoch over the whole frozen list, through the rev9 entry unchanged, in its segment flow.  Deployed by remote_t8_start.py, started detached in its own session with stdin /dev/null, its stdout and stderr in the job directory; no SSH is attached.

Only an idle card starts the run (path A); anyone else on it goes back to waiting.  There is one run and no double run.  After it, mechanical checks from the run's own records: every sample exactly once, in the bound order, the identities against the frozen manifest, loss finite, the checkpoint and its lineage, the budget; then one CPU step reads the saved state back and replays the order from the seed.
Any failure ends the group; so does a run seen disturbed, after its records are read.  Nothing is retried, signalled, cleaned or switched; what is done and billed stays.
Readings are observed: samples every few seconds of nvidia-smi for this process, the allocator's own peaks beside them.  They say nothing about the moments between samples and are no bound on later runs.  completed approves no training."""
import hashlib
import json
import math
import os
import re
import selectors
import socket
import stat
import struct
import subprocess
import sys
import time

PAYLOAD_PATH, PAYLOAD_SHA256, JOB_PATH, JOB_SHA256 = sys.argv[1:5]
STATUS_REQUEST = b'{"op": "status"}\n'
KIB = 1024
TEXT_CAP = 64 * KIB
CHUNK = 1 << 20
WHITELIST = (('nvidia-smi',),)
GPU_CARDS = ['nvidia-smi', '--query-gpu=index,uuid,pci.bus_id,name,memory.used,memory.total,compute_mode', '--format=csv,noheader,nounits']
GPU_APPS = ['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory,process_name', '--format=csv,noheader,nounits']
GPU_TABLE = ['nvidia-smi']
TABLE_ROW = re.compile(r'^\|\s*(\d+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(\S+)\s+(.*?)\s*(\d+MiB|N/A)\s*\|$')
START_STATES = {'idle': 'A'}
WAIT_STATES = ('occupied_wait', 'unattributed_wait')
QUERY_TIMEOUT_S = 60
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


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_bound(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    if sha(data) != want:
        raise Refused('%s differs from the SHA it was started with' % path)
    return json.loads(data)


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
        ready = sel.select(QUERY_TIMEOUT_S)
        if not ready:
            raise RuntimeError('no answer from %s within %d s; it is left as it is' % (argv[0], QUERY_TIMEOUT_S))
        for key, _ in ready:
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


# ---------------------------------------------------------------- the card


class QueryUnknown(ValueError):
    """The query failed or its output is not whole.  Complete output with memory nobody is listed for is not this."""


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
    """The process table of the plain nvidia-smi output: the only place the process type shows.  Any row of another form is a query that did not come back whole."""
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
    """Every uid of the process, from its status file.  Anything else raises: a process that cannot be read has no known owner."""
    with open('%s/%d/status' % (target['proc_root'], pid), 'rb') as fh:
        found = [x.split()[1:] for x in fh.read().decode('ascii', 'replace').splitlines() if x.startswith('Uid:')]
    if len(found) != 1 or len(found[0]) != 4:
        raise ValueError('no Uid line for pid %d' % pid)
    return sorted({int(x) for x in found[0]})


def card_check(run):
    """One look at the bound card only; other cards do not count.  The state decides: idle (start); occupied_wait, unattributed_wait (wait); query_unknown, card_mismatch, mps, compute_mode, own_process, owner_unknown (the job ends)."""
    target = PAYLOAD['gpu_target']
    raw, card, processes, types, stops, used, free, total = {}, None, [], [], {}, None, None, None
    env = run['env']
    try:
        if env.get('CUDA_VISIBLE_DEVICES') != target['visible'] or env.get('CUDA_DEVICE_ORDER') != target['order'] or run['devices'] != [target['logical']]:
            raise CardMismatch('the run environment does not map to the target card')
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
            used, total = int(card['memory_used_mib']), int(card['memory_total_mib'])
        except ValueError as exc:
            raise QueryUnknown('target memory: %r' % (exc,))
        free = total - used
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
    for state in ('query_unknown', 'card_mismatch', 'mps', 'compute_mode', 'own_process', 'owner_unknown'):
        if state in stops:
            break
    else:
        if processes:
            state = 'occupied_wait'
        else:
            state = 'idle' if used <= target['unattributed_mib'] else 'unattributed_wait'
    return {'run': run['id'], 'state': state, 'path': START_STATES.get(state), 'stops': stops, 'target': target, 'card': card, 'processes': processes, 'table_rows': types, 'free_mib': free, 'used_mib': used, 'total_mib': total, 'own_uid': own, 'raw': raw,
            'elapsed_s': time.monotonic() - START, 'scope': 'an observation before this run; not exclusive use during it'}


def wait_for_card(run, ctx):
    """The check as often as the interval allows, up to the limit counted from the job's start.  Returns the check that lets the run start, or None with ctx['end'] set."""
    while True:
        check = card_check(run)
        emit('gpu_gate', check)
        ctx['gate_counts'][check['state']] = ctx['gate_counts'].get(check['state'], 0) + 1
        if check['path']:
            return check
        if check['state'] not in WAIT_STATES:
            ctx['end'] = {'state': 'stopped_card', 'reason': check['state'], 'run': run['id'], 'stops': check['stops']}
            return None
        left = PAYLOAD['wait']['limit'] - (time.monotonic() - START)
        if left <= 0:
            ctx['end'] = {'state': 'never_started', 'reason': check['state'], 'run': run['id']}
            return None
        time.sleep(min(PAYLOAD['wait']['interval'], left))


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


def ledger_problems(run):
    """Right before the reservation: the daemon answers, the stage is as bound, nothing of this stage is ACTIVE, the identity is unused, and this run still fits.  Nothing starts or restarts a daemon here."""
    status = read_status()
    stage = (status.get('stages') or {}).get(LEDGER['stage'])
    rows = status.get('reservations') or []
    problems = []
    if not stage:
        problems.append('stage %s is not in the ledger' % LEDGER['stage'])
    elif stage.get('cap_bytes') != LEDGER['cap_bytes'] or stage.get('fixed_overhead_bytes') != LEDGER['fixed_overhead_bytes']:
        problems.append('stage cap or fixed overhead differs: %s' % stage)
    if [r for r in rows if r.get('state') == 'ACTIVE' and str(r.get('task_id')).startswith(LEDGER['stage'] + ':')]:
        problems.append('an ACTIVE reservation of this stage exists')
    if '%s:%s' % (LEDGER['stage'], run['id']) in {r.get('task_id') for r in rows}:
        problems.append('run %s already has a reservation' % run['id'])
    held = sum(int(r.get('reserved_bytes') or 0) for r in rows if r.get('state') == 'HELD')
    if stage and stage.get('committed_bytes', 0) + stage.get('reserved_bytes', 0) + stage.get('fixed_overhead_bytes', 0) + held + run['reservation'] > LEDGER['cap_bytes']:
        problems.append('stage billing, the held reservations and this run are over the cap')
    emit('ledger_read', run=run['id'], problems=problems, stage=stage, held=len([r for r in rows if r.get('state') == 'HELD']))
    return problems


def ledger_after(run):
    """After the run, one reading of what is billed: T7 left this unread.  A reading only; if it fails that is written down."""
    try:
        status = read_status()
    except Exception as exc:
        emit('ledger_after', err(exc), run=run['id'])
        return
    rows = [r for r in status.get('reservations') or [] if r.get('task_id') == '%s:%s' % (LEDGER['stage'], run['id'])]
    emit('ledger_after', run=run['id'], stage=(status.get('stages') or {}).get(LEDGER['stage']), reservation=rows, current_free_bytes=status.get('current_free_bytes'))


# ---------------------------------------------------------------- the run


def config_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')


def run_config(run, ctx):
    """The deterministic rule, written out in the application: the common fields, then this run's.  Every other field stays as the template has it; the F-only fields stay pending."""
    frozen = DDIR + '/frozen/'
    values = dict(PAYLOAD['common'])
    values.update(run_identity=run['id'], output_dir=WD + '/' + run['id'], accelerator=run['accelerator'], devices=run['devices'], required_process_env=run['env'], budget_reservation_bytes=run['reservation'], train_batch_size=PAYLOAD['batch'],
                  test_application={'path': frozen + 'test_application.json', 'sha256': ctx['frozen_sha']['test_application.json']}, frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': ctx['frozen_sha']['frozen_h_manifest.jsonl']}, frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': ctx['frozen_sha']['frozen_roots.json']},
                  train_roots=[{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'train_data_path': r['train_data_path'], 'h5_dir': r['h5_dir'], 'h_count': r['h_count'], 'max_data_num': None, 'starting_frame': 0} for r in ROOTS],
                  segment={'max_epochs': run['epochs'], 'sample_indices_file': {'path': frozen + 'segment_indices.json', 'sha256': ctx['frozen_sha']['segment_indices.json']}, 'compare_checkpoint_epochs': [run['epochs']]})
    doc = json.loads(json.dumps(PAYLOAD['template']))
    doc['status'] = 'T8_SERVER_TEST_CONFIG'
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


class Sampler:
    """Every few seconds of a run: this process's used memory on the card, with its CUDA context, and anyone else on it.  A failed query or unreadable row is counted, never read as zero."""

    def __init__(self, run_id, card_uuid):
        self.run_id, self.card_uuid = run_id, card_uuid
        self.valid, self.failed, self.not_listed, self.peak_mib, self.others, self.vm_hwm_kib = 0, 0, 0, None, [], None
        self.pid = None

    def read_vm_hwm(self):
        with open('/proc/%d/status' % self.pid, 'rb') as fh:
            for line in fh.read().decode('ascii', 'replace').splitlines():
                if line.startswith('VmHWM:'):
                    return int(line.split()[1])
        return None

    def sample(self, pid):
        self.pid = pid
        row = {'run': self.run_id, 'pid': pid, 'elapsed_s': time.monotonic() - START}
        try:
            apps = [[f.strip() for f in x.split(',', 3)] for x in gpu_lines(GPU_APPS, {}, 'apps') if x.strip()]
            if any(len(f) != 4 for f in apps):
                raise QueryUnknown('a process row has another form')
        except (QueryUnknown, OSError, RuntimeError, ValueError) as exc:
            self.failed += 1
            emit('gpu_sample', row, state='failed', why=repr(exc)[:300])
            return
        mine = [f for f in apps if f[0] == self.card_uuid and f[1] == str(pid)]
        others = [f for f in apps if f[0] == self.card_uuid and f[1] != str(pid)]
        for uuid, other_pid, memory, name in others:
            try:
                uids = gpu_owner(int(other_pid), PAYLOAD['gpu_target'])
            except (OSError, ValueError) as exc:
                uids = repr(exc)[:200]
            self.others.append({'pid': other_pid, 'memory_mib': memory, 'name': name, 'uids': uids, 'elapsed_s': row['elapsed_s']})
        memory = None
        if not mine:
            self.not_listed += 1
        else:
            try:
                memory = int(mine[0][2])
            except ValueError:
                self.failed += 1
                emit('gpu_sample', row, state='failed', why='used memory is %r' % mine[0][2], others=[f[1] for f in others])
                return
            self.valid += 1
            self.peak_mib = memory if self.peak_mib is None else max(self.peak_mib, memory)
        try:
            self.vm_hwm_kib = self.read_vm_hwm() or self.vm_hwm_kib
        except (OSError, ValueError):
            pass
        emit('gpu_sample', row, state='read', used_mib=memory, others=[f[1] for f in others], vm_hwm_kib=self.vm_hwm_kib)

    def record(self):
        known = self.valid > 0 and self.failed == 0
        return {'memory': 'known' if known else 'unknown', 'observed_peak_mib': self.peak_mib if known else None, 'peak_of_valid_samples_mib': self.peak_mib, 'valid_samples': self.valid, 'failed_samples': self.failed, 'not_listed_samples': self.not_listed,
                'interval_s': PAYLOAD['wait']['sample'], 'scope': 'nvidia-smi used memory of this process, with its CUDA context, sampled during the run; an observed peak, not an absolute one', 'others_seen': self.others[:20], 'others_seen_count': len(self.others), 'vm_hwm_kib_last_seen': self.vm_hwm_kib}


def start_wait(step_id, argv, env, limit, sampler=None):
    """One start, stdin /dev/null, output in two exclusive files, its own session.  Waits with a limit; sends nothing, and a process still running is left as it is: the wait running out says nothing about the process having ended."""
    out_path, err_path = DDIR + '/logs/' + step_id + '.stdout', DDIR + '/logs/' + step_id + '.stderr'
    emit('step_start', id=step_id, argv=argv, wait_seconds=limit, monotonic_s=time.monotonic(), perf_counter_s=time.perf_counter())
    out_fd = os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    t_start = time.perf_counter()
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True, env=env)
    finally:
        os.close(out_fd)
        os.close(err_fd)
    deadline = time.monotonic() + limit
    next_sample = time.monotonic()
    rc = None
    while rc is None and time.monotonic() < deadline:
        rc = proc.poll()
        if rc is None:
            if sampler and time.monotonic() >= next_sample:
                next_sample = time.monotonic() + PAYLOAD['wait']['sample']
                sampler.sample(proc.pid)
            time.sleep(PAYLOAD['wait']['poll'])
    if rc is None:
        rc = proc.poll()
    t_end = time.perf_counter()
    EXTRA_READ.add(out_path)
    data, meta = bounded_read(out_path, CAPS['run_output'])
    return proc.pid, rc, data, {'started_perf_s': t_start, 'seen_ended_perf_s': t_end if rc is not None else None, 'stdout_bytes': meta['size'], 'stderr_bytes': os.lstat(err_path).st_size}


def report_of(data):
    rows = [l for l in (data or b'').decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    return json.loads(rows[-1]) if rows else None


def jsonl_of(run_dir, name):
    with open(run_dir + '/' + name, 'rb') as fh:
        return [json.loads(x) for x in fh.read().splitlines() if x.strip()]


def environment_problem(report):
    """The run opens with the same table, as T2 did: every entry must match and there must be nothing new.  Without the run record the result is not known, and that is a stop too."""
    try:
        with open(report['run_dir'] + '/run_record.json', 'rb') as fh:
            environment = json.loads(fh.read())['import_report']['environment']
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return 'the run record does not show the table result: %r' % (exc,)
    wanted = len(PAYLOAD['common']['approved_environment_exceptions'])
    matched, unmatched, unused = environment.get('matched') or [], environment.get('unmatched') or [], environment.get('unused_approved_entries') or []
    if len(matched) != wanted or unmatched or unused:
        return 'environment table: %d of %d matched, %d unmatched, %d unused' % (len(matched), wanted, len(unmatched), len(unused))
    return None


def step_problems(steps):
    """Every step's loss finite, in order, the steps the bound list must give, and its one tail batch: all of it from what the DataLoader really produced."""
    problems = []
    n, batch = PAYLOAD['samples'], PAYLOAD['batch']
    per_epoch = math.ceil(n / batch)
    if [(r.get('epoch'), r.get('batch_idx')) for r in steps] != [(1, b) for b in range(per_epoch)]:
        problems.append('not %d steps of epoch 1 in order, %d rows' % (per_epoch, len(steps)))
    for r in steps:
        try:
            raw = bytes.fromhex(r['loss_hex'])  # the tensor's own bytes; its type sets the width
            value = struct.unpack({4: '<f', 8: '<d'}[len(raw)], raw)[0]
        except (KeyError, ValueError, struct.error) as exc:
            problems.append('batch %r: loss not read: %r' % (r.get('batch_idx'), exc))
            break
        if not math.isfinite(value):
            problems.append('batch %r: loss is %r' % (r.get('batch_idx'), value))
            break
    tail = n % batch
    if [r.get('indices_count') for r in steps] != [batch] * (per_epoch - 1) + [tail or batch]:
        problems.append('batch sizes differ from the bound list')
    return problems


def exposure_problems(run_dir):
    """Every sample exactly once and in the bound order, by the row: batch by batch the consecutive positions of the list, 0 to N-1, nothing else counted or sampled."""
    n, batch = PAYLOAD['samples'], PAYLOAD['batch']
    rows = jsonl_of(run_dir, 'exposure_rank0.jsonl')
    problems = []
    per_epoch = math.ceil(n / batch)
    if [(r.get('epoch'), r.get('batch_idx'), r.get('global_step'), r.get('rank')) for r in rows] != [(1, b, b, 0) for b in range(per_epoch)]:
        problems.append('exposure rows: not epoch 1, batches and steps 0 to %d, rank 0' % (per_epoch - 1))
    seen = [i for r in rows for i in (r.get('indices') or [])]
    if len(seen) != n:
        problems.append('exposure holds %d samples, N is %d' % (len(seen), n))
    if seen != list(range(n)):
        where = next((p for p, (a, b) in enumerate(zip(seen, range(n))) if a != b), min(len(seen), n))
        problems.append('exposure differs from the bound order first at position %d' % where)
    return problems, {'samples_exposed': len(seen), 'distinct': len(set(seen)), 'rows': len(rows)}


def identity_problems(run_dir):
    """Index to identity: the manifest the run wrote, in dataset order, against the frozen manifest, line for line as a set; each root's samples together, in root order, exactly its count."""
    problems = []
    with open(run_dir + '/sample_manifest.jsonl', 'rb') as fh:
        lines = fh.read().splitlines()
    with open(DDIR + '/frozen/frozen_h_manifest.jsonl', 'rb') as fh:
        frozen = fh.read().splitlines()
    if len(lines) != PAYLOAD['samples'] or len(frozen) != PAYLOAD['samples']:
        problems.append('manifest %d lines, frozen %d, N %d' % (len(lines), len(frozen), PAYLOAD['samples']))
    if sorted(lines) != sorted(frozen):
        problems.append('the run manifest and the frozen manifest hold different identities')
    if len(set(lines)) != len(lines):
        problems.append('an identity repeats in the run manifest')
    order, counts = [], {}
    for line in lines:
        root = json.loads(line)['root_id']
        counts[root] = counts.get(root, 0) + 1
        if not order or order[-1] != root:
            order.append(root)
    if order != [r['root_id'] for r in ROOTS]:
        problems.append('the samples of each root are not together in root order')
    if counts != {r['root_id']: r['h_count'] for r in ROOTS}:
        problems.append('samples per root differ from the bound counts')
    return problems, {'manifest_lines': len(lines), 'frozen_lines': len(frozen), 'manifest_sha256': hash_file(run_dir + '/sample_manifest.jsonl'), 'samples_per_root': counts}


def event_problems(run_dir, batch):
    """What the entry itself recorded: the loader it really used, the shuffle order bound call by call over the roots, the epoch it finished."""
    events = jsonl_of(run_dir, 'run_events.jsonl')
    by = {}
    for e in events:
        by.setdefault(e.get('kind'), []).append(e)
    problems = []
    sampler = (by.get('sampler_record') or [{}])[0]
    if not str(sampler.get('sampler_class')).endswith('SequentialSampler') or sampler.get('batch_size') != batch or sampler.get('loader_drop_last') is not False or sampler.get('num_workers') != PAYLOAD['common']['load_num_workers']:
        problems.append('the loader was not the bound one: %r' % (sampler,))
    trace = (by.get('shuffle_trace') or [{}])[0]
    calls = trace.get('calls') or []
    if trace.get('problems') != [] or [c.get('length') for c in calls] != [r['h_count'] for r in ROOTS]:
        problems.append('the shuffle trace does not cover the roots in order')
    seeded = (by.get('seeded') or [{}])[0]
    if not calls or seeded.get('seed') != PAYLOAD['common']['seed'] or seeded.get('numpy_state_sha256') != trace.get('numpy_state_before_build') or calls[0].get('state_before') != trace.get('numpy_state_before_build'):
        problems.append('numpy randomness was consumed between the seed and the first shuffle')
    built = (by.get('dataset_built') or [{}])[0]
    if built.get('samples') != PAYLOAD['samples']:
        problems.append('the dataset has %r samples' % (built.get('samples'),))
    end = (by.get('run_end') or [{}])[0]
    if end.get('completed_epochs') != 1 or end.get('saved_epochs') != [1]:
        problems.append('the run ended at %r' % (end,))
    if (by.get('trainer_resolved') or [{}])[0].get('problems') != []:
        problems.append('the trainer differs from the application')
    limits, peaks = by.get('gpu_allocator_limit') or [], by.get('gpu_memory_peak') or []
    if limits:
        problems.append('the run events show an allocator limit; T8 has none')
    if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:
        problems.append('the run events do not show the memory peaks')
    return problems, {'allocator_peaks': peaks, 'manifest_sha256': built.get('manifest_sha256'), 'calls': calls}


def lineage_problems(report, manifest_sha):
    """One run start, one completion line at epoch 1 at the last step, the file there with that SHA."""
    rows = [json.loads(x) for x in open(report['lineage'], 'rb').read().splitlines() if x.strip()]
    problems = []
    starts = [r for r in rows if r.get('kind') == 'run_start']
    done = [r for r in rows if r.get('kind') == 'checkpoint_complete']
    if len(starts) != 1 or starts[0].get('manifest_sha256') != manifest_sha or starts[0].get('resume_origin') is not None:
        problems.append('the lineage run start differs')
    if len(done) != 1 or done[0].get('epoch') != 1 or done[0].get('global_step') != math.ceil(PAYLOAD['samples'] / PAYLOAD['batch']) or done[0].get('prev_same_branch') is not None:
        problems.append('the lineage has no one completion at epoch 1 and its last step: %r' % ([(r.get('epoch'), r.get('global_step')) for r in done],))
        return problems, None, None
    row = done[0]
    if hash_file(row['checkpoint_path']) != row['checkpoint_sha256']:
        problems.append('the checkpoint differs from its completion line')
    return problems, row, starts[0] if starts else None


def budget_problems(report, run):
    """The budget log's own rows, and the settlement: billing, which is no acceptance of anything inside."""
    rows = jsonl_of(report['run_dir'], 'budget_log.jsonl')
    problems = []
    if [r for r in rows if r.get('event') in ('after_save', 'post_complete') and r.get('passed') is not True]:
        problems.append('a budget row did not pass')
    if not [r for r in rows if r.get('event') == 'post_complete' and r.get('epoch') == 1]:
        problems.append('no post-completion budget row for epoch 1')
    used = [r['used_allocated_bytes'] for r in rows if type(r.get('used_allocated_bytes')) is int]
    if used and max(used) > run['reservation']:
        problems.append('used %d over the reservation %d' % (max(used), run['reservation']))
    settlement = report.get('settlement') or {}  # the ledger's commit answer: an artifact and its billed bytes; it names no state
    if not settlement.get('artifact_id') or type(settlement.get('committed_bytes')) is not int or settlement['committed_bytes'] > run['reservation']:
        problems.append('settlement is %r' % (report.get('settlement'),))
    return problems, {'used_allocated_bytes_last': used[-1] if used else None, 'settlement': report.get('settlement')}


def measure(report, listing, clock):
    """Three segments.  The entry's timing rows carry perf_counter times; on Linux it and this job's perf_counter read the same system-wide clock, so the boundaries line up.  If they do not come out in order nothing is computed.  Timing informs and is no pass condition.  Time before a batch is what passes between batch hooks, the fetch and the hooks around it, not the fetch alone."""
    sizes = {os.path.basename(f['path']): f['size'] for f in listing}
    out = {'files': sizes, 'checkpoint_bytes': {k: v for k, v in sizes.items() if k.endswith('.ckpt')}, 'stdout_bytes': clock['stdout_bytes'], 'stderr_bytes': clock['stderr_bytes'], 'log_scope': 'bytes of each file at the end of the run'}
    try:
        steps = jsonl_of(report['run_dir'], 'step_log_rank0.jsonl')
        rows = jsonl_of(report['run_dir'], 'timing_rank0.jsonl')
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return dict(out, timing='not usable', timing_problems=['not read: %r' % (exc,)])
    problems = []
    if not rows or [(r.get('epoch'), r.get('batch_idx'), r.get('samples')) for r in rows] != [(r.get('epoch'), r.get('batch_idx'), r.get('indices_count')) for r in steps]:
        problems.append('%d rows do not match the %d steps one for one' % (len(rows), len(steps)))
    for r in rows:
        for name in ('before_batch_s', 'batch_s', 'end_s'):
            value = r.get(name)
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                problems.append('batch %r: %s is %r' % (r.get('batch_idx'), name, value))
    if problems:
        return dict(out, timing='not usable', timing_problems=problems[:20])
    first = rows[0]['end_s'] - rows[0]['batch_s'] - rows[0]['before_batch_s']
    last = rows[-1]['end_s']
    if not clock['started_perf_s'] <= first <= last or clock['seen_ended_perf_s'] is None or last > clock['seen_ended_perf_s']:
        return dict(out, timing='not usable', timing_problems=['the clocks do not line up: start %r, first batch %r, last %r, ended %r' % (clock['started_perf_s'], first, last, clock['seen_ended_perf_s'])])
    took = sorted(r['batch_s'] for r in rows)
    before = sum(r['before_batch_s'] for r in rows)
    middle = len(took) // 2
    wall = last - first
    return dict(out, timing='usable', start_segment_s=first - clock['started_perf_s'], epoch_segment_s=wall, finish_segment_s=clock['seen_ended_perf_s'] - last, segment_scope='start: process to the first batch, with binding checks, hashing and the data build; epoch: the batch-hook window of the whole epoch; finish: saving, settling and exit, to within the job poll',
                samples=sum(r['samples'] for r in rows), samples_per_s=sum(r['samples'] for r in rows) / wall if wall > 0 else None, batch_s_median=took[middle] if len(took) % 2 else (took[middle - 1] + took[middle]) / 2, batch_s_p95=took[(len(took) * 95) // 100], batch_s_max=took[-1], before_batch_share=before / (before + sum(took)) if before + sum(took) > 0 else None, before_batch_scope='time between batch hooks: the fetch and the hooks around it')


def list_root(output):
    """Every file of the run by name, size and SHA.  The status tool brings the small records back; nothing leaves from here."""
    listing = []
    for base, dirs, names in os.walk(output):
        dirs.sort()
        for name in sorted(names):
            full = os.path.join(base, name)
            listing.append({'path': full, 'size': os.lstat(full).st_size, 'sha256': hash_file(full)})
    emit('run_tree', root=output, files=listing, total_bytes=sum(r['size'] for r in listing))
    return listing


def seen_oom(output):
    text = (output or b'').decode('utf-8', 'replace').lower()
    return 'out of memory' in text or 'outofmemory' in text


def acceptance(run, report):
    """Everything the ruling lists for one complete epoch, from the run's own files.  Each read that fails is a failed check, never a pass."""
    why, record = [], {}
    run_dir = report['run_dir']
    for name, fn in (('environment', lambda: ([p for p in [environment_problem(report)] if p], None)),
                     ('steps', lambda: (step_problems(jsonl_of(run_dir, 'step_log_rank0.jsonl')), None)),
                     ('exposure', lambda: exposure_problems(run_dir)),
                     ('identity', lambda: identity_problems(run_dir)),
                     ('events', lambda: event_problems(run_dir, PAYLOAD['batch'])),
                     ('budget', lambda: budget_problems(report, run))):
        try:
            problems, facts = fn()
        except (OSError, TypeError, KeyError, ValueError, AttributeError, IndexError) as exc:
            problems, facts = ['not read: %r' % (exc,)], None
        why.extend('%s: %s' % (name, p) for p in problems)
        record[name] = {'problems': problems, 'facts': facts}
    try:
        built = (record['events']['facts'] or {}).get('manifest_sha256')
        if built != (record['identity']['facts'] or {}).get('manifest_sha256'):
            why.append('identity: the manifest SHA in the events differs from the file')
        problems, row, start = lineage_problems(report, built)
    except (OSError, TypeError, KeyError, ValueError, AttributeError) as exc:
        problems, row, start = ['not read: %r' % (exc,)], None, None
    why.extend('lineage: %s' % p for p in problems)
    record['lineage'] = {'problems': problems, 'checkpoint': row}
    try:
        with open(run_dir + '/coverage.json', 'rb') as fh:
            tail = (json.loads(fh.read()).get('tail_batch') or {}).get('sizes')
        want_tail = [PAYLOAD['samples'] % PAYLOAD['batch']] if PAYLOAD['samples'] % PAYLOAD['batch'] else None
        if tail != want_tail:
            why.append('coverage: the tail batch was %r, the bound list gives %r' % (tail, want_tail))
    except (OSError, ValueError, AttributeError) as exc:
        why.append('coverage: not read: %r' % (exc,))
    return why, record, row, start


def do_run(step, ctx):
    run = RUNS_BY_ID[step['id']]
    check = wait_for_card(run, ctx)  # before its config, its reservation and its root
    if check is None:
        emit('step_result', id=step['id'], kind='run', step=run['step'], ok=False, returncode=None, expected=step['expect'], why=[ctx['end']['reason']], wait_limit_passed=False, not_started=True, gpu_state=ctx['end']['reason'])
        return False
    try:
        problems = ledger_problems(run)
    except Exception as exc:
        problems = ['the ledger did not answer: %r' % (exc,)]
    if problems:
        ctx['end'] = {'state': 'stopped_ledger', 'reason': '; '.join(problems)[:1500], 'run': run['id']}
        emit('step_result', id=step['id'], kind='run', step=run['step'], ok=False, returncode=None, expected=step['expect'], why=problems, wait_limit_passed=False, not_started=True, gpu_state=check['state'], path=check['path'])
        return False
    doc = run_config(run, ctx)
    data = config_bytes(doc)
    path = DDIR + '/configs/' + run['id'] + '.json'
    config_sha = write_read_back(path, data)
    ctx['configs'][run['id']] = (path, config_sha)
    env = {k: v for k, v in os.environ.items() if k not in run['env']}
    ctx['started'].append(run['id'])
    sampler = Sampler(run['id'], check['card']['uuid'])
    pid, rc, output, clock = start_wait(run['id'], [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', step['mode'], '--config', path, '--config-sha256', config_sha], env, PAYLOAD['wait']['run'], sampler)
    report = report_of(output)
    why = []
    if rc is None:
        why.append('wait limit passed; the process is left as it is and may still be running')
    elif rc != step['expect']:
        why.append('returned %r, expected %r' % (rc, step['expect']))
    if rc == 0 and report is None:
        why.append('no report')
    record, origin, start = None, None, None
    if rc == 0 and report:
        more, record, origin, start = acceptance(run, report)
        why.extend(more)
    output_dir = WD + '/' + run['id']
    listing = list_root(output_dir) if os.path.isdir(output_dir) else []
    if rc == 0 and report:
        ctx['done_runs'][run['id']] = {'output_dir': output_dir, 'lineage': report.get('lineage'), 'run_dir': report.get('run_dir'), 'root_id': report.get('root_id'), 'checkpoint': origin, 'run_start': start, 'config': path}
    time.sleep(PAYLOAD['wait']['sample'])  # a run that has just ended may still be listed for a moment, and an own or unreadable process would end the group
    after = card_check(run)
    emit('gpu_gate_after', after)
    memory = sampler.record()
    disturbed = bool(sampler.others) or bool(after['processes'] and after['state'] == 'occupied_wait')
    measured = measure(report, listing, clock) if rc == 0 and report else None
    err_text = None
    if rc != 0:
        EXTRA_READ.add(DDIR + '/logs/' + run['id'] + '.stderr')
        err_text, _meta = bounded_read(DDIR + '/logs/' + run['id'] + '.stderr', CAPS['run_output'])
    oom = rc not in (0, None) and (seen_oom(output) or seen_oom(err_text))
    ledger_after(run)
    emit('step_result', {'id': step['id'], 'kind': 'run', 'step': run['step'], 'ok': not why, 'returncode': rc, 'expected': step['expect'], 'why': why, 'wait_limit_passed': rc is None, 'pid': pid, 'config_sha256': config_sha, 'path': check['path'], 'gpu_state': check['state'], 'batch': PAYLOAD['batch'], 'role': step['role'], 'acceptance': record, 'report_status': (report or {}).get('status'),
                         'memory': memory, 'disturbed': disturbed, 'oom': oom, 'measured': measured, 'clock': clock, 'card_total_mib': check.get('total_mib')})
    if why:
        ctx['end'] = {'state': 'stopped_oom' if oom else 'stopped_step', 'reason': 'step %s: %s' % (step['id'], '; '.join(why)[:1200]), 'run': run['id']}
        return False
    if after['stops']:
        ctx['end'] = {'state': 'stopped_card', 'reason': after['state'], 'run': run['id'], 'stops': after['stops']}
        return False
    if disturbed:
        ctx['end'] = {'state': 'stopped_disturbed', 'reason': 'run %s was seen sharing the card: its readings are unknown; its records stay' % run['id'], 'run': run['id']}
        return False
    return True


def do_readback(step, ctx):
    """On the CPU, read only: the saved state's recovery fields back through the entry's own check, and the dataset order replayed from the seed against the run's manifest."""
    run = ctx['done_runs'][step['of']]
    spec = {'checkpoint': run['checkpoint'], 'run_start': run['run_start'], 'run_dir': run['run_dir'], 'seed': PAYLOAD['common']['seed'], 'rng_sources': PAYLOAD['rng_sources'], 'roots': [{'root_id': r['root_id'], 'file_list': r['h5_dir'] + '/file_list.pkl'} for r in ROOTS]}
    env = {k: v for k, v in os.environ.items()}
    env['CUDA_VISIBLE_DEVICES'] = ''
    pid, rc, output, clock = start_wait(step['id'], [PAYLOAD['interpreter'], '-B', DDIR + '/t8_readback.py', '--spec', json.dumps(spec, sort_keys=True)], env, PAYLOAD['wait']['readback'])
    report = report_of(output)
    why = []
    if rc != 0:
        why.append('returned %r' % (rc,))
    if report is None or 'problems' not in report:
        why.append('no result')
    elif report['problems']:
        why.extend(report['problems'][:20])
    emit('step_result', id=step['id'], kind='readback', ok=not why, returncode=rc, expected=0, why=why, wait_limit_passed=rc is None, pid=pid, result=report, clock=clock)
    return not why


def finish(ctx, end):
    """The state the job ended in, in one exclusive file.  Nothing is retried, signalled or cleaned; a reservation left open or held is for a person."""
    row = dict(end, started_runs=ctx['started'], finished_runs=sorted(ctx['done_runs']), gate_counts=ctx['gate_counts'], elapsed_s=time.monotonic() - START, time_ns=time.time_ns())
    emit('done', row)
    write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n', 0o444)


def main():
    ctx = {'frozen_sha': JOB['frozen_sha'], 'done_runs': {}, 'configs': {}, 'started': [], 'gate_counts': {}, 'end': None}
    emit('job_start', pid=os.getpid(), argv=sys.argv, limit_s=PAYLOAD['wait']['limit'], interval_s=PAYLOAD['wait']['interval'], sample_s=PAYLOAD['wait']['sample'], samples=PAYLOAD['samples'], batch=PAYLOAD['batch'], roots=len(ROOTS))
    for step in PAYLOAD['steps']:
        if time.monotonic() - START >= PAYLOAD['wait']['limit']:  # the limit counts waiting and the run alike; nothing new starts past it, and a run already going is not cut
            finish(ctx, {'state': 'job_limit_after_partial' if ctx['started'] else 'never_started', 'reason': 'the job limit passed before step %s' % step.get('id', step['kind']), 'run': step.get('id')})
            return
        try:
            ok = {'run': do_run, 'readback': do_readback}[step['kind']](step, ctx)
        except Exception as exc:
            emit('step_result', err(exc), id=step.get('id', step['kind']), kind=step['kind'], ok=False, why=[repr(exc)[:1500]], returncode=None)
            ok = False
        if not ok:
            finish(ctx, ctx['end'] or {'state': 'stopped_step', 'reason': 'step %s did not give its expected result' % step.get('id', step['kind']), 'run': step.get('id')})
            return
    finish(ctx, {'state': 'completed', 'reason': 'every step gave its expected result; this approves no training'})


START = time.monotonic()
PAYLOAD = read_bound(PAYLOAD_PATH, PAYLOAD_SHA256)
JOB = read_bound(JOB_PATH, JOB_SHA256)
CAPS = PAYLOAD['caps']
LEDGER = PAYLOAD['ledger']
ROOTS = PAYLOAD['roots']
DDIR = PAYLOAD['deploy_dir']
WD = PAYLOAD['write_domain']
RUNS_BY_ID = {r['id']: r for r in PAYLOAD['runs']}

if __name__ == '__main__':
    main()
