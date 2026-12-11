"""CL128 co-run change (ruling 2026-11-10 14:01; see CHANGES.md): the run starts when the bound card has at least PAYLOAD['corun']['min_free_mib']
(16384) MiB free and is in no end state (mps, card_mismatch, query_unknown, compute_mode, own_process, owner_unknown, as before); others on the card
are no reason to wait.  Wherever "idle card" is said below, read that.

CL123 formal job without a ledger (copied from CL99 job_formal.py, de7f8d0d..., and changed; see CHANGES_job_formal_local.md):
one formal run through the rev11 or rev12 entry (the payload's entry_revision), in the entry's local budget mode.  The ledger reads are
gone: before the reservation the job reads the disk the way the entry's local budget will (free - quota >= floor) and after the run once
more; the settlement checked is the entry's LOCAL_SETTLED.  The "numpy state at the seed equals the state before the first shuffle"
check follows D2: data_order_seed == seed keeps it; otherwise the state before the first shuffle must be the state np.random.seed(
data_order_seed) gives, computed here without numpy, and the entry's data_order_seeded event must show it.

CL v0.99 formal job: one formal run through the rev10 entry, train or (separately approved) resume flow, to 100 epochs or to an accepted
controlled stop.  Deployed by remote_formal_start.py, started detached in its own session with stdin /dev/null, its stdout and stderr in
the job directory; no SSH is attached.  The T8 wait-on-the-card and detached structure, unchanged where it can be.

Before anything: the written decisions of the formal application (no defaults here), the control path empty, and for a resume the parent
check of F8(2) (parent config, run record, checkpoint and lineage bound by SHA to the registered parent run; same entry_code_sha256, else
stop).  Only an idle card starts the run (path A).  Nothing is signalled, cleaned or restarted; a state not known never leads to a
second start.  Someone else seen on the card during the run is recorded and placed in epochs; what that means is the written
others_on_card_policy: continue_disclose ends completed with a timing disclosure, mark_disturbed ends stopped_disturbed.  Neither
interrupts the run: this job has no way to, and writes no stop request.

After the run: checks from the run's own files, streamed, for its terminal state: finished (exit 0, 100 epochs) or controlled_stopped
(exit 12).  Exit 11 and every other code are failures.  completed_* approves no evaluation, no resume and no further run."""
import hashlib
import json
import math
import os
import re
import runpy
import selectors
import stat
import struct
import subprocess
import sys
import time

PAYLOAD_PATH, PAYLOAD_SHA256, JOB_PATH, JOB_SHA256 = sys.argv[1:5]  # CL123: no ledger socket, so no socket import and no status request
KIB = 1024
TEXT_CAP = 64 * KIB
CHUNK = 1 << 20
WHITELIST = (('nvidia-smi',),)
GPU_CARDS = ['nvidia-smi', '--query-gpu=index,uuid,pci.bus_id,name,memory.used,memory.total,compute_mode', '--format=csv,noheader,nounits']
GPU_APPS = ['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory,process_name', '--format=csv,noheader,nounits']
GPU_TABLE = ['nvidia-smi']
TABLE_ROW = re.compile(r'^\|\s*(\d+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(\S+)\s+(.*?)\s*(\d+MiB|N/A)\s*\|$')
START_STATES = {'free_enough': 'A'}  # CL128 (co-run ruling 2026-11-10 14:01): the run starts when the bound card has >= PAYLOAD['corun']['min_free_mib'] free
WAIT_STATES = ('free_short_wait',)  # CL128: less than that free; someone else on the card is no longer a reason to wait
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


