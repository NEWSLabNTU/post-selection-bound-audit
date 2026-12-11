"""CL v0.98 T7 job: picks the first training batch by a bound rule, then repeats and resumes that choice.  Deployed by remote_t7_start.py, started detached in its own session with stdin /dev/null, its stdout and stderr in the job directory; no SSH is attached.

Only an idle card starts a run (path A); anyone else on it goes back to waiting.  Candidates 64 then 128 run in full; the rule picks without a person; then one independent repeat, a one-epoch part and a resume, all at the choice.
Any OOM or failure ends the whole group; so does any run seen disturbed, or a candidate with no valid memory reading, because unknown is not unqualified.  Nothing is retried, signalled, cleaned or switched; what is done and billed stays.
A candidate also needs a whole timing record of epoch 2; for the other runs timing only informs.
Readings are observed: samples every few seconds of nvidia-smi for this process, the allocator's own peaks beside them.  They say nothing about the moments between samples and are no bound on later runs."""
import base64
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
RECORD_NAMES = ('reservation.json', 'RUN_LINEAGE.jsonl', 'run_record.json', 'run_events.jsonl', 'step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'budget_log.jsonl', 'coverage.json', 'verification_record.json', 'sample_manifest.jsonl', 'timing_rank0.jsonl')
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
SELECTED_RUN = 'selected_candidate'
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


def exists_at_all(path):
    try:
        os.lstat(path)
    except FileNotFoundError:
        return False
    return True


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
            ctx['end'] = {'state': 'wait_limit_after_partial' if ctx['started'] else 'never_started', 'reason': check['state'], 'run': run['id']}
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
    """Right before a reservation: the daemon answers, the stage is as bound, nothing of this stage is ACTIVE, the identity is unused, and this run still fits.  Nothing starts or restarts a daemon here."""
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


# ---------------------------------------------------------------- the runs


def config_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')


def batch_of(step, ctx):
    return ctx['selected'] if step['batch'] == 'selected' else step['batch']


def run_config(run, ctx, step):
    """The deterministic rule, written out in the application: the common fields, then this run's.  Every other field stays as the template has it."""
    output = WD + '/' + run['id']
    frozen = DDIR + '/frozen/'
    values = dict(PAYLOAD['common'])
    values.update(run_identity=run['id'], output_dir=output, accelerator=run['accelerator'], devices=run['devices'], required_process_env=run['env'], budget_reservation_bytes=run['reservation'], train_batch_size=batch_of(step, ctx),
                  test_application={'path': frozen + 'test_application.json', 'sha256': ctx['frozen_sha']['test_application.json']}, frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': ctx['frozen_sha']['frozen_h_manifest.jsonl']}, frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': ctx['frozen_sha']['frozen_roots.json']},
                  train_roots=[{'root_id': ROOT['root_id'], 'artifact_sha256': ROOT['artifact_sha256'], 'train_data_path': ROOT['train_data_path'], 'h5_dir': ROOT['h5_dir'], 'h_count': ROOT['h_count'], 'max_data_num': None, 'starting_frame': 0}],
                  segment={'max_epochs': run['epochs'], 'sample_indices_file': {'path': frozen + 'segment_indices.json', 'sha256': ctx['frozen_sha']['segment_indices.json']}, 'compare_checkpoint_epochs': [run['epochs']]})
    if step.get('parent'):
        parent = ctx['done_runs'][step['parent']]
        values.update(parent_roots=[{'root_id': step['parent'], 'path': parent['output_dir'], 'lineage_sha256': hash_file(parent['lineage'])}], verification_roots=[], approved_verification_rule_version=PAYLOAD['rule_version'])
    doc = json.loads(json.dumps(PAYLOAD['template']))
    doc['status'] = 'T7_SERVER_TEST_CONFIG'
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
    EXTRA_READ.add(out_path)
    data, meta = bounded_read(out_path, CAPS['run_output'])
    return proc.pid, rc, data


def report_of(data):
    rows = [l for l in (data or b'').decode('utf-8', 'replace').splitlines() if l.startswith('{')]
    return json.loads(rows[-1]) if rows else None


def run_events(report):
    with open(report['run_dir'] + '/run_events.jsonl', 'rb') as fh:
        return [json.loads(x) for x in fh.read().splitlines()]


def environment_problem(report):
    """The first run opens with the same table, as T2 did: every entry must match and there must be nothing new.  Without the run record the result is not known, and that is a stop too."""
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


def gpu_memory_record(report):
    """The second reading: the allocator's own peaks.  This run has no allocator limit.  The record, whatever it says, and what is wrong with it."""
    try:
        events = run_events(report)
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return None, 'the run events do not show the allocator peaks: %r' % (exc,)
    limits = [r for r in events if r.get('kind') == 'gpu_allocator_limit']
    peaks = [r for r in events if r.get('kind') == 'gpu_memory_peak']
    record = {'limit': limits, 'peak': peaks}
    if limits:
        return record, 'the run events show an allocator limit; T7 has none'
    if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:
        return record, 'the run events do not show the memory peaks'
    return record, None


