"""CL v0.98 WK job: load_num_workers 0, 2, 4 and 8 on the 0007 root through the rev9 entry unchanged, the only variable being load_num_workers.  Deployed by remote_wk_start.py, started detached in its own session with stdin /dev/null, its stdout and stderr in the job directory; no SSH is attached.

Only an idle card starts a run (path A); anyone else on it goes back to waiting.
B1: eight one-epoch segments over the bound window of 8,192 positions, 64 steps each, workers 0, 2, 4, 8 and back 8, 4, 2, 0; the first 8 steps warm up, the last 56 are timed.
B2a: one CPU pass per tier over T7's 805 positions by wk_cpu.py, every leaf of every batch against tier 0; any difference ends the job.
Selection, by the tool and without a person: the tiers left after the rules, then the fewest workers at 90 % of the best throughput; it never reads a loss.
B2b: tier 0 and the chosen tier for two epochs on T7's 805 positions, sample identity and order compared; the chosen run is the baseline.  B3: rep for 2 epochs, part for 1, rest resumed from part to epoch 2, compared with the baseline as in T7.
A B1 segment that fails, is seen disturbed, has no whole timing record or no memory reading takes its tier out; anything that leaves a process or the card unknown ends the job, as does any failure after B1.  Nothing is retried, signalled, cleaned or switched; what is done and billed stays.
Readings are observed: every few seconds, the card for this run and anyone else, and PSS and RSS of every process of the run's tree read at the same moment and summed.  They say nothing about the moments between samples."""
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
from fractions import Fraction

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
    """The check as often as the interval allows, up to the job limit counted from the job's start.  Returns the check that lets the run start, or None with ctx['end'] set."""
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


def ledger_after(run):
    """After a run, one reading of what is billed.  A reading only; if it fails that is written down."""
    try:
        status = read_status()
    except Exception as exc:
        emit('ledger_after', err(exc), run=run['id'])
        return
    rows = [r for r in status.get('reservations') or [] if r.get('task_id') == '%s:%s' % (LEDGER['stage'], run['id'])]
    emit('ledger_after', run=run['id'], stage=(status.get('stages') or {}).get(LEDGER['stage']), reservation=rows, current_free_bytes=status.get('current_free_bytes'))


# ---------------------------------------------------------------- host memory


def read_to_end(path, cap):
    """A /proc file reports size 0 whatever it holds (the cause of the WK stop of 11-04 07:06): read to its end or one byte past the cap, never trusting the size.  More than the cap is no content."""
    guard(path)
    with open(path, 'rb') as fh:
        data = fh.read(cap + 1)
    return None if len(data) > cap else data


def meminfo():
    """MemTotal and MemAvailable in KiB, read here and now: M is half the smaller one (prompt B3, ruling 09:01 point 2)."""
    path = PAYLOAD['meminfo_path']
    EXTRA_READ.add(path)
    data = read_to_end(path, TEXT_CAP)
    if data is None:
        raise Refused('meminfo is longer than %d bytes' % TEXT_CAP)
    found = {}
    for line in data.decode('ascii', 'replace').splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[0] in ('MemTotal:', 'MemAvailable:') and parts[2] == 'kB':
            found[parts[0][:-1]] = int(parts[1])
    if set(found) != {'MemTotal', 'MemAvailable'}:
        raise Refused('meminfo lacks MemTotal or MemAvailable in kB')
    return {'mem_total_kib': found['MemTotal'], 'mem_available_kib': found['MemAvailable'], 'm_twice_kib': min(found['MemTotal'], found['MemAvailable']), 'm_kib': str(Fraction(min(found['MemTotal'], found['MemAvailable']), 2)),
            'rule': 'M = min(MemTotal x 50 %, MemAvailable x 50 %); over M is 2 x peak > min(MemTotal, MemAvailable), in whole KiB', 'scope': 'a selection budget, no hard limit; nothing is killed for it'}


def proc_stat_ppid(pid):
    with open('%s/%d/stat' % (PAYLOAD['host_proc'], pid), 'rb') as fh:
        return int(fh.read(TEXT_CAP).decode('ascii', 'replace').rsplit(')', 1)[1].split()[1])


def proc_tree(root):
    """The process and everything under it, from the parent field of each stat file, all read at this moment.  A process gone while being read is not in the tree."""
    children = {}
    for name in os.listdir(PAYLOAD['host_proc']):
        if name.isdigit():
            try:
                children.setdefault(proc_stat_ppid(int(name)), []).append(int(name))
            except (OSError, ValueError, IndexError):
                continue
    tree, todo = set(), [root]
    while todo:
        pid = todo.pop()
        if pid not in tree:
            tree.add(pid)
            todo.extend(children.get(pid, []))
    return sorted(tree)


def proc_kib(pid, path, name):
    with open('%s/%d/%s' % (PAYLOAD['host_proc'], pid, path), 'rb') as fh:
        for line in fh.read(1 << 20).decode('ascii', 'replace').splitlines():
            parts = line.split()
            if len(parts) == 3 and parts[0] == name + ':' and parts[2] == 'kB':
                return int(parts[1])
    return None