def card_check(run, run_pid=None, sampler=None):
    """One look at the bound card only; other cards do not count.  The state decides: free_enough (start); free_short_wait (wait); query_unknown, card_mismatch, mps, compute_mode, own_process, owner_unknown (the job ends).
    CL128: free_enough = memory.total - memory.used >= PAYLOAD['corun']['min_free_mib'] (16384), whoever else is on the card; the end states keep their meaning.
    Before the run (run_pid None) any process of this account stops it, as before.  After the run (run_pid set) only this run's leftovers, its process tree, are own_process; another process of the same account counts as anyone else on the card, which others_on_card_policy decides (ruling 2026-11-03 17:58)."""
    target = PAYLOAD['gpu_target']
    raw, card, processes, types, stops, used, free, total = {}, None, [], [], {}, None, None, None
    env = run['env']
    apps, pairs = [], {}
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
        app_lines, pairs = BRIDGE.app_bracket(lambda: gpu_lines(GPU_APPS, raw, 'apps'), card['uuid'])
        apps = SHADOW['app_rows'](app_lines)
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
                    row['uids'] = BRIDGE.owner(pairs.get(int(pid), (None, None)), int(pid))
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
    if run_pid is not None and mine:
        attribution = {row[1]: claim for row, claim in sampler.attribute(apps, pairs)}
        for row in mine:
            claim = attribution.get(row['pid'])
            kind = claim.kind if claim else 'UNKNOWN'
            if kind in ('ENTRY', 'TREE'):
                row['class'] = 'run_leftover'
            elif kind == 'OTHER':
                row['class'] = 'same_account_other'
            else:
                row['class'] = 'UNKNOWN'
                row['attribution_reason'] = claim.reason if claim else 'attribution unavailable'
                row['identity'] = claim.identity if claim else {}
                stops.setdefault('ownership_unknown', []).append('unattributed process %s' % row['pid'])
        mine = [r for r in mine if r['class'] == 'run_leftover']
    for r in processes:
        r.setdefault('class', 'UNKNOWN' if r['uids'] is None else ('own_account' if r in mine else 'other_account'))
    if mine:
        stops.setdefault('own_process', []).append('%d processes of %s on the target card' % (len(mine), 'this run' if run_pid is not None else 'this account'))
    for state in ('query_unknown', 'card_mismatch', 'mps', 'compute_mode', 'own_process', 'owner_unknown', 'ownership_unknown'):
        if state in stops:
            break
    else:
        state = 'free_enough' if free >= PAYLOAD['corun']['min_free_mib'] else 'free_short_wait'  # CL128: in place of idle / occupied_wait / unattributed_wait
    return {'run': run['id'], 'state': state, 'min_free_mib': PAYLOAD['corun']['min_free_mib'], 'others_on_card': len([r for r in processes if r.get('class') in ('other_account', 'same_account_other')]), 'path': START_STATES.get(state), 'stops': stops, 'target': target, 'card': card, 'processes': processes, 'table_rows': types, 'free_mib': free, 'used_mib': used, 'total_mib': total, 'own_uid': own, 'raw': raw,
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


# ---------------------------------------------------------------- the local budget (CL123: in place of the ledger)


def local_budget_problems(run):
    """Right before the entry would reserve: the payload's local budget is the entry's (quota = this run's reservation, a floor), the output
    root does not exist, and the disk the root will be on has free - quota >= floor, the entry's own start rule.  A read only."""
    problems = []
    if not isinstance(LOCAL, dict) or set(LOCAL) != {'quota_bytes', 'free_floor_bytes'} or not all(type(v) is int and v > 0 for v in LOCAL.values()):
        return ['local_budget is not {quota_bytes, free_floor_bytes} as positive ints: %r' % (LOCAL,)]
    if LOCAL['quota_bytes'] != run['reservation']:
        problems.append('local_budget quota %d differs from the run reservation %d' % (LOCAL['quota_bytes'], run['reservation']))
    output = WD + '/' + run['id']
    if present(output):
        problems.append('the output root %s already exists' % output)
    st = os.statvfs(WD)
    free = st.f_bavail * st.f_frsize
    if free - LOCAL['quota_bytes'] < LOCAL['free_floor_bytes']:
        problems.append('free %d - quota %d is below the floor %d' % (free, LOCAL['quota_bytes'], LOCAL['free_floor_bytes']))
    emit('local_budget_read', run=run['id'], problems=problems, free_bytes=free, quota_bytes=LOCAL['quota_bytes'], free_floor_bytes=LOCAL['free_floor_bytes'])
    return problems


def local_after(run):
    """After the run, one reading of the disk: a reading only."""
    try:
        st = os.statvfs(WD)
        emit('local_budget_after', run=run['id'], free_bytes=st.f_bavail * st.f_frsize)
    except OSError as exc:
        emit('local_budget_after', err(exc), run=run['id'])


def numpy_seed_state_sha(seed):
    """sha256 of the numpy state np.random.seed(seed) leaves, as entry_determinism.numpy_state_sha writes it, without numpy: the legacy MT19937
    seeding of a 32-bit integer (init_genrand), position 624, no cached gaussian.  The tests check it against numpy itself."""
    if type(seed) is not int or not 0 <= seed < 2 ** 32:
        raise ValueError('seed must be an int in [0, 2**32)')
    mt = [seed]
    for i in range(1, 624):
        mt.append((1812433253 * (mt[-1] ^ (mt[-1] >> 30)) + i) & 0xFFFFFFFF)
    digest = hashlib.sha256()
    digest.update(repr(('MT19937', 624, 0, (0.0).hex())).encode())
    digest.update(struct.pack('<624I', *mt))
    return digest.hexdigest()


# ---------------------------------------------------------------- the run


def config_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')


def run_config(run, ctx):
    """The deterministic rule: the common fields, then this run's.  Every other field stays as the template has it: test_application and
    the segment fields stay pending, and the formal fields come from the application.  The control path is this run's own, outside the root."""
    frozen = DDIR + '/frozen/'
    values = dict(PAYLOAD['common'])
    values.update(run_identity=run['id'], output_dir=WD + '/' + run['id'], accelerator=run['accelerator'], devices=run['devices'], required_process_env=run['env'], budget_reservation_bytes=run['reservation'], train_batch_size=PAYLOAD['batch'],
                  formal_run_application={'path': frozen + 'formal_application.json', 'sha256': ctx['frozen_sha']['formal_application.json']}, controlled_stop={'control_path': run['control_path']},
                  frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': ctx['frozen_sha']['frozen_h_manifest.jsonl']}, frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': ctx['frozen_sha']['frozen_roots.json']},
                  train_roots=[{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256'], 'train_data_path': r['train_data_path'], 'h5_dir': r['h5_dir'], 'h_count': r['h_count'], 'max_data_num': None, 'starting_frame': 0} for r in ROOTS])
    if run['mode'] == 'resume':
        values.update(PAYLOAD['parent']['config_fields'])
    doc = json.loads(json.dumps(PAYLOAD['template']))
    doc['status'] = 'CL99_FORMAL_RUN_CONFIG'
    doc['notice'] = 'Generated by the approved rule for one formal run: approves nothing beyond its application; a resume needs its own.'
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
    """Every few seconds of a run: this process's used memory on the card, with its CUDA context, and anyone else on it, with the perf_counter time so a sighting can be placed in an epoch afterwards.  A failed query or unreadable row is counted, never read as zero."""

    def __init__(self, run_id, card_uuid):
        self.run_id, self.card_uuid = run_id, card_uuid
        self.valid, self.failed, self.not_listed, self.peak_mib, self.others, self.vm_hwm_kib = 0, 0, 0, None, [], None
        self.others_count = 0
        self.pid = None
        self.anchor = None
        self.entry_cache = []
        self.confirmed_tree = {}
        self.unattributed_count = 0

    def bind_entry(self, pid):
        self.pid = pid
        inner = BRIDGE.inner(pid)
        self.anchor = (pid, inner) if inner is not None else None

    def attribute(self, apps, pairs):
        return BRIDGE.claims(self.anchor, pairs, apps, self.card_uuid, entry_cache=self.entry_cache,
                             confirmed_tree=self.confirmed_tree)

    def read_vm_hwm(self):
        with open('/proc/%d/status' % self.pid, 'rb') as fh:
            for line in fh.read().decode('ascii', 'replace').splitlines():
                if line.startswith('VmHWM:'):
                    return int(line.split()[1])
        return None

    def sample(self, pid):
        self.pid = pid
        row = {'run': self.run_id, 'pid': pid, 'elapsed_s': time.monotonic() - START, 'perf_s': time.perf_counter()}
        try:
            app_lines, pairs = BRIDGE.app_bracket(lambda: gpu_lines(GPU_APPS, {}, 'apps'), self.card_uuid)
            apps = SHADOW['app_rows'](app_lines)
            if any(len(f) != 4 for f in apps):
                raise QueryUnknown('a process row has another form')
        except (QueryUnknown, OSError, RuntimeError, ValueError) as exc:
            self.failed += 1
            emit('gpu_sample', row, state='failed', why=repr(exc)[:300])
            return
        closed = self.attribute(apps, pairs)
        mine = [raw for raw, claim in closed if claim.kind == 'ENTRY']
        others = [raw for raw, claim in closed if claim.kind == 'OTHER']
        leftovers = [raw[1] for raw, claim in closed if claim.kind == 'TREE']
        if leftovers:
            emit('gpu_own_tree', run=self.run_id, pids=leftovers, perf_s=row['perf_s'])
        target_lines = [line for line in app_lines if line.split(',', 1)[0].strip() == self.card_uuid]
        if len(closed) != len(target_lines):
            raise ValueError("raw rows and attributed rows do not align")
        for (_, claim), original_line in zip(closed, target_lines):
            if claim.kind == 'UNKNOWN':
                self.unattributed_count += 1
                emit('gpu_unattributed', row, raw_gpu_row=original_line, identity=claim.identity, reason=claim.reason)
        for uuid, other_pid, memory, name in others:
            uids = sorted(set(pairs[int(other_pid)][0].uids))
            self.others_count += 1
            if len(self.others) < OTHERS_KEPT:
                self.others.append({'pid': other_pid, 'memory_mib': memory, 'name': name, 'uids': uids, 'elapsed_s': row['elapsed_s'], 'perf_s': row['perf_s']})
            emit('gpu_other', run=self.run_id, pid=other_pid, memory_mib=memory, name=name, uids=uids, perf_s=row['perf_s'])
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
                'interval_s': PAYLOAD['wait']['sample'], 'scope': 'nvidia-smi used memory of this process, with its CUDA context, sampled during the run; an observed peak, not an absolute one', 'others_seen': self.others, 'others_seen_count': self.others_count, 'unattributed_sightings': self.unattributed_count,
                'co_run_evidence_incomplete': bool(self.unattributed_count), 'exclusive_use_inferred': False,
                'vm_hwm_kib_last_seen': self.vm_hwm_kib}


def start_wait(step_id, argv, env, limit, sampler=None):
    """One start, stdin /dev/null, output in two exclusive files, its own session.  Waits with a limit; sends nothing, and a process still running is left as it is: the wait running out says nothing about the process having ended."""
    out_path, err_path = DDIR + '/logs/' + step_id + '.stdout', DDIR + '/logs/' + step_id + '.stderr'
    out_fd = os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    t_start = time.perf_counter()
    try:
        with SHADOW['launch_gate'](SHADOW_ROOT):
            emit('step_start', id=step_id, argv=argv, wait_seconds=limit, monotonic_s=time.monotonic(), perf_counter_s=time.perf_counter())
            proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True, env=env)
            if sampler is not None:
                sampler.bind_entry(proc.pid)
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


def jsonl_rows(path):
    """One row at a time: a 100-epoch exposure table is about half a gigabyte and is never held whole."""
    with open(path, 'rb') as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def jsonl_of(run_dir, name):
    return list(jsonl_rows(run_dir + '/' + name))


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


def epochs_of(report):
    """The epochs this run trained: after its origin, up to what it says it completed."""
    first = (PAYLOAD['parent']['checkpoint']['epoch'] if PAYLOAD.get('parent') else 0) + 1
    return first, report.get('completed_epochs')


def step_problems(run_dir, first, last):
    """Every step's loss finite, in order, the steps the bound list gives per epoch, and its one tail batch, epoch after epoch."""
    problems = []
    n, batch = PAYLOAD['samples'], PAYLOAD['batch']
    per_epoch = math.ceil(n / batch)
    tail = n % batch
    want = iter([(e, b) for e in range(first, last + 1) for b in range(per_epoch)])
    count = 0
    for r in jsonl_rows(run_dir + '/step_log_rank0.jsonl'):
        count += 1
        if (r.get('epoch'), r.get('batch_idx')) != next(want, None):
            problems.append('step row %d is epoch %r batch %r, out of order' % (count, r.get('epoch'), r.get('batch_idx')))
            break
        size = tail if (r['batch_idx'] == per_epoch - 1 and tail) else batch
        if r.get('indices_count') != size:
            problems.append('epoch %r batch %r: %r samples, the bound list gives %d' % (r['epoch'], r['batch_idx'], r.get('indices_count'), size))
            break
        try:
            raw = bytes.fromhex(r['loss_hex'])  # the tensor's own bytes; its type sets the width
            value = struct.unpack({4: '<f', 8: '<d'}[len(raw)], raw)[0]
        except (KeyError, ValueError, struct.error) as exc:
            problems.append('epoch %r batch %r: loss not read: %r' % (r.get('epoch'), r.get('batch_idx'), exc))
            break
        if not math.isfinite(value):
            problems.append('epoch %r batch %r: loss is %r' % (r.get('epoch'), r.get('batch_idx'), value))
            break
    if not problems and count != per_epoch * (last - first + 1):
        problems.append('%d step rows, %d epochs of %d steps expected' % (count, last - first + 1, per_epoch))
    return problems


def exposure_problems(run_dir, first, last):
    """Every epoch: every sample exactly once and in the bound order, batch by batch the consecutive positions of the list, 0 to N-1; the global step running on from the origin."""
    n, batch = PAYLOAD['samples'], PAYLOAD['batch']
    per_epoch = math.ceil(n / batch)
    problems, rows, step = [], 0, (first - 1) * per_epoch
    expect = iter([(e, b) for e in range(first, last + 1) for b in range(per_epoch)])
    for r in jsonl_rows(run_dir + '/exposure_rank0.jsonl'):
        want = next(expect, None)
        if want is None or (r.get('epoch'), r.get('batch_idx'), r.get('global_step'), r.get('rank')) != (want[0], want[1], step, 0):
            problems.append('exposure row %d: %r, expected epoch/batch %r at step %d' % (rows, (r.get('epoch'), r.get('batch_idx'), r.get('global_step')), want, step))
            break
        lo = want[1] * batch
        if r.get('indices') != list(range(lo, min(lo + batch, n))):
            problems.append('epoch %d batch %d differs from the bound order' % want)
            break
        rows += 1
        step += 1
    if not problems and rows != per_epoch * (last - first + 1):
        problems.append('%d exposure rows, %d expected' % (rows, per_epoch * (last - first + 1)))
    return problems, {'rows': rows, 'epochs': [first, last], 'samples_exposed': rows and n * (last - first + 1)}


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


def event_problems(run_dir, batch, first, last, terminal):
    """What the entry itself recorded: the loader it really used, the shuffle order bound call by call over the roots, the epochs it finished, the stop it accepted if any."""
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
    order_seed = PAYLOAD['common']['data_order_seed']  # CL123: the check follows D2
    reseeded = by.get('data_order_seeded') or []
    if order_seed == PAYLOAD['common']['seed']:  # the CL99 check, unchanged; the entry reseeds nothing
        if not calls or seeded.get('seed') != PAYLOAD['common']['seed'] or seeded.get('numpy_state_sha256') != trace.get('numpy_state_before_build') or calls[0].get('state_before') != trace.get('numpy_state_before_build'):
            problems.append('numpy randomness was consumed between the seed and the first shuffle')
        if reseeded:
            problems.append('data_order_seed equals seed, yet the entry reseeded numpy: %r' % (reseeded,))
    else:  # the state before the first shuffle is the state np.random.seed(data_order_seed) gives, and the entry says it reseeded exactly once
        want = numpy_seed_state_sha(order_seed)
        if seeded.get('seed') != PAYLOAD['common']['seed'] or len(reseeded) != 1 or reseeded[0].get('data_order_seed') != order_seed or reseeded[0].get('numpy_state_sha256') != want \
                or not calls or trace.get('numpy_state_before_build') != want or calls[0].get('state_before') != want:
            problems.append('the numpy state before the first shuffle is not np.random.seed(%d): %r' % (order_seed, {'reseeded': reseeded, 'before_build': trace.get('numpy_state_before_build'), 'want': want}))
    built = (by.get('dataset_built') or [{}])[0]
    if built.get('samples') != PAYLOAD['samples']:
        problems.append('the dataset has %r samples' % (built.get('samples'),))
    end = (by.get('run_end') or [{}])[0]
    if end.get('completed_epochs') != last or end.get('saved_epochs') != list(range(first, last + 1)) or end.get('terminal_state') != terminal:
        problems.append('the run ended at %r' % (end,))
    accepted = by.get('controlled_stop_accepted') or []
    if (terminal == 'controlled_stopped') != (len(accepted) == 1) or (accepted and accepted[0].get('epoch') != last):
        problems.append('stop requests accepted: %r for terminal state %s' % ([a.get('epoch') for a in accepted], terminal))
    if (by.get('trainer_resolved') or [{}])[0].get('problems') != []:
        problems.append('the trainer differs from the application')
    limits, peaks = by.get('gpu_allocator_limit') or [], by.get('gpu_memory_peak') or []
    if bool(limits) != (PAYLOAD['common']['gpu_allocator_limit_mib'] is not None):
        problems.append('allocator limit rows %r for the bound value %r' % (limits, PAYLOAD['common']['gpu_allocator_limit_mib']))
    if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:
        problems.append('the run events do not show the memory peaks')
    return problems, {'allocator_peaks': peaks, 'manifest_sha256': built.get('manifest_sha256'), 'calls': calls, 'stop_seen': by.get('controlled_stop_seen') or [], 'stop_accepted': accepted}


def lineage_problems(report, manifest_sha, first, last):
    """One run start, one completion line per epoch from the first to the last, each at its last step, chained, each file there with its SHA."""
    rows = [json.loads(x) for x in open(report['lineage'], 'rb').read().splitlines() if x.strip()]
    problems = []
    per_epoch = math.ceil(PAYLOAD['samples'] / PAYLOAD['batch'])
    starts = [r for r in rows if r.get('kind') == 'run_start']
    done = [r for r in rows if r.get('kind') == 'checkpoint_complete']
    origin = PAYLOAD['parent']['checkpoint'] if PAYLOAD.get('parent') else None
    if len(starts) != 1 or starts[0].get('manifest_sha256') != manifest_sha or (starts[0].get('resume_origin') or {}).get('checkpoint_sha256') != (origin or {}).get('sha256'):
        problems.append('the lineage run start differs')
    if [(r.get('epoch'), r.get('global_step')) for r in done] != [(e, e * per_epoch) for e in range(first, last + 1)]:
        problems.append('the completion lines are not one per epoch at its last step: %r' % ([(r.get('epoch'), r.get('global_step')) for r in done][:5],))
        return problems, None, starts[0] if starts else None
    prev = None
    for row in done:
        if (row.get('prev_same_branch') or {}).get('checkpoint_sha256') != prev:
            problems.append('epoch %d is not chained to the one before' % row['epoch'])
        if hash_file(row['checkpoint_path']) != row['checkpoint_sha256']:
            problems.append('epoch %d: the checkpoint differs from its completion line' % row['epoch'])
        prev = row['checkpoint_sha256']
    last_row = done[-1] if done else None
    if last_row and (report.get('last_complete_checkpoint') or {}).get('checkpoint_sha256') != last_row['checkpoint_sha256']:
        problems.append('the report names another last complete checkpoint than the lineage')
    return problems, last_row, starts[0] if starts else None


def budget_problems(report, run, first, last):
    """The budget log's own rows, and the settlement: billing, which is no acceptance of anything inside and, for a stopped run, no training completed."""
    rows = jsonl_of(report['run_dir'], 'budget_log.jsonl')
    problems = []
    if [r for r in rows if r.get('event') in ('after_save', 'post_complete') and r.get('passed') is not True]:
        problems.append('a budget row did not pass')
    posted = sorted({r.get('epoch') for r in rows if r.get('event') == 'post_complete'})
    if posted != list(range(first, last + 1)):
        problems.append('post-completion budget rows for epochs %r' % (posted[:5],))
    used = [r['used_allocated_bytes'] for r in rows if type(r.get('used_allocated_bytes')) is int]
    if used and max(used) > run['reservation']:
        problems.append('used %d over the reservation %d' % (max(used), run['reservation']))
    settlement = report.get('settlement') or {}  # CL123: the entry's local budget settlement in place of the ledger's commit answer
    if settlement.get('mode') != 'local_budget' or settlement.get('state') != 'LOCAL_SETTLED' or settlement.get('quota_bytes') != run['reservation'] \
            or type(settlement.get('used_allocated_bytes')) is not int or settlement['used_allocated_bytes'] > run['reservation']:
        problems.append('settlement is %r' % (report.get('settlement'),))
    return problems, {'used_allocated_bytes_last': used[-1] if used else None, 'settlement': report.get('settlement')}


def end_record_problems(report, terminal, first, last):
    try:
        with open(report['run_dir'] + '/run_end_record.json', 'rb') as fh:
            record = json.loads(fh.read())
    except (OSError, ValueError) as exc:
        return ['no run end record: %r' % (exc,)], None
    problems = []
    if (record.get('terminal_state'), record.get('completed_epochs'), record.get('target_epochs'), record.get('start_epoch')) != (terminal, last, PAYLOAD['target_epochs'], first - 1):
        problems.append('the end record says %r' % ({k: record.get(k) for k in ('terminal_state', 'completed_epochs', 'target_epochs', 'start_epoch')},))
    return problems, record


def measure(report, listing, clock):
    """Timing informs and is no pass condition.  The entry's timing rows carry perf_counter times; on Linux it and this job's perf_counter read the same system-wide clock.  Per epoch: the batch-hook window from its first to its last batch; between epochs: saving, publishing and the stop check."""
    sizes = {os.path.basename(f['path']): f['size'] for f in listing}
    out = {'files': sizes, 'checkpoint_count': len([k for k in sizes if k.endswith('.ckpt')]), 'checkpoint_bytes_total': sum(v for k, v in sizes.items() if k.endswith('.ckpt')), 'tree_bytes': sum(sizes.values()), 'stdout_bytes': clock['stdout_bytes'], 'stderr_bytes': clock['stderr_bytes']}
    windows = {}
    try:
        for r in jsonl_rows(report['run_dir'] + '/timing_rank0.jsonl'):
            start = r['end_s'] - r['batch_s'] - r['before_batch_s']
            w = windows.setdefault(r['epoch'], [start, r['end_s'], 0])
            w[1] = r['end_s']
            w[2] += r['samples']
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return dict(out, timing='not usable', timing_problems=['not read: %r' % (exc,)]), {}
    epochs = {e: {'first_batch_start_s': w[0], 'last_batch_end_s': w[1], 'samples': w[2], 'window_s': w[1] - w[0]} for e, w in sorted(windows.items())}
    walls = sorted(v['window_s'] for v in epochs.values())
    return dict(out, timing='usable' if epochs else 'not usable', epochs_timed=len(epochs), epoch_window_s_median=walls[len(walls) // 2] if walls else None, epoch_window_s_max=walls[-1] if walls else None,
                scope='batch-hook windows; the time between windows is saving, publishing and the stop check'), epochs


def affected_epochs(others, windows):
    """Each sighting of someone else on the card placed in the epoch whose batch window holds its time, or between two epochs; a disclosure about timing, nothing else."""
    placed = {}
    for o in others:
        t = o.get('perf_s')
        hit = [e for e, w in windows.items() if w['first_batch_start_s'] <= t <= w['last_batch_end_s']]
        placed.setdefault(str(hit[0]) if hit else 'between_or_outside_epochs', []).append(o.get('pid'))
    return {k: sorted(set(v)) for k, v in sorted(placed.items())}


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


TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}  # rev10 exit codes; 11 (early return) and every other code are failures


def acceptance(run, report, terminal):
    """Everything the run's own files must show for its terminal state.  Each read that fails is a failed check, never a pass."""
    why, record = [], {}
    run_dir = report['run_dir']
    first, last = epochs_of(report)
    if type(last) is not int or last < first or (terminal == 'finished') != (last == PAYLOAD['target_epochs']):
        return ['the report says %r completed epochs for %s' % (last, terminal)], {}, None, None
    for name, fn in (('environment', lambda: ([p for p in [environment_problem(report)] if p], None)),
                     ('steps', lambda: (step_problems(run_dir, first, last), None)),
                     ('exposure', lambda: exposure_problems(run_dir, first, last)),
                     ('identity', lambda: identity_problems(run_dir)),
                     ('events', lambda: event_problems(run_dir, PAYLOAD['batch'], first, last, terminal)),
                     ('budget', lambda: budget_problems(report, run, first, last)),
                     ('end_record', lambda: end_record_problems(report, terminal, first, last))):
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
        problems, row, start = lineage_problems(report, built, first, last)
    except (OSError, TypeError, KeyError, ValueError, AttributeError) as exc:
        problems, row, start = ['not read: %r' % (exc,)], None, None
    why.extend('lineage: %s' % p for p in problems)
    record['lineage'] = {'problems': problems, 'last_checkpoint': row}
    return why, record, row, start


# ---------------------------------------------------------------- before the run: decisions and, for a resume, the parent (F8(2))


DECISIONS = ('others_on_card_policy', 'run_wait_s', 'load_num_workers', 'gpu_allocator_limit_mib', 'formal_stage_cap_bytes', 'memory_constraint_f8_3')
OTHERS_POLICIES = ('continue_disclose', 'mark_disturbed')


def decision_problems():
    """The values the formal application writes; none has a default here.  gpu_allocator_limit_mib and memory_constraint_f8_3 may be null, but only as a written decision."""
    d = PAYLOAD.get('decisions') or {}
    problems = ['decision %s is not written' % k for k in DECISIONS if k not in d]
    if d.get('others_on_card_policy') not in OTHERS_POLICIES:
        problems.append('others_on_card_policy must be one of %s' % (OTHERS_POLICIES,))
    if type(d.get('run_wait_s')) is not int or d.get('run_wait_s', 0) <= 0:
        problems.append('run_wait_s must be a positive int')
    if d.get('load_num_workers') != PAYLOAD['common'].get('load_num_workers') or 'gpu_allocator_limit_mib' not in d or d['gpu_allocator_limit_mib'] != PAYLOAD['common'].get('gpu_allocator_limit_mib') or d.get('formal_stage_cap_bytes') != PAYLOAD['common'].get('formal_stage_cap_bytes'):
        problems.append('the config fields differ from the written decisions')
    # CL123: no ledger stage cap to compare with (CL117 REPORT section 8 item 5: the cap is a file-consistency check only).  In its place the
    # entry revision and the rulings this job is bound to.
    revision = PAYLOAD.get('entry_revision')
    fields = (PAYLOAD.get('template') or {}).get('fields') or {}
    if revision not in ('rev11', 'rev12'):
        problems.append('entry_revision must be rev11 or rev12, found %r' % (revision,))
    elif revision == 'rev12' and ('cpu_numerics_env' not in fields or 'cpu_numerics_env' not in PAYLOAD['common']):
        problems.append('a rev12 payload writes cpu_numerics_env (null or a map)')
    elif revision == 'rev11' and ('cpu_numerics_env' in fields or PAYLOAD['common'].get('cpu_numerics_env') is not None):
        problems.append('rev11 has no cpu_numerics_env: fixing the CPU numerics needs rev12')
    if type(PAYLOAD['common'].get('data_order_seed')) is not int:
        problems.append('data_order_seed (D2) is not written')
    if PAYLOAD['common'].get('ledger_endpoint') is not None or PAYLOAD.get('ledger') is not None:
        problems.append('a ledger is named: this job runs only in the local budget mode')
    return problems


def parent_problems(current_entry_sha):
    """F8(2), before the card, the config and the reservation: the parent config is bound by the registered parent run, checkpoint and lineage, by SHA, and its entry_code_sha256 is the current one.  Anything missing stops; a cross-entry resume needs its own approval."""
    parent = PAYLOAD.get('parent')
    if not parent:
        return ['a resume names no registered parent']
    problems = []
    for key in ('root_id', 'output_dir', 'lineage_sha256', 'config', 'run_record', 'checkpoint', 'config_fields'):
        if not parent.get(key):
            problems.append('parent %s is missing' % key)
    if problems:
        return problems
    lineage_path = os.path.join(parent['output_dir'], 'RUN_LINEAGE.jsonl')
    for path, want in ((lineage_path, parent['lineage_sha256']), (parent['config']['path'], parent['config']['sha256']), (parent['run_record']['path'], parent['run_record']['sha256']), (parent['checkpoint']['path'], parent['checkpoint']['sha256'])):
        try:
            check_components(path)
            got = hash_file(path)
        except (OSError, Refused) as exc:
            problems.append('%s: not read: %r' % (path, exc))
            continue
        if got != want:
            problems.append('%s: SHA %s, registered %s' % (path, got, want))
    if problems:
        return problems
    rows = [json.loads(x) for x in open(lineage_path, 'rb').read().splitlines() if x.strip()]
    ck = parent['checkpoint']
    done = [r for r in rows if r.get('kind') == 'checkpoint_complete' and r.get('checkpoint_sha256') == ck['sha256']]
    if len(done) != 1 or (done[0].get('checkpoint_path'), done[0].get('epoch'), done[0].get('run_id'), done[0].get('root_id')) != (ck['path'], ck['epoch'], ck['run_id'], parent['root_id']):
        problems.append('the parent checkpoint is not once in the registered lineage with this path, epoch, run and root')
    starts = [r for r in rows if r.get('kind') == 'run_start' and r.get('run_id') == ck['run_id']]
    with open(parent['run_record']['path'], 'rb') as fh:
        run_record = json.loads(fh.read())
    with open(parent['config']['path'], 'rb') as fh:
        config = json.loads(fh.read())
    if run_record.get('config_file_sha256') != parent['config']['sha256']:
        problems.append('the parent run record was made with another config')
    if run_record.get('run_identity') != parent['root_id'] or os.path.dirname(parent['run_record']['path']) != os.path.join(parent['output_dir'], 'runs', ck['run_id']):
        problems.append('the parent run record is not the record of that run')
    if len(starts) != 1 or starts[0].get('binding_config_sha256') != run_record.get('binding_config_sha256'):
        problems.append('the parent lineage start and its run record bind different configs')
    parent_entry = ((config.get('fields') or {}).get('entry_code_sha256') or {}).get('value')
    if parent_entry != current_entry_sha or (run_record.get('values') or {}).get('entry_code_sha256') != current_entry_sha:
        problems.append('the parent ran other entry code: a cross-entry resume needs its own approval')
    roots = parent['config_fields'].get('parent_roots') or []
    if [(r.get('root_id'), r.get('path'), r.get('lineage_sha256')) for r in roots] != [(parent['root_id'], parent['output_dir'], parent['lineage_sha256'])]:
        problems.append('the resume config binds another parent root than the registered one')
    return problems


def present(path):
    """Anything at the path, a link included, without following it."""
    try:
        os.lstat(path)
        return True
    except FileNotFoundError:
        return False


def do_run(step, ctx):
    run = RUNS_BY_ID[step['id']]
    problems = decision_problems()
    if run['mode'] == 'resume':
        problems += parent_problems(PAYLOAD['common']['entry_code_sha256'])
    if present(run['control_path']):
        problems.append('a stop request is already at %s' % run['control_path'])
    if problems:  # before the card, the config, the reservation and the root
        ctx['end'] = {'state': 'stopped_precheck', 'reason': '; '.join(problems)[:1500], 'run': run['id']}
        emit('step_result', id=step['id'], kind='run', ok=False, returncode=None, why=problems, not_started=True)
        return False
    check = wait_for_card(run, ctx)  # path A only: CL128 free_enough (>= min_free_mib free on the bound card)
    if check is None:
        emit('step_result', id=step['id'], kind='run', ok=False, returncode=None, why=[ctx['end']['reason']], wait_limit_passed=False, not_started=True, gpu_state=ctx['end']['reason'])
        return False
    try:
        problems = local_budget_problems(run)  # CL123: in place of the ledger read
    except Exception as exc:
        problems = ['the disk was not read: %r' % (exc,)]
    if problems:
        ctx['end'] = {'state': 'stopped_local_budget', 'reason': '; '.join(problems)[:1500], 'run': run['id']}
        emit('step_result', id=step['id'], kind='run', ok=False, returncode=None, why=problems, wait_limit_passed=False, not_started=True, gpu_state=check['state'], path=check['path'])
        return False
    doc = run_config(run, ctx)
    data = config_bytes(doc)
    path = DDIR + '/configs/' + run['id'] + '.json'
    config_sha = write_read_back(path, data)
    env = {k: v for k, v in os.environ.items() if k not in run['env']}  # as T8: the launcher sets the bound process environment itself
    env = {k: v for k, v in env.items() if k not in CPU_NUMERICS_KEYS}  # CL123: never inherited; with rev12 and a map the launcher writes them
    ctx['started'].append(run['id'])
    sampler = Sampler(run['id'], check['card']['uuid'])
    argv = [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', run['mode'], '--config', path, '--config-sha256', config_sha] + list(run.get('resume_args') or [])
    pid, rc, output, clock = start_wait(run['id'], argv, env, PAYLOAD['decisions']['run_wait_s'], sampler)
    report = report_of(output)
    terminal = TERMINAL_BY_RC.get(rc)
    why = []
    if rc is None:
        why.append('the run wait limit passed; the process is left as it is and may still be running; no second start')
    elif terminal is None:
        why.append('returned %r: a failure (11 is an early return without an effective stop request)' % (rc,))
    elif report is None or report.get('status') != terminal:
        why.append('returned %r with report status %r' % (rc, (report or {}).get('status')))
    record, last_row, start = None, None, None
    if terminal and report and report.get('status') == terminal:
        more, record, last_row, start = acceptance(run, report, terminal)
        why.extend(more)
    output_dir = WD + '/' + run['id']
    listing = list_root(output_dir) if os.path.isdir(output_dir) else []
    time.sleep(PAYLOAD['wait']['sample'])  # a run that has just ended may still be listed for a moment
    after = card_check(run, run_pid=pid, sampler=sampler)
    emit('gpu_gate_after', after)
    memory = sampler.record()
    measured, windows = measure(report, listing, clock) if report and report.get('run_dir') else (None, {})
    disturbed = bool(sampler.others_count) or bool(after['others_on_card'] and not after['stops'])  # CL128: same meaning as 'occupied_wait' before (others listed, no end state)
    affected = affected_epochs(sampler.others, windows) if disturbed else {}
    err_text = None
    if rc not in (0, 12):
        EXTRA_READ.add(DDIR + '/logs/' + run['id'] + '.stderr')
        err_text, _meta = bounded_read(DDIR + '/logs/' + run['id'] + '.stderr', CAPS['run_output'])
    oom = rc not in (0, 12, None) and (seen_oom(output) or seen_oom(err_text))
    local_after(run)  # CL123: in place of ledger_after
    policy = PAYLOAD['decisions']['others_on_card_policy']
    emit('step_result', {'id': step['id'], 'kind': 'run', 'ok': not why, 'returncode': rc, 'terminal_state': terminal, 'why': why, 'wait_limit_passed': rc is None, 'pid': pid, 'config_sha256': config_sha, 'path': check['path'], 'gpu_state': check['state'], 'batch': PAYLOAD['batch'],
                         'acceptance': record, 'report_status': (report or {}).get('status'), 'completed_epochs': (report or {}).get('completed_epochs'), 'last_complete_checkpoint': (report or {}).get('last_complete_checkpoint'),
                         'memory': memory, 'unattributed_sightings': sampler.unattributed_count, 'disturbed': disturbed, 'affected_epochs': affected, 'others_policy': policy, 'oom': oom, 'measured': measured, 'clock': clock, 'card_total_mib': check.get('total_mib')})
    ctx['result'] = {'terminal_state': terminal, 'completed_epochs': (report or {}).get('completed_epochs'), 'last_complete_checkpoint': (report or {}).get('last_complete_checkpoint'), 'disturbed': disturbed, 'affected_epochs': affected, 'others_policy': policy, 'unattributed_sightings': sampler.unattributed_count}
    if why:
        ctx['end'] = {'state': 'run_wait_limit_passed' if rc is None else 'stopped_oom' if oom else 'run_failed' if terminal is None else 'stopped_step', 'reason': 'step %s: %s' % (step['id'], '; '.join(why)[:1200]), 'run': run['id']}
        return False
    if after['stops']:
        ctx['end'] = {'state': 'stopped_card', 'reason': after['state'], 'run': run['id'], 'stops': after['stops']}
        return False
    if disturbed and policy == 'mark_disturbed':
        ctx['end'] = {'state': 'stopped_disturbed', 'reason': 'run %s was seen sharing the card; by the written policy its readings are marked unknown; the run itself was not interrupted and its records stay' % run['id'], 'run': run['id']}
        return False
    return True


def start_gpu_record():
    """CL128: the start script's record of the card it picked and of both cards at start (job/start_gpu.txt), read once and only shown; it decides nothing."""
    path = DDIR + '/job/start_gpu.txt'
    EXTRA_READ.add(path)
    try:
        data, meta = bounded_read(path, CAPS['other'])
        return data.decode('utf-8', 'replace') if data is not None else 'not read whole: %r' % (meta,)
    except Exception as exc:
        return 'not read: %r' % (exc,)


def finish(ctx, end):
    """The state the job ended in, in one exclusive file.  Nothing is retried, signalled or cleaned; a reservation left open or held is for a person."""
    row = dict(end, result=ctx.get('result'), started_runs=ctx['started'], gate_counts=ctx['gate_counts'], elapsed_s=time.monotonic() - START, time_ns=time.time_ns())
    emit('done', row)
    write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n', 0o444)


def main():
    ctx = {'frozen_sha': JOB['frozen_sha'], 'configs': {}, 'started': [], 'gate_counts': {}, 'end': None, 'result': None}
    emit('job_start', pid=os.getpid(), argv=sys.argv, limit_s=PAYLOAD['wait']['limit'], interval_s=PAYLOAD['wait']['interval'], sample_s=PAYLOAD['wait']['sample'], samples=PAYLOAD['samples'], batch=PAYLOAD['batch'], roots=len(ROOTS), decisions=PAYLOAD.get('decisions'),
         corun=PAYLOAD['corun'], start_gpu=start_gpu_record())  # CL128: the threshold and the start script's record of both cards
    step = PAYLOAD['steps'][0]
    try:
        ok = do_run(step, ctx)
    except Exception as exc:
        emit('step_result', err(exc), id=step['id'], kind='run', ok=False, why=[repr(exc)[:1500]], returncode=None)
        ok = False
    if not ok:
        finish(ctx, ctx['end'] or {'state': 'stopped_step', 'reason': 'step %s did not give an accepted result' % step['id'], 'run': step['id']})
        return
    state = 'completed_' + ctx['result']['terminal_state']
    finish(ctx, {'state': state, 'reason': 'the run ended %s and its records pass the checks; this approves no evaluation, no resume and no further run' % ctx['result']['terminal_state']})


START = time.monotonic()
PAYLOAD = read_bound(PAYLOAD_PATH, PAYLOAD_SHA256)
JOB = read_bound(JOB_PATH, JOB_SHA256)
CAPS = PAYLOAD['caps']
LOCAL = PAYLOAD['common'].get('local_budget')  # CL123: in place of LEDGER = PAYLOAD['ledger']
CPU_NUMERICS_KEYS = ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')  # CL123: the two names rev12's cpu_numerics_env governs
ROOTS = PAYLOAD['roots']
DDIR = PAYLOAD['deploy_dir']
WD = PAYLOAD['write_domain']
RUNS_BY_ID = {r['id']: r for r in PAYLOAD['runs']}
OTHERS_KEPT = 200

if __name__ == '__main__':
    SHADOW_ROOT = os.environ['CL417_SHADOW_ROOT']
    SHADOW = runpy.run_path(os.path.join(SHADOW_ROOT, 'control', 'shadow_proc.py'))
    BRIDGE = SHADOW['Bridge'](SHADOW_ROOT)
    main()