def jsonl_of(run_dir, name):
    with open(run_dir + '/' + name, 'rb') as fh:
        return [json.loads(x) for x in fh.read().splitlines() if x.strip()]


def run_checks(run, step, report, batch):
    """Numbers and shape of a finished run: every step's loss finite, the steps each epoch of the bound sample list must have, in order, and its one tail batch."""
    problems = []
    try:
        rows = jsonl_of(report['run_dir'], 'step_log_rank0.jsonl')
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return ['the step log was not read: %r' % (exc,)]
    per_epoch = math.ceil(PAYLOAD['samples'] / batch)
    first = 2 if step.get('parent') else 1
    wanted = [(e, b) for e in range(first, run['epochs'] + 1) for b in range(per_epoch)]
    if [(r.get('epoch'), r.get('batch_idx')) for r in rows] != wanted:
        problems.append('not %d steps in each epoch from %d to %d' % (per_epoch, first, run['epochs']))
    for r in rows:
        try:
            raw = bytes.fromhex(r['loss_hex'])  # the tensor's own bytes; its type sets the width
            value = struct.unpack({4: '<f', 8: '<d'}[len(raw)], raw)[0]
        except (KeyError, ValueError, struct.error) as exc:
            problems.append('epoch %r batch %r: loss not read: %r' % (r.get('epoch'), r.get('batch_idx'), exc))
            break
        if not math.isfinite(value):
            problems.append('epoch %r batch %r: loss is %r' % (r.get('epoch'), r.get('batch_idx'), value))
            break
    tail = PAYLOAD['samples'] % batch
    want_counts = [batch] * (per_epoch - 1) + [tail or batch]
    for e in range(first, run['epochs'] + 1):
        if [r.get('indices_count') for r in rows if r.get('epoch') == e] != want_counts:
            problems.append('epoch %d batch sizes differ from the bound list' % e)
            break
    return problems


def second_epoch_timing(report):
    """The timing rows of epoch 2 and what is wrong with them: one for one with the step log, the samples of each batch, every time a finite value of at least 0, the ends in order, and a window longer than 0."""
    try:
        steps = [r for r in jsonl_of(report['run_dir'], 'step_log_rank0.jsonl') if r.get('epoch') == 2]
        rows = [r for r in jsonl_of(report['run_dir'], 'timing_rank0.jsonl') if r.get('epoch') == 2]
    except (OSError, TypeError, KeyError, ValueError, AttributeError) as exc:
        return None, ['not read: %r' % (exc,)]
    if not rows or [(r.get('epoch'), r.get('batch_idx')) for r in rows] != [(r.get('epoch'), r.get('batch_idx')) for r in steps]:
        return None, ['%d rows do not match the %d steps of the step log one for one' % (len(rows), len(steps))]
    if [r.get('samples') for r in rows] != [r.get('indices_count') for r in steps]:
        return None, ['the samples of a row differ from its batch in the step log']
    if sum(r['samples'] for r in rows) != PAYLOAD['samples']:
        return None, ['the samples add up to %r, not %r' % (sum(r['samples'] for r in rows), PAYLOAD['samples'])]
    for r in rows:
        for name in ('before_batch_s', 'batch_s', 'end_s'):
            value = r.get(name)
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                return None, ['batch %r: %s is %r' % (r.get('batch_idx'), name, value)]
    ends = [r['end_s'] for r in rows]
    if any(later < earlier for earlier, later in zip(ends, ends[1:])):
        return None, ['end_s goes backwards']
    if not ends[-1] - (ends[0] - rows[0]['batch_s'] - rows[0]['before_batch_s']) > 0:
        return None, ['the window is not longer than 0']
    return rows, []


def measure(report, listing, run):
    """The measuring window is epoch 2; the first is warm-up.  The figures are the batch-hook window of the entry's own clock, computed only from a whole record.  Time before a batch is what passes between batch hooks, so it holds the fetch and the hooks around it, not the fetch alone."""
    out = {'window': 'epoch 2', 'checkpoint_bytes': {f['path'].rsplit('/', 1)[1]: f['size'] for f in listing if f['path'].endswith('.ckpt')}}
    if run['epochs'] < 2:
        return dict(out, window='not applicable', second_epoch_measure='not_applicable', note='\u7b2c 2 epoch \u6d4b\u91cf\u4e0d\u9002\u7528')
    rows, problems = second_epoch_timing(report)
    if problems:
        return dict(out, timing='not usable', timing_problems=problems)
    steps = sorted(r['batch_s'] for r in rows)
    wall = rows[-1]['end_s'] - (rows[0]['end_s'] - rows[0]['batch_s'] - rows[0]['before_batch_s'])
    before = sum(r['before_batch_s'] for r in rows)
    samples = sum(r['samples'] for r in rows)
    middle = len(steps) // 2
    median = steps[middle] if len(steps) % 2 else (steps[middle - 1] + steps[middle]) / 2
    return dict(out, wall_s=wall, samples=samples, samples_per_s=samples / wall if wall > 0 else None, batch_s_median=median, batch_s_max=steps[-1], before_batch_share=before / (before + sum(steps)) if before + sum(steps) > 0 else None, before_batch_scope='time between batch hooks: the fetch and the hooks around it')