def tree_memory(root):
    """PSS and RSS of each process of the tree, one after the other at one moment, then summed.  A process gone between the listing and its reading makes the sample incomplete; a zombie holds nothing."""
    rows, complete = [], True
    for pid in proc_tree(root):
        row = {'pid': pid, 'pss_kib': None, 'rss_kib': None}
        try:
            row['pss_kib'] = proc_kib(pid, 'smaps_rollup', 'Pss')
        except (OSError, ValueError):
            pass
        try:
            row['rss_kib'] = proc_kib(pid, 'status', 'VmRSS')
            if row['rss_kib'] is None and proc_kib_state(pid) == 'Z':
                row['rss_kib'], row['pss_kib'], row['zombie'] = 0, 0, True
        except (OSError, ValueError):
            pass
        if row['rss_kib'] is None:
            complete = False
        rows.append(row)
    pss_ok = complete and all(r['pss_kib'] is not None for r in rows)
    return {'processes': rows, 'complete': complete, 'pss_sum_kib': sum(r['pss_kib'] for r in rows) if pss_ok else None, 'rss_sum_kib': sum(r['rss_kib'] for r in rows) if complete else None}


def proc_kib_state(pid):
    with open('%s/%d/status' % (PAYLOAD['host_proc'], pid), 'rb') as fh:
        for line in fh.read(1 << 20).decode('ascii', 'replace').splitlines():
            if line.startswith('State:'):
                return line.split()[1]
    return None


# ---------------------------------------------------------------- the runs


def config_bytes(doc):
    return (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')


def workers_of(item, ctx):
    return ctx['selected'] if item['workers'] == 'selected' else item['workers']


def run_config(run, ctx, step):
    """The T7 rule, written out in the application: the common fields, then this run's; the only new per-run values are load_num_workers and which bound list it reads.  Every other field stays as the template has it."""
    output = WD + '/' + run['id']
    frozen = DDIR + '/frozen/'
    values = dict(PAYLOAD['common'])
    indices = PAYLOAD['indices'][run['indices']]
    values.update(run_identity=run['id'], output_dir=output, accelerator=run['accelerator'], devices=run['devices'], required_process_env=run['env'], budget_reservation_bytes=run['reservation'], train_batch_size=PAYLOAD['batch'], load_num_workers=workers_of(run, ctx),
                  test_application={'path': frozen + 'test_application.json', 'sha256': ctx['frozen_sha']['test_application.json']}, frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': ctx['frozen_sha']['frozen_h_manifest.jsonl']}, frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': ctx['frozen_sha']['frozen_roots.json']},
                  train_roots=[{'root_id': ROOT['root_id'], 'artifact_sha256': ROOT['artifact_sha256'], 'train_data_path': ROOT['train_data_path'], 'h5_dir': ROOT['h5_dir'], 'h_count': ROOT['h_count'], 'max_data_num': None, 'starting_frame': 0}],
                  segment={'max_epochs': run['epochs'], 'sample_indices_file': {'path': frozen + indices['name'], 'sha256': ctx['frozen_sha'][indices['name']]}, 'compare_checkpoint_epochs': [run['epochs']]})
    if step.get('parent'):
        parent = ctx['done_runs'][step['parent']]
        values.update(parent_roots=[{'root_id': step['parent'], 'path': parent['output_dir'], 'lineage_sha256': hash_file(parent['lineage'])}], verification_roots=[], approved_verification_rule_version=PAYLOAD['rule_version'])
    doc = json.loads(json.dumps(PAYLOAD['template']))
    doc['status'] = 'WK_SERVER_TEST_CONFIG'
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


def resume_args(step, ctx):
    origin = origin_row(ctx['done_runs'][step['parent']], step['epoch'])
    return ['--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'], '--resume-run-id', origin['run_id'], '--resume-root-id', step['parent']]


class Sampler:
    """Every few seconds of a run: this process's used memory on the card, with its context, anyone outside the run's process tree on it, and PSS and RSS of the whole tree.  A failed query or unreadable row is counted, never read as zero."""

    def __init__(self, run_id, card_uuid):
        self.run_id, self.card_uuid = run_id, card_uuid
        self.valid, self.failed, self.not_listed, self.peak_mib, self.others, self.vm_hwm_kib = 0, 0, 0, None, [], None
        self.own_children_on_card = []
        self.host = {'samples': 0, 'complete': 0, 'incomplete': 0, 'pss_samples': 0, 'rss_substitute_samples': 0, 'peak_kib': None, 'peak_basis': None, 'peak_pss_sum_kib': None, 'peak_rss_sum_kib': None, 'max_processes': 0}
        self.pid = None

    def read_vm_hwm(self):
        with open('%s/%d/status' % (PAYLOAD['host_proc'], self.pid), 'rb') as fh:
            for line in fh.read().decode('ascii', 'replace').splitlines():
                if line.startswith('VmHWM:'):
                    return int(line.split()[1])
        return None

    def sample_host(self, pid):
        """The rule of the ruling: one sum per moment, PSS where every process gave one, RSS in its place otherwise and marked so; never a sum of separate peaks."""
        try:
            tree = tree_memory(pid)
        except (OSError, ValueError) as exc:
            tree = {'processes': [], 'complete': False, 'pss_sum_kib': None, 'rss_sum_kib': None, 'error': repr(exc)[:300]}
        h = self.host
        h['samples'] += 1
        h['max_processes'] = max(h['max_processes'], len(tree['processes']))
        if not tree['complete']:
            h['incomplete'] += 1
            return tree
        h['complete'] += 1
        value, basis = (tree['pss_sum_kib'], 'pss') if tree['pss_sum_kib'] is not None else (tree['rss_sum_kib'], 'rss_substitute')
        h['pss_samples' if basis == 'pss' else 'rss_substitute_samples'] += 1
        if h['peak_kib'] is None or value > h['peak_kib']:
            h['peak_kib'], h['peak_basis'] = value, basis
        for key, got in (('peak_pss_sum_kib', tree['pss_sum_kib']), ('peak_rss_sum_kib', tree['rss_sum_kib'])):
            if got is not None and (h[key] is None or got > h[key]):
                h[key] = got
        return tree

    def sample(self, pid):
        self.pid = pid
        row = {'run': self.run_id, 'pid': pid, 'elapsed_s': time.monotonic() - START}
        tree = self.sample_host(pid)
        mem = {'tree_pids': [p['pid'] for p in tree['processes']], 'pss_sum_kib': tree['pss_sum_kib'], 'rss_sum_kib': tree['rss_sum_kib'], 'tree_complete': tree['complete'], 'tree': tree['processes']}
        try:
            apps = [[f.strip() for f in x.split(',', 3)] for x in gpu_lines(GPU_APPS, {}, 'apps') if x.strip()]
            if any(len(f) != 4 for f in apps):
                raise QueryUnknown('a process row has another form')
        except (QueryUnknown, OSError, RuntimeError, ValueError) as exc:
            self.failed += 1
            emit('gpu_sample', dict(row, **mem), state='failed', why=repr(exc)[:300])
            return
        ours = {str(p) for p in mem['tree_pids']} | {str(pid)}
        mine = [f for f in apps if f[0] == self.card_uuid and f[1] == str(pid)]
        others = [f for f in apps if f[0] == self.card_uuid and f[1] not in ours]
        children = [f for f in apps if f[0] == self.card_uuid and f[1] in ours and f[1] != str(pid)]
        for uuid, other_pid, memory, name in others:
            try:
                uids = gpu_owner(int(other_pid), PAYLOAD['gpu_target'])
            except (OSError, ValueError) as exc:
                uids = repr(exc)[:200]
            self.others.append({'pid': other_pid, 'memory_mib': memory, 'name': name, 'uids': uids, 'elapsed_s': row['elapsed_s']})
        self.own_children_on_card.extend({'pid': f[1], 'memory_mib': f[2], 'elapsed_s': row['elapsed_s']} for f in children)
        memory = None
        if not mine:
            self.not_listed += 1
        else:
            try:
                memory = int(mine[0][2])
            except ValueError:
                self.failed += 1
                emit('gpu_sample', dict(row, **mem), state='failed', why='used memory is %r' % mine[0][2], others=[f[1] for f in others])
                return
            self.valid += 1
            self.peak_mib = memory if self.peak_mib is None else max(self.peak_mib, memory)
        try:
            self.vm_hwm_kib = self.read_vm_hwm() or self.vm_hwm_kib
        except (OSError, ValueError):
            pass
        emit('gpu_sample', dict(row, **mem), state='read', used_mib=memory, others=[f[1] for f in others], own_children=[f[1] for f in children], vm_hwm_kib=self.vm_hwm_kib)

    def record(self):
        known = self.valid > 0 and self.failed == 0
        host = dict(self.host, memory='known' if self.host['complete'] > 0 else 'unknown', interval_s=PAYLOAD['wait']['sample'], scope='PSS (else RSS, marked) of the run process and every process under it, read at one moment and summed; the observed peak of those sums, not an absolute one')
        return {'memory': 'known' if known else 'unknown', 'observed_peak_mib': self.peak_mib if known else None, 'peak_of_valid_samples_mib': self.peak_mib, 'valid_samples': self.valid, 'failed_samples': self.failed, 'not_listed_samples': self.not_listed,
                'interval_s': PAYLOAD['wait']['sample'], 'scope': 'nvidia-smi used memory of this process, with its context, sampled during the run; an observed peak, not an absolute one', 'others_seen': self.others[:20], 'others_seen_count': len(self.others), 'own_children_on_card': self.own_children_on_card[:20],
                'vm_hwm_kib_last_seen': self.vm_hwm_kib, 'host': host}