def over_limit(peak_mib, total_mib):
    """At most 80 % of the total, in whole numbers: no rounding decides a case at the line."""
    return peak_mib * PAYLOAD['memory_ratio'][1] > total_mib * PAYLOAD['memory_ratio'][0]


def list_root(output):
    """Every file of a run by name, size and SHA.  The status tool brings the small records back; nothing leaves from here."""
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
    batch = batch_of(step, ctx)
    doc = run_config(run, ctx, step)
    data = config_bytes(doc)
    path = DDIR + '/configs/' + run['id'] + '.json'
    config_sha = write_read_back(path, data)
    ctx['configs'][run['id']] = (path, config_sha)
    parent_before = hash_tree(ctx['done_runs'][step['parent']]['output_dir']) if step.get('parent') else None
    args = list(step['args']) + (resume_args(step, ctx) if step.get('parent') else [])
    env = {k: v for k, v in os.environ.items() if k not in run['env']}
    ctx['started'].append(run['id'])
    sampler = Sampler(run['id'], check['card']['uuid'])
    pid, rc, output = start_wait(run['id'], [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', step['mode'], '--config', path, '--config-sha256', config_sha] + args, env, PAYLOAD['wait']['run'], sampler)
    report = report_of(output)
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
    allocator_peaks = None
    if rc == 0 and report:
        allocator_peaks, problem = gpu_memory_record(report)
        if problem:
            why.append(problem)
        why.extend(run_checks(run, step, report, batch))
    unchanged = None
    if parent_before is not None:
        unchanged = hash_tree(ctx['done_runs'][step['parent']]['output_dir']) == parent_before
        if not unchanged:
            why.append('the parent root changed')
    output_dir = WD + '/' + run['id']
    listing = list_root(output_dir) if os.path.isdir(output_dir) else []
    if rc == 0 and report:
        ctx['done_runs'][run['id']] = {'output_dir': output_dir, 'lineage': report.get('lineage'), 'run_dir': report.get('run_dir'), 'root_id': report.get('root_id')}
    time.sleep(PAYLOAD['wait']['sample'])  # a run that has just ended may still be listed for a moment, and an own or unreadable process would end the group
    after = card_check(run)
    emit('gpu_gate_after', after)
    memory = sampler.record()
    disturbed = bool(sampler.others) or bool(after['processes'] and after['state'] == 'occupied_wait')
    measured = measure(report, listing, run) if rc == 0 and report else None
    if step['role'] == 'candidate' and measured and measured.get('timing_problems'):  # a stop like any failed check: unknown is not unqualified, and no other candidate is chosen
        why.extend('timing of epoch 2: %s' % p for p in measured['timing_problems'])
    err_text = None
    if rc != 0:
        EXTRA_READ.add(DDIR + '/logs/' + run['id'] + '.stderr')
        err_text, _meta = bounded_read(DDIR + '/logs/' + run['id'] + '.stderr', CAPS['run_output'])
    oom = rc not in (0, None) and (seen_oom(output) or seen_oom(err_text))
    limit_mib = None if memory['observed_peak_mib'] is None or check.get('total_mib') is None else check['total_mib'] * PAYLOAD['memory_ratio'][0] / PAYLOAD['memory_ratio'][1]
    result = {'id': step['id'], 'kind': 'run', 'step': run['step'], 'ok': not why, 'returncode': rc, 'expected': step['expect'], 'why': why, 'wait_limit_passed': rc is None, 'pid': pid, 'config_sha256': config_sha, 'path': check['path'], 'gpu_state': check['state'], 'batch': batch, 'role': step['role'], 'allocator_peaks': allocator_peaks, 'parent_unchanged': unchanged, 'report_status': (report or {}).get('status'),
              'memory': memory, 'disturbed': disturbed, 'oom': oom, 'measured': measured, 'card_total_mib': check.get('total_mib'), 'selection_line_mib': limit_mib}
    if step['role'] == 'candidate':
        qualified = not why and not disturbed and not oom and memory['memory'] == 'known' and not over_limit(memory['observed_peak_mib'], check['total_mib'])
        ctx['candidates'][str(batch)] = {'run': run['id'], 'qualified': qualified, 'disturbed': disturbed, 'memory': memory['memory'], 'observed_peak_mib': memory['observed_peak_mib'], 'card_total_mib': check.get('total_mib'), 'problems': why}
        result['qualified'] = qualified
    emit('step_result', result)
    if why:
        ctx['end'] = {'state': 'stopped_oom' if oom else 'stopped_step', 'reason': 'step %s: %s' % (step['id'], '; '.join(why)[:1200]), 'run': run['id']}
        return False
    if after['stops']:
        ctx['end'] = {'state': 'stopped_card', 'reason': after['state'], 'run': run['id'], 'stops': after['stops']}
        return False
    if disturbed:
        ctx['end'] = {'state': 'stopped_disturbed', 'reason': 'run %s was seen sharing the card: its readings are unknown, not unqualified, so no other candidate is chosen in its place and no later step runs' % run['id'], 'run': run['id']}
        return False
    if step['role'] == 'candidate' and memory['memory'] == 'unknown':
        ctx['end'] = {'state': 'stopped_memory_unknown', 'reason': 'candidate %s has no usable memory reading: %d valid, %d failed samples; unknown is not under the line' % (run['id'], memory['valid_samples'], memory['failed_samples']), 'run': run['id']}
        return False
    return True


def do_select(step, ctx):
    """The bound rule, by the tool, with no person: 128 if it qualifies, else 64 if it qualifies, else stop and report.  Never by loss."""
    rows = ctx['candidates']
    selected = next((b for b in PAYLOAD['selection_order'] if (rows.get(str(b)) or {}).get('qualified')), None)
    ctx['selected'] = selected
    emit('selection', selected_batch=selected, order=PAYLOAD['selection_order'], candidates=rows, rule='first qualified in the order; a qualified candidate had no failure, was not seen disturbed, and its observed peak is at most the line; the line is a selection threshold, no hard limit and no promise against a later OOM')
    if selected is None:
        ctx['end'] = {'state': 'no_candidate', 'reason': 'neither candidate qualified; no other candidate is added', 'candidates': rows}
        return False
    ctx['selected_run'] = rows[str(selected)]['run']
    return True


def do_compare(step, ctx):
    left_id = ctx['selected_run'] if step['left'] == SELECTED_RUN else step['left']
    left = ctx['done_runs'][left_id]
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
    report = report_of(output)
    differences = (report or {}).get('differences')
    why = []
    if rc != 0:
        why.append('returned %r' % (rc,))
    if differences is None:
        why.append('no comparison result')
    elif differences:
        why.append('%d differences' % len(differences))
    emit('step_result', id=step['id'], kind='compare', ok=not why, returncode=rc, expected=0, why=why, wait_limit_passed=rc is None, pid=pid, differences=(differences or [])[:50], conclusion=(report or {}).get('conclusion'), left=left_id)
    return not why


def finish(ctx, end):
    """The state the job ended in, in one exclusive file.  Nothing is retried, signalled or cleaned; a reservation left open or held is for a person."""
    row = dict(end, started_runs=ctx['started'], finished_runs=sorted(ctx['done_runs']), gate_counts=ctx['gate_counts'], candidates=ctx['candidates'], selected_batch=ctx.get('selected'), elapsed_s=time.monotonic() - START, time_ns=time.time_ns())
    emit('done', row)
    write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n', 0o444)


def main():
    ctx = {'frozen_sha': JOB['frozen_sha'], 'done_runs': {}, 'configs': {}, 'started': [], 'gate_counts': {}, 'end': None, 'candidates': {}, 'selected': None, 'selected_run': None}
    emit('job_start', pid=os.getpid(), argv=sys.argv, limit_s=PAYLOAD['wait']['limit'], interval_s=PAYLOAD['wait']['interval'], sample_s=PAYLOAD['wait']['sample'], selection_order=PAYLOAD['selection_order'])
    for step in PAYLOAD['steps']:
        if time.monotonic() - START >= PAYLOAD['wait']['limit']:  # the limit counts waiting and runs alike; nothing new starts past it, and a run already going is not cut
            finish(ctx, {'state': 'job_limit_after_partial' if ctx['started'] else 'never_started', 'reason': 'the job limit passed before step %s' % step.get('id', step['kind']), 'run': step.get('id')})
            return
        try:
            ok = {'run': do_run, 'compare': do_compare, 'select': do_select}[step['kind']](step, ctx)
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
ROOT = PAYLOAD['root']
DDIR = PAYLOAD['deploy_dir']
WD = PAYLOAD['write_domain']
RUNS_BY_ID = {r['id']: r for r in PAYLOAD['runs']}

if __name__ == '__main__':
    main()