def start_wait(step_id, argv, env, limit, sampler=None):
    """One start, stdin /dev/null, output in two exclusive files, its own session.  Waits with a limit; sends nothing, and a process still running is left as it is: the wait running out says nothing about the process having ended."""
    out_path, err_path = DDIR + '/logs/' + step_id + '.stdout', DDIR + '/logs/' + step_id + '.stderr'
    emit('step_start', id=step_id, argv=argv, wait_seconds=limit, monotonic_s=time.monotonic(), perf_counter_s=time.perf_counter())
    out_fd = os.open(out_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(err_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=DDIR, start_new_session=True, close_fds=True, env=env)
    finally:
        os.close(out_fd)
        os.close(err_fd)
    t_start = time.perf_counter()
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


def event_problems(report, workers):
    """What the entry itself recorded: the loader with this run's workers, the dataset manifest T7 built from this root, the allocator peaks and no allocator limit."""
    try:
        events = jsonl_of(report['run_dir'], 'run_events.jsonl')
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return None, ['the run events were not read: %r' % (exc,)]
    by = {}
    for e in events:
        by.setdefault(e.get('kind'), []).append(e)
    problems = []
    sampler = (by.get('sampler_record') or [{}])[0]
    if not str(sampler.get('sampler_class')).endswith('SequentialSampler') or sampler.get('batch_size') != PAYLOAD['batch'] or sampler.get('loader_drop_last') is not False or sampler.get('num_workers') != workers or sampler.get('persistent_workers') is not False:
        problems.append('the loader was not the bound one: %r' % (sampler,))
    built = (by.get('dataset_built') or [{}])[0]
    if built.get('manifest_sha256') != PAYLOAD['manifest_sha256'] or built.get('samples') != ROOT['h_count']:
        problems.append('the dataset is not the one T7 built: %r' % (built,))
    limits, peaks = by.get('gpu_allocator_limit') or [], by.get('gpu_memory_peak') or []
    if limits:
        problems.append('the run events show an allocator limit; WK has none')
    if len(peaks) != 1 or type(peaks[0].get('max_memory_allocated')) is not int or type(peaks[0].get('max_memory_reserved')) is not int:
        problems.append('the run events do not show the memory peaks')
    return {'sampler': sampler, 'peaks': peaks, 'manifest_sha256': built.get('manifest_sha256')}, problems


def run_checks(run, step, report):
    """Numbers, shape and order of a finished run, from its own step log and exposure rows: every loss finite, the steps each epoch of its list must have, in order, every batch's size, and exactly the list's positions in the list's order."""
    problems = []
    try:
        rows = jsonl_of(report['run_dir'], 'step_log_rank0.jsonl')
        expo = jsonl_of(report['run_dir'], 'exposure_rank0.jsonl')
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return ['the step log or the exposure rows were not read: %r' % (exc,)]
    order = PAYLOAD['indices'][run['indices']]['values']
    n, batch = len(order), PAYLOAD['batch']
    per_epoch = math.ceil(n / batch)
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
    want_counts = [batch] * (per_epoch - 1) + [n % batch or batch]
    if [(r.get('epoch'), r.get('batch_idx')) for r in expo] != wanted:
        problems.append('exposure rows: not the steps of epochs %d to %d' % (first, run['epochs']))
    for e in range(first, run['epochs'] + 1):
        if [r.get('indices_count') for r in rows if r.get('epoch') == e] != want_counts:
            problems.append('epoch %d batch sizes differ from the bound list' % e)
            break
        seen = [i for r in expo if r.get('epoch') == e for i in (r.get('indices') or [])]
        if seen != order:
            where = next((p for p, (a, b) in enumerate(zip(seen, order)) if a != b), min(len(seen), n))
            problems.append('epoch %d: the exposure differs from the bound list first at position %d' % (e, where))
            break
    return problems


def window_timing(report, clock):
    """B1 throughput: the timing rows of the one epoch, one for one with the step log, every time finite and at least 0, the ends in order, the clocks in line with this job's.  The first warm-up steps are left out; the timed window runs from the start of the first timed step to the end of the last."""
    out = {'warmup_steps': PAYLOAD['window']['warmup'], 'scope': 'the batch-hook window of the entry\'s own clock; time before a batch is what passes between batch hooks, the fetch and the hooks around it'}
    try:
        steps = jsonl_of(report['run_dir'], 'step_log_rank0.jsonl')
        rows = jsonl_of(report['run_dir'], 'timing_rank0.jsonl')
    except (OSError, TypeError, KeyError, ValueError) as exc:
        return dict(out, timing='not usable', timing_problems=['not read: %r' % (exc,)])
    problems = []
    if len(rows) != PAYLOAD['window']['steps'] or [(r.get('epoch'), r.get('batch_idx'), r.get('samples')) for r in rows] != [(r.get('epoch'), r.get('batch_idx'), r.get('indices_count')) for r in steps]:
        problems.append('%d rows do not match the %d steps one for one' % (len(rows), len(steps)))
    for r in rows:
        for name in ('before_batch_s', 'batch_s', 'end_s'):
            value = r.get(name)
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                problems.append('batch %r: %s is %r' % (r.get('batch_idx'), name, value))
    if not problems:
        ends = [r['end_s'] for r in rows]
        if any(later < earlier for earlier, later in zip(ends, ends[1:])):
            problems.append('end_s goes backwards')
    if problems:
        return dict(out, timing='not usable', timing_problems=problems[:20])
    first = rows[0]['end_s'] - rows[0]['batch_s'] - rows[0]['before_batch_s']
    last = rows[-1]['end_s']
    if not clock['started_perf_s'] <= first <= last or clock['seen_ended_perf_s'] is None or last > clock['seen_ended_perf_s']:
        return dict(out, timing='not usable', timing_problems=['the clocks do not line up: start %r, first batch %r, last %r, ended %r' % (clock['started_perf_s'], first, last, clock['seen_ended_perf_s'])])
    timed = rows[PAYLOAD['window']['warmup']:]
    begin = timed[0]['end_s'] - timed[0]['batch_s'] - timed[0]['before_batch_s']
    window = last - begin
    samples = sum(r['samples'] for r in timed)
    if not window > 0 or samples != (PAYLOAD['window']['steps'] - PAYLOAD['window']['warmup']) * PAYLOAD['batch']:
        return dict(out, timing='not usable', timing_problems=['timed window %r s over %r samples' % (window, samples)])
    took = sorted(r['batch_s'] for r in timed)
    before = sum(r['before_batch_s'] for r in timed)
    return dict(out, timing='usable', timed_s=window, timed_samples=samples, samples_per_s=samples / window, warmup_s=begin - first, start_segment_s=first - clock['started_perf_s'], finish_segment_s=clock['seen_ended_perf_s'] - last,
                segment_scope='start: process to the first batch, with binding checks, hashing and the data build; warm-up: the first steps; timed: the rest; finish: saving, settling and exit, to within the job poll',
                batch_s_median=took[len(took) // 2] if len(took) % 2 else (took[len(took) // 2 - 1] + took[len(took) // 2]) / 2, batch_s_max=took[-1], before_batch_share=before / (before + sum(took)) if before + sum(took) > 0 else None)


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


def time_left(ctx):
    """What the run phase and the job limit leave, whichever ends first.  Counted from the first run's start and from the job's start; a run already going is never cut."""
    now = time.monotonic()
    left = PAYLOAD['wait']['limit'] - (now - START)
    if ctx['phase_start'] is not None:
        left = min(left, PAYLOAD['wait']['run_phase'] - (now - ctx['phase_start']))
    return left


def do_run(step, ctx):
    run = RUNS_BY_ID[step['id']]
    if step.get('skip_if_selected') is not None and ctx['selected'] == step['skip_if_selected']:
        emit('step_result', id=step['id'], kind='run', ok=True, skipped=True, why=[], note=step['skip_note'])
        return True
    check = wait_for_card(run, ctx)  # before its config, its reservation and its root
    if check is None:
        emit('step_result', id=step['id'], kind='run', role=step['role'], ok=False, returncode=None, why=[ctx['end']['reason']], wait_limit_passed=False, not_started=True, gpu_state=ctx['end']['reason'])
        return False
    try:
        problems = ledger_problems(run)
    except Exception as exc:
        problems = ['the ledger did not answer: %r' % (exc,)]
    if problems:
        ctx['end'] = {'state': 'stopped_ledger', 'reason': '; '.join(problems)[:1500], 'run': run['id']}
        emit('step_result', id=step['id'], kind='run', role=step['role'], ok=False, returncode=None, why=problems, wait_limit_passed=False, not_started=True, gpu_state=check['state'], path=check['path'])
        return False
    if step.get('read_meminfo') and ctx['meminfo'] is None:
        ctx['meminfo'] = meminfo()  # right before the first short-test segment: waiting can be long, so not the start SSH's reading
        emit('meminfo', ctx['meminfo'], before=run['id'])
    workers = workers_of(run, ctx)
    doc = run_config(run, ctx, step)
    path = DDIR + '/configs/' + run['id'] + '.json'
    config_sha = write_read_back(path, config_bytes(doc))
    ctx['configs'][run['id']] = (path, config_sha)
    parent_before = hash_tree(ctx['done_runs'][step['parent']]['output_dir']) if step.get('parent') else None
    args = resume_args(step, ctx) if step.get('parent') else []
    env = {k: v for k, v in os.environ.items() if k not in run['env']}
    if ctx['phase_start'] is None:
        ctx['phase_start'] = time.monotonic()
    limit = time_left(ctx)
    ctx['started'].append(run['id'])
    sampler = Sampler(run['id'], check['card']['uuid'])
    pid, rc, output, clock = start_wait(run['id'], [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py', '--mode', step['mode'], '--config', path, '--config-sha256', config_sha] + args, env, limit, sampler)
    report = report_of(output)
    stop, tier = [], []  # stop: the job cannot go on; tier: a B1 segment that takes its tier out
    if rc is None:
        stop.append('wait limit passed; the process is left as it is and may still be running')
    elif rc != step['expect']:
        tier.append('returned %r, expected %r' % (rc, step['expect']))
    if rc == 0 and report is None:
        tier.append('no report')
    if step.get('check_environment') and rc == 0 and report:
        problem = environment_problem(report)
        if problem:
            stop.append(problem)
    events = None
    if rc == 0 and report:
        events, problems = event_problems(report, workers)
        tier.extend(problems)
        tier.extend(run_checks(run, step, report))
    unchanged = None
    if parent_before is not None:
        unchanged = hash_tree(ctx['done_runs'][step['parent']]['output_dir']) == parent_before
        if not unchanged:
            stop.append('the parent root changed')
    output_dir = WD + '/' + run['id']
    listing = list_root(output_dir) if os.path.isdir(output_dir) else []
    if rc == 0 and report:
        ctx['done_runs'][run['id']] = {'output_dir': output_dir, 'lineage': report.get('lineage'), 'run_dir': report.get('run_dir'), 'root_id': report.get('root_id'), 'workers': workers}
    time.sleep(PAYLOAD['wait']['sample'])  # a run that has just ended may still be listed for a moment, and an own or unreadable process would end the group
    after = card_check(run)
    emit('gpu_gate_after', after)
    memory = sampler.record()
    disturbed = bool(sampler.others) or bool(after['processes'] and after['state'] == 'occupied_wait')
    timing = window_timing(report, clock) if step['role'] == 'b1' and rc == 0 and report else None
    if step['role'] == 'b1':
        if timing is None or timing.get('timing') != 'usable':
            tier.append('timing: %s' % ((timing or {}).get('timing_problems') or 'none'))
        if memory['host']['memory'] != 'known':
            tier.append('no whole host memory sample: %d of %d incomplete' % (memory['host']['incomplete'], memory['host']['samples']))
        if disturbed:
            tier.append('seen sharing the card')
    err_text = None
    if rc != 0:
        EXTRA_READ.add(DDIR + '/logs/' + run['id'] + '.stderr')
        err_text, _meta = bounded_read(DDIR + '/logs/' + run['id'] + '.stderr', CAPS['run_output'])
    oom = rc not in (0, None) and (seen_oom(output) or seen_oom(err_text))
    ledger_after(run)
    why = stop + tier
    result = {'id': step['id'], 'kind': 'run', 'role': step['role'], 'tier': workers, 'direction': step.get('direction'), 'ok': not why, 'returncode': rc, 'expected': step['expect'], 'why': why, 'stop_why': stop, 'tier_why': tier, 'wait_limit_passed': rc is None, 'pid': pid, 'config_sha256': config_sha, 'path': check['path'], 'gpu_state': check['state'],
              'batch': PAYLOAD['batch'], 'events': events, 'parent_unchanged': unchanged, 'report_status': (report or {}).get('status'), 'memory': memory, 'disturbed': disturbed, 'oom': oom, 'timing': timing, 'clock': clock, 'card_total_mib': check.get('total_mib'),
              'first_measurement_note': step.get('first_note')}
    if step['role'] == 'b1':
        ctx['segments'].setdefault(workers, []).append({'run': run['id'], 'direction': step['direction'], 'qualified': not tier, 'problems': tier, 'timing': timing, 'host_memory': memory['host'], 'disturbed': disturbed, 'first_note': step.get('first_note')})
    emit('step_result', result)
    if stop or (why and step['role'] != 'b1'):
        ctx['end'] = {'state': 'stopped_oom' if oom else 'stopped_step', 'reason': 'step %s: %s' % (step['id'], '; '.join(why)[:1200]), 'run': run['id']}
        return False
    if after['stops']:
        ctx['end'] = {'state': 'stopped_card', 'reason': after['state'], 'run': run['id'], 'stops': after['stops']}
        return False
    if disturbed and step['role'] != 'b1':
        ctx['end'] = {'state': 'stopped_disturbed', 'reason': 'run %s was seen sharing the card: its readings are unknown; no later step runs' % run['id'], 'run': run['id']}
        return False
    return True


def cpu_env():
    env = {k: v for k, v in os.environ.items() if k not in PAYLOAD['cpu_env']}
    env.update(PAYLOAD['cpu_env'])
    return env


def do_digest(step, ctx):
    """B2a, one tier: a CPU process rebuilds the input through the entry's functions and digests every leaf; tier 0 is the reference.  It reserves nothing and has no root."""
    run = dict(PAYLOAD['digest_run'], id=step['id'], workers=step['workers'])
    doc = run_config(run, ctx, step)
    path = DDIR + '/configs/' + step['id'] + '.json'
    config_sha = write_read_back(path, config_bytes(doc))
    if ctx['phase_start'] is None:
        ctx['phase_start'] = time.monotonic()
    limit = min(PAYLOAD['wait']['cpu'], time_left(ctx))
    pid, rc, output, clock = start_wait(step['id'], [PAYLOAD['interpreter'], '-B', DDIR + '/wk_cpu.py', 'digest', '--config', path, '--config-sha256', config_sha, '--expect-manifest', PAYLOAD['manifest_sha256']], cpu_env(), limit)
    report = report_of(output)
    why = []
    if rc is None:
        why.append('wait limit passed; the process is left as it is and may still be running')
    elif rc != 0:
        why.append('returned %r' % (rc,))
    if report is None or 'problems' not in report:
        why.append('no result')
    else:
        why.extend(report['problems'][:20])
    facts = (report or {}).get('facts') or {}
    batches = facts.get('batches')
    if not why and facts.get('workers') != step['workers']:
        why.append('the consumer ran with %r workers' % (facts.get('workers'),))
    if not why:
        ctx['digests'][step['workers']] = batches
    reference = ctx['digests'].get(0)
    first_difference = None
    if not why and step['workers'] != 0:
        if reference is None:
            why.append('no tier 0 reference')
        else:
            first_difference = digest_difference(reference, batches)
            if first_difference:
                why.append('input differs from tier 0: %s' % first_difference)
    emit('step_result', id=step['id'], kind='digest', tier=step['workers'], ok=not why, returncode=rc, why=why, pid=pid, clock=clock, config_sha256=config_sha, batches=len(batches or []), digests=[b.get('digest') for b in batches or []], manifest_sha256=facts.get('manifest_sha256'), worker_init_fn=facts.get('worker_init_fn'), first_difference=first_difference,
         scope='a rebuild on the entry path in a separate CPU process, not the input inside the training process')
    if why:
        ctx['end'] = {'state': 'stopped_input_mismatch' if first_difference else 'stopped_step', 'reason': 'step %s: %s' % (step['id'], '; '.join(why)[:1200]), 'run': step['id']}
        return False
    return True


def digest_difference(reference, batches):
    """The first place two passes differ: batch count, then per batch its positions and every leaf row; None when they are the same."""
    if len(reference) != len(batches):
        return '%d batches against %d' % (len(batches), len(reference))
    for a, b in zip(reference, batches):
        if a.get('indices') != b.get('indices'):
            return 'batch %r: other positions' % a.get('batch_idx')
        if a.get('leaves') != b.get('leaves'):
            left, right = a.get('leaves') or [], b.get('leaves') or []
            at = next((i for i, (x, y) in enumerate(zip(left, right)) if x != y), min(len(left), len(right)))
            return 'batch %r leaf %d: %r against %r' % (a.get('batch_idx'), at, left[at] if at < len(left) else None, right[at] if at < len(right) else None)
    return None


def tier_rows(ctx):
    """Per tier: both B1 segments, each qualified, their timed seconds and samples, and the larger memory peak, against M."""
    out = {}
    m_twice = ctx['meminfo']['m_twice_kib'] if ctx['meminfo'] else None
    for w in PAYLOAD['tiers']:
        segs = ctx['segments'].get(w, [])
        problems = ['%s: %s' % (s['run'], '; '.join(s['problems'])) for s in segs if not s['qualified']]
        if len(segs) != 2:
            problems.append('%d B1 segments, not 2' % len(segs))
        peaks = [s['host_memory'].get('peak_kib') for s in segs]
        basis = sorted({s['host_memory'].get('peak_basis') for s in segs if s['host_memory'].get('peak_basis')})
        peak = max(peaks) if peaks and all(p is not None for p in peaks) else None
        if peak is None:
            problems.append('no host memory peak')
        elif m_twice is None:
            problems.append('M was not read')
        elif 2 * peak > m_twice:
            problems.append('host memory peak %d KiB is over M %s KiB' % (peak, ctx['meminfo']['m_kib']))
        if w not in ctx['digests']:
            problems.append('no B2a pass')
        timed = [s['timing'] for s in segs if s['timing'] and s['timing'].get('timing') == 'usable']
        seconds = sum(t['timed_s'] for t in timed) if len(timed) == 2 else None
        samples = sum(t['timed_samples'] for t in timed) if len(timed) == 2 else None
        out[w] = {'qualified': not problems, 'problems': problems, 'timed_s': seconds, 'timed_samples': samples, 'samples_per_s': samples / seconds if seconds else None, 'host_peak_kib': peak, 'host_peak_basis': basis,
                  'segments': [{k: s[k] for k in ('run', 'direction', 'qualified', 'disturbed', 'first_note')} for s in segs]}
    return out


def do_select(step, ctx):
    """The bound rule, by the tool and with no person: the tiers that are left; the best throughput among them; of the tiers at 90 % of it, the fewest workers.  Throughput is timed samples over timed seconds of both segments, compared exactly.  Never by loss."""
    rows = tier_rows(ctx)
    left = [w for w in PAYLOAD['tiers'] if rows[w]['qualified']]
    num, den = PAYLOAD['selection_ratio']
    selected, best = None, None
    if left:
        rate = {w: Fraction(rows[w]['timed_samples']) / Fraction(rows[w]['timed_s']) for w in left}
        best = max(rate.values())
        selected = min(w for w in left if rate[w] * den >= best * num)
    ctx['selected'] = selected
    emit('selection', selected_workers=selected, tiers=rows, best_samples_per_s=float(best) if best is not None else None, ratio=[num, den], meminfo=ctx['meminfo'],
         rule='drop the tiers with a failed, disturbed or untimed B1 segment, a B2a difference or a memory peak over M; of those left, the fewest workers whose throughput x %d >= the best x %d; it reads no loss' % (den, num),
         note='an engineering choice for this round, no significance test; the short window chooses a tier and says nothing about a whole epoch')
    if selected is None:
        ctx['end'] = {'state': 'no_candidate', 'reason': 'no tier is left; no tier is added', 'tiers': rows}
        return False
    ctx['baseline'] = 'wk-b2b-w0' if selected == 0 else 'wk-b2b-sel'
    return True


def do_compare(step, ctx):
    left_id = ctx['baseline'] if step['left'] == 'baseline' else step['left']
    if step.get('skip_if_selected') is not None and ctx['selected'] == step['skip_if_selected']:
        emit('step_result', id=step['id'], kind='compare', ok=True, skipped=True, why=[], note=step['skip_note'])
        return True
    left = ctx['done_runs'][left_id]
    right = ctx['done_runs'][step['right']]
    if step['mode'] == 'order':
        argv = [PAYLOAD['interpreter'], '-B', DDIR + '/wk_cpu.py', 'order', '--run-a', left['run_dir'], '--run-b', right['run_dir']]
    else:
        spec = {'mode': step['mode'], 'run_a': left['run_dir'], 'run_b': right['run_dir'], 'lineage_a': left['lineage'], 'lineage_b': right['lineage']}
        if step['mode'] == 'runs':
            spec.update(epochs=step['epochs'], declared=PAYLOAD['common']['coverage_declared'])
        elif step['mode'] == 'resume':
            roots = [(step['parent'], ctx['done_runs'][step['parent']]), (step['right'], right)]
            spec.update(from_epoch=step['from_epoch'], final_epoch=step['final_epoch'], root_b=step['right'], bound_roots=[{'root_id': name, 'path': r['output_dir'], 'lineage_sha256': hash_file(r['lineage'])} for name, r in roots])
        argv = [PAYLOAD['interpreter'], '-B', DDIR + '/tpack_compare.py', '--spec', json.dumps(spec, sort_keys=True)]
    pid, rc, output, clock = start_wait(step['id'], argv, cpu_env(), min(PAYLOAD['wait']['compare'], time_left(ctx)))
    report = report_of(output)
    differences = (report or {}).get('differences')
    if differences is None and report and step['mode'] == 'order':
        differences = ((report.get('facts') or {}).get('differences')) if 'problems' in report else None
    why = []
    if rc != 0:
        why.append('returned %r' % (rc,))
    if differences is None:
        why.append('no comparison result')
    elif differences:
        why.append('%d differences' % len(differences))
    emit('step_result', id=step['id'], kind='compare', mode=step['mode'], ok=not why, returncode=rc, expected=0, why=why, wait_limit_passed=rc is None, pid=pid, differences=(differences or [])[:50], conclusion=(report or {}).get('conclusion'), left=left_id, right=step['right'])
    if why:
        ctx['end'] = {'state': 'stopped_step', 'reason': 'step %s: %s' % (step['id'], '; '.join(why)[:1200]), 'run': step['id']}
    return not why


def finish(ctx, end):
    """The state the job ended in, in one exclusive file.  Nothing is retried, signalled or cleaned; a reservation left open or held is for a person."""
    row = dict(end, started_runs=ctx['started'], finished_runs=sorted(ctx['done_runs']), gate_counts=ctx['gate_counts'], selected_workers=ctx.get('selected'), baseline=ctx.get('baseline'), meminfo=ctx.get('meminfo'), elapsed_s=time.monotonic() - START,
               run_phase_s=None if ctx['phase_start'] is None else time.monotonic() - ctx['phase_start'], time_ns=time.time_ns())
    emit('done', row)
    write_exclusive(DDIR + '/job/terminal.json', json.dumps(row, sort_keys=True, ensure_ascii=True, default=repr).encode('utf-8') + b'\n', 0o444)


def main():
    ctx = {'frozen_sha': JOB['frozen_sha'], 'done_runs': {}, 'configs': {}, 'started': [], 'gate_counts': {}, 'end': None, 'segments': {}, 'digests': {}, 'selected': None, 'baseline': None, 'meminfo': None, 'phase_start': None}
    emit('job_start', pid=os.getpid(), argv=sys.argv, limit_s=PAYLOAD['wait']['limit'], run_phase_s=PAYLOAD['wait']['run_phase'], interval_s=PAYLOAD['wait']['interval'], sample_s=PAYLOAD['wait']['sample'], tiers=PAYLOAD['tiers'], steps=[s.get('id', s['kind']) for s in PAYLOAD['steps']])
    for step in PAYLOAD['steps']:
        if time.monotonic() - START >= PAYLOAD['wait']['limit']:  # the limit counts waiting and runs alike; nothing new starts past it, and a run already going is not cut
            finish(ctx, {'state': 'job_limit_after_partial' if ctx['started'] else 'never_started', 'reason': 'the job limit passed before step %s' % step.get('id', step['kind']), 'run': step.get('id')})
            return
        if ctx['phase_start'] is not None and time.monotonic() - ctx['phase_start'] >= PAYLOAD['wait']['run_phase']:
            finish(ctx, {'state': 'run_phase_limit_after_partial', 'reason': 'the run phase limit passed before step %s' % step.get('id', step['kind']), 'run': step.get('id')})
            return
        try:
            ok = {'run': do_run, 'digest': do_digest, 'compare': do_compare, 'select': do_select}[step['kind']](step, ctx)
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
