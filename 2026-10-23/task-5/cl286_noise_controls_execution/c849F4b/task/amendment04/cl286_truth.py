"""Authenticated CPU truth-stage entry. A subsequent, separately dispatched run supplies the two pinned digests."""
import argparse
import base64
import contextlib
import hashlib
import json
import math
import multiprocessing
import os
import re
import shlex
import shutil
import subprocess
import sys
import threading
import time
import uuid
from pathlib import Path

import cl286_analysis as AN
from cl286_roles import Roles
from cl286_runtime import (Access, authenticated, checked, csv_rows, digest, load, now, resolved, save_new, write_json)


def document_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')


def atomic_bytes(path, body, replace=False):
    """Durable publication; an immutable receipt/ack may only be repeated byte-for-byte."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name('.' + path.name + '.' + uuid.uuid4().hex + '.tmp')
    try:
        with temporary.open('xb') as stream:
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
        if replace:
            os.replace(temporary, path)
        else:
            try:
                os.link(temporary, path)
            except FileExistsError:
                if path.read_bytes() != body:
                    raise ValueError('conflicting durable record: ' + str(path))
        descriptor = os.open(str(path.parent), os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    finally:
        if temporary.exists():
            temporary.unlink()
    return hashlib.sha256(body).hexdigest()


def atomic_record(path, value, replace=False):
    return atomic_bytes(path, document_bytes(value), replace)


def optional_record(path):
    try:
        return load(path)
    except FileNotFoundError:
        return None


def replace_report(path, body):
    path = Path(path)
    if path.exists():
        prior = path.read_bytes()
        atomic_bytes(path.parent / 'report_history' / (path.stem + '.' + hashlib.sha256(prior).hexdigest() + path.suffix), prior)
    atomic_bytes(path, body.encode('utf-8'), replace=True)




COMPLETION_LIMIT = 64 * 1024 * 1024  # CL849 S1 section 1, three serialized child records.
ROLE_WRITE_RESERVE = 2_376_177_815  # CL849 c849/STAT_DERIVATION.json, B1 475,235,563 bytes x 5.


class CapacityRefusal(ValueError):
    """A parent-side refusal before any new role access."""


def require_role_capacity(directory, cfg):
    for label, path in (('run', directory), ('DATA', cfg['paths']['data'])):
        free = shutil.disk_usage(path).free
        if free - ROLE_WRITE_RESERVE < cfg['free_bytes']:
            raise CapacityRefusal(f'{label} capacity refusal at {path}: available={free}, '
                                  f'reserve={ROLE_WRITE_RESERVE}, floor={cfg["free_bytes"]}')


def require_completion_budget(payload, reference, receipt):
    size = len(payload) + len(reference) + len(document_bytes(receipt))
    if size > COMPLETION_LIMIT:
        raise ValueError(f'continuation needs {size} bytes; limit={COMPLETION_LIMIT}')


def persist_role_result(directory, role, result, cfg, auth, synthetic_root=None, receipt=None):
    """The existing reduced scalar IPC goes only into the bound DATA area."""
    rows = []
    if result is not None:
        fields = {'P', 'mean', 'worst', 'P32', 'n', 'window_id', 'vehicle_day', 'recording_id', 'L_w', 'H'}
        for (method, index), values in result.items():
            if method not in AN.METHODS or type(index) is not int or any(set(v) != fields for v in values):
                raise ValueError('invalid scalar-only continuation payload')
            rows.append(dict(method=method, index=index, values=values))
    root = Path(cfg['paths']['data']).resolve()
    if synthetic_root is not None:
        attempt = Path(directory)
        work = Path(cfg['launch']['work']).resolve()
        root = Path(synthetic_root)
        relative = attempt.resolve().relative_to(work / 'preflight_runs')
        if (attempt != attempt.resolve() or root != attempt or
                len(relative.parts) != 4 or relative.parts[1] != 'h_attempts' or
                relative.parts[3] != 'rehearsal' or
                any(p.is_symlink() for p in (attempt, *attempt.parents)) or
                not (attempt / 'SYNTHETIC_NOT_RESULTS.txt').is_file()):
            raise ValueError('synthetic continuation must use the current preflight attempt')
    token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
    target = root / 'continuation' / token / (role + '.result.json')
    if not target.resolve().is_relative_to(root) or any(p.is_symlink() for p in (root/'continuation', target.parent, target)):
        raise ValueError('continuation destination outside bound DATA')
    data_low = shutil.disk_usage(root).free < cfg['free_bytes']
    if data_low and (synthetic_root is not None or receipt is None):
        raise ValueError('insufficient DATA continuation capacity')
    value = dict(schema=1, role=role, rows=rows, is_none=result is None)
    if synthetic_root is None and receipt is not None and (data_low or shutil.disk_usage(directory).free < cfg['free_bytes']):
        payload = document_bytes(value)
        digest_value = hashlib.sha256(payload).hexdigest()
        reference = document_bytes(dict(path=str(target), sha256=digest_value, freeze_sha256=auth[1],
                                        bindings_sha256=auth[3], role=role))
        final = dict(receipt, resume_result_sha256=digest_value)
        if role.startswith('A') and final['status'] == 'completed':
            final['raw_gains'] = dict(status='not_written', reason='insufficient capacity after role access')
        require_completion_budget(payload, reference, final)
        atomic_bytes(target, payload)
        atomic_bytes(Path(directory)/(role+'.result.json'), reference)
        receipt.update(final)
        return digest_value
    digest_value = atomic_record(target, value)
    atomic_record(Path(directory)/(role+'.result.json'), dict(path=str(target), sha256=digest_value,
                  freeze_sha256=auth[1], bindings_sha256=auth[3], role=role))
    return digest_value




def recover_role_result(directory, receipt, cfg, auth):
    reference = load(Path(directory) / (receipt['role'] + '.result.json'))
    if (reference['role'], reference['freeze_sha256'], reference['bindings_sha256'], reference['sha256']) != (
            receipt['role'], receipt['freeze_sha256'], receipt['source_sha256'], receipt['resume_result_sha256']):
        raise ValueError('continuation reference identity mismatch')
    root = Path(cfg['paths']['data']).resolve()
    token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
    expected = root / 'continuation' / token / (receipt['role'] + '.result.json')
    if Path(reference['path']) != expected or expected.resolve() != expected:
        raise ValueError('continuation payload outside bound DATA identity')
    value = load(checked(reference['path'], reference['sha256']))
    if value['schema'] != 1 or value['role'] != receipt['role']:
        raise ValueError('continuation payload identity mismatch')
    return None if value['is_none'] else {(r['method'], r['index']): r['values'] for r in value['rows']}




def process_identity(pid, include_command=True):
    """Collect basic stat/UID first; optional restricted metadata never erases that identity."""
    identity = dict(pid=int(pid))
    try:
        identity['uid'] = Path('/proc', str(pid)).stat().st_uid
        row = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
        boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
        btime = next(int(x.split()[1]) for x in Path('/proc/stat').read_text().splitlines() if x.startswith('btime '))
        identity.update(parent_pid=int(row[1]), process_group=int(row[2]), session=int(row[3]),
                        start_ticks=row[19], started_epoch=btime + int(row[19]) / os.sysconf('SC_CLK_TCK'),
                        state=row[0], boot_id=boot)
        if include_command:
            identity['command'] = Path('/proc', str(pid), 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
        return identity
    except (FileNotFoundError, ProcessLookupError):
        return None
    except PermissionError as exc:
        return dict(identity, observed_state=identity.get('state'), state='unknown',
                    error='process metadata permission denied for PID ' + str(pid) + ': ' + str(exc))


def process_paths():
    try:
        return [path for path in Path('/proc').iterdir() if path.name.isdigit()]
    except OSError as exc:
        raise ValueError('cannot enumerate /proc; ownership unresolved: ' + str(exc)) from exc


def process_metadata(identity, name):
    try:
        return Path('/proc', str(identity['pid']), name).read_bytes()
    except (FileNotFoundError, ProcessLookupError):
        return None
    except PermissionError as exc:
        raise ValueError('process ownership unresolved for PID ' + str(identity['pid']) + ': cannot read ' + name) from exc




def same_process(record):
    actual = process_identity(record['pid'], include_command=False)
    if actual is not None and actual['state'] == 'unknown':
        raise ValueError('process ownership unresolved for PID ' + str(record['pid']) + ': basic identity unreadable')
    return actual is not None and (actual['state'] == 'unknown' or actual['state'] != 'Z' and all(
        actual.get(key) == record.get(key) for key in ('pid', 'start_ticks', 'boot_id')))




def group_present(record):
    """Read-only session ownership check; never signal a numeric group."""
    try:
        if Path('/proc/sys/kernel/random/boot_id').read_text().strip() != record['boot_id']:
            return False
        leader_pid = record.get('session', record['process_group'])
        leader = process_identity(leader_pid, include_command=False)
        if leader and leader['state'] == 'unknown':
            raise ValueError('process ownership unresolved for PID ' + str(leader_pid) + ': basic identity unreadable')
        if leader and str(leader['start_ticks']) != str(record['start_ticks']):
            return False  # a new session leader reused the old numeric ID
        for path in process_paths():
            member = process_identity(int(path.name), include_command=False)
            if member is None or member['state'] == 'Z':
                continue
            if member.get('session') is not None and member['session'] != leader_pid:
                continue
            if member.get('start_ticks') is not None and int(member['start_ticks']) < int(record['start_ticks']):
                continue
            if member['state'] == 'unknown':
                raise ValueError('process ownership unresolved for PID ' + path.name + ': basic identity unreadable')
            if member['boot_id'] == record['boot_id']:
                if record.get('owner_token'):
                    raw = process_metadata(member, 'environ')
                    if raw is None:
                        continue
                    environment = raw.split(b'\0')
                    if ('CL286_RUN_OWNER=' + record['owner_token']).encode() not in environment:
                        continue
                return True
        return False
    except OSError as exc:
        raise ValueError('cannot read /proc ownership metadata: ' + str(exc)) from exc


def transport_config(cfg):
    value = cfg['transport']
    required = ('poll_seconds', 'reconnect_seconds', 'ack_wait_hours', 'heartbeat_seconds')
    if set(value) != set(required) or any(type(value[k]) not in (int, float) or not math.isfinite(value[k]) or value[k] <= 0 for k in required):
        raise ValueError('invalid transport configuration')
    return value


def run_directory(cfg, run_id, preflight):
    if not re.fullmatch('[A-Za-z0-9_-]+', run_id):
        raise ValueError('invalid run id')
    root = Path(cfg['launch']['work']).resolve()
    directory = root / 'preflight_runs' / run_id if preflight else Path(cfg['paths']['run'])
    if not preflight and run_id != 'truth_run_01':
        raise ValueError('truth run id must be truth_run_01')
    if not directory.resolve().is_relative_to(root) or directory.is_symlink():
        raise ValueError('run directory outside this task')
    return directory


def run_identity(auth, run_id, preflight):
    return dict(run_id=run_id, freeze_sha256=auth[1], bindings_sha256=auth[3],
                mode='preflight' if preflight else 'truth')


def reject_incomplete_open(directory):
    for suffix in ('.draft.json', '.opened.json', '.interrupted.json'):
        for marker in Path(directory).glob('*' + suffix):
            actual = optional_record(marker.with_name(marker.name[:-len(suffix)] + '.actual.json'))
            if actual is None or actual.get('status') != 'completed':
                raise ValueError('opened or possibly opened role has no completed actual receipt; no automatic reopen: ' + marker.name)


@contextlib.contextmanager
def startup_lock(directory):
    import fcntl
    folder = Path(directory).parent / '.cl286_startup' / Path(directory).name
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / 'lock').open('a+b') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        yield folder


def reconcile_launch(directory, expected, run_lock_held=False):
    """Caller holds startup lock. Immutable history is the commit, current is its cache."""
    history = sorted((Path(directory) / 'launches').glob('*.json'))
    records = []
    for generation, path in enumerate(history, 1):
        row = load(path)
        if (path.name != '%04d.json' % generation or row['generation'] != generation or
                any(row.get(k) != v for k, v in expected.items())):
            raise ValueError('launch history identity/generation conflict')
        records.append(row)
    current = optional_record(Path(directory) / 'launch.json')
    if current is not None and current not in records:
        raise ValueError('current launch has no immutable history commit')
    latest = records[-1] if records else None
    if latest is not None and current != latest:
        if run_lock_held:
            atomic_record(Path(directory) / 'launch.json', latest, replace=True)
        else:
            import fcntl
            with (Path(directory) / 'run.lock').open('a+b') as stream:
                try:
                    fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    return latest  # read-only snapshot while a live owner holds the run lock
                atomic_record(Path(directory) / 'launch.json', latest, replace=True)
    return latest


def starter_present(directory, expected):
    requests = {p.stem for p in (Path(directory) / 'launch_requests').glob('*.json')}
    if not requests:
        return False
    for path in process_paths():
        row = process_identity(int(path.name), include_command=False)
        if row is None or row['state'] == 'Z':
            continue
        if row.get('uid') is not None and row['uid'] != os.getuid():
            continue
        if row['state'] == 'unknown':
            raise ValueError('process ownership unresolved for PID ' + path.name + ': basic identity unreadable')
        command = process_metadata(row, 'cmdline')
        if command is None:
            continue
        args = command.replace(b'\0', b' ').decode('utf-8', 'replace').split()
        if '--request' in args and args[args.index('--request') + 1:args.index('--request') + 2] in [[r] for r in requests]:
            if expected['freeze_sha256'] in args and expected['bindings_sha256'] in args:
                return True
    return False


def no_role_attempt(directory, expected):
    launch = optional_record(Path(directory) / 'launch.json')
    if launch is None or any(launch.get(k) != v for k, v in expected.items()):
        raise ValueError('truth-free preparation has no matching launch identity')
    if any(list(Path(directory).glob(pattern)) for pattern in ('*.draft.json', '*.opened.json', '*.actual.json', '*.interrupted.json', 'journal/*_[ABC]*.receipt.json')):
        raise ValueError('role evidence forbids preparation replay')


def continuation_eligible(directory, expected):
    """Eligibility is deliberately separate from access reconciliation."""
    if expected['mode'] == 'truth':
        reject_incomplete_open(directory)
        for path in Path(directory).glob('*.actual.json'):
            actual = load(path)
            stem = '%03d_%s' % (FileJournal.sequence(actual['role']), actual['role'])
            if actual.get('status') != 'completed' or not (Path(directory) / 'journal' / (stem + '.receipt.json')).exists():
                raise ValueError('every attempted role must be completed and reconciled before continuation')
    terminal = optional_record(Path(directory) / 'terminal.json')
    resumable = ('interrupted', 'paused_training', 'ack_timeout')
    if expected['mode'] == 'truth':
        resumable += ('capacity_refused', 'failed')
    if terminal and terminal['status'] not in resumable:
        raise ValueError('completed/failed run cannot continue; inspect or attach instead')
    for path in sorted((Path(directory) / 'journal').glob('*.receipt.json')):
        envelope = load(path)
        ack_path = path.with_name(path.name.replace('.receipt.json', '.ack.json'))
        if not ack_path.exists():
            raise ValueError('reconcile and acknowledge all accesses before continuation')
        validate_ack(envelope, load(ack_path))
        if expected['mode'] == 'truth':
            actual = optional_record(Path(directory) / (envelope['role'] + '.actual.json'))
            if actual is None or actual.get('status') != 'completed' or envelope['payload'].get('status') != 'completed':
                raise ValueError('incomplete logged role cannot continue')


def reconcile_accesses(directory, expected, transport, launch):
    """Only metadata is inspected; payloads/outputs are never opened here."""
    import fcntl
    with (Path(directory) / 'run.lock').open('a+b') as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        if launch and (same_process(launch) or group_present(launch)) or starter_present(directory, expected):
            return
        if expected['mode'] == 'preflight':
            return
        roles = [(f'A{i}', seed, None) for i, seed in enumerate(AN.SEEDS, 1)] + [
            (r + str(i), seed, eps) for i, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1) for r in ('B', 'C')]
        for role, seed, eps in roles:
            path = Path(directory) / 'journal' / ('%03d_%s.receipt.json' % (FileJournal.sequence(role), role))
            if path.exists():
                continue  # the published receipt is authoritative, even when child exit altered its status
            if not any((Path(directory) / (role + s)).exists() for s in ('.actual.json', '.draft.json', '.opened.json', '.interrupted.json')):
                continue
            payload = interrupted_receipt(directory, role, seed, eps)
            for key, value in (('freeze_sha256', expected['freeze_sha256']), ('source_sha256', expected['bindings_sha256'])):
                if key in payload and payload[key] != value:
                    raise ValueError('orphan receipt identity differs')
                payload[key] = value
            envelope = dict(expected, sequence=FileJournal.sequence(role), role=role, payload=payload,
                            created_at=now(), expires_epoch=time.time() + 3600 * transport['ack_wait_hours'],
                            reconciled_from='retained actual/draft/open metadata')
            envelope['payload_sha256'] = hashlib.sha256(document_bytes(payload)).hexdigest()
            atomic_record(path, envelope)


class AcknowledgementTimeout(TimeoutError):
    """Only FileJournal.exchange raises this when its retained acknowledgement deadline expires."""


class RunSession:
    """A process-held lock and append-only launch history surround one execution attempt."""
    def __init__(self, auth, cfg, run_id, preflight, continuing=False, request=None, journal_sha=None):
        self.directory = run_directory(cfg, run_id, preflight)
        self.identity = run_identity(auth, run_id, preflight)
        self.transport = transport_config(cfg)
        self.auth = auth
        self.continuing, self.request, self.journal_sha = continuing, request, journal_sha
        self.phase, self.error = 'starting', None
        self.done = threading.Event()

    def __enter__(self):
        import fcntl
        self.directory.mkdir(parents=True, exist_ok=True)
        self.lock = (self.directory / 'run.lock').open('a+b')
        try:
            fcntl.flock(self.lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with startup_lock(self.directory) as folder:
                previous = reconcile_launch(self.directory, self.identity, run_lock_held=True)
                if self.continuing:
                    intent = optional_record(folder / 'identity.json')
                    if previous is None and (intent != self.identity or any(self.directory.glob('*.actual.json'))):
                        raise ValueError('continue identity differs or launch record missing')
                    if previous and (same_process(previous) or group_present(previous)):
                        raise ValueError('original run or its child process group is still alive')
                    continuation_eligible(self.directory, self.identity)
                    self.journal_sha = previous.get('journal_sha256') if previous else self.journal_sha
                elif previous is not None:
                    raise ValueError('run directory already launched; use attach or reviewed continue')
                self.generation = previous['generation'] + 1 if previous else 1
                self.launch = dict(self.identity, **process_identity(os.getpid()), generation=self.generation,
                                   started=now(), request=self.request, journal_sha256=self.journal_sha,
                                   owner_token=os.environ.get('CL286_RUN_OWNER'))
                atomic_record(self.directory / 'launches' / ('%04d.json' % self.generation), self.launch)
                atomic_record(self.directory / 'launch.json', self.launch, replace=True)
            self.beat()
            self.thread = threading.Thread(target=self.pulse, daemon=True)
            self.thread.start()
            return self
        except BaseException:
            self.lock.close()
            raise

    def beat(self):
        atomic_record(self.directory / 'heartbeat.json', dict(self.identity, pid=os.getpid(),
                      generation=self.generation, at=now(), phase=self.phase), replace=True)

    def pulse(self):
        while not self.done.wait(self.transport['heartbeat_seconds']):
            try:
                self.beat()
            except BaseException as exc:
                self.error = str(exc)
                return

    def __exit__(self, kind, error, tb):
        self.done.set()
        self.thread.join()
        heartbeat_failure = error is None and self.error is not None
        if heartbeat_failure:
            error = ValueError('heartbeat persistence failed: ' + self.error)
        status = 'completed' if error is None else ('ack_timeout' if isinstance(error, AcknowledgementTimeout) else 'paused_training' if getattr(error, 'training_pause', False) else 'failed')
        if isinstance(error, CapacityRefusal):
            status = 'capacity_refused'
        terminal = dict(self.identity, generation=self.generation, ended=now(), status=status,
                        rc=0 if error is None else 75 if status == 'paused_training' else 1,
                        error=None if error is None else str(error), heartbeat_error=self.error)
        try:
            atomic_record(self.directory / 'terminals' / ('%04d.json' % self.generation), terminal)
            atomic_record(self.directory / 'terminal.json', terminal, replace=True)
            if error is not None and not (self.directory / 'STOP_REPORT_CL286.md').exists():
                save_new(self.directory / 'STOP_REPORT_CL286.md', '# CL286 stopped\n\n' + str(error) + '\n')
        finally:
            self.lock.close()
        if heartbeat_failure:
            raise error


class FileJournal:
    def __init__(self, session):
        self.session = session
        self.directory = session.directory / 'journal'
        self.directory.mkdir(exist_ok=True)

    @staticmethod
    def sequence(role):
        roles = ['A1', 'A2', 'A3'] + [r + str(i) for i in range(1, 7) for r in ('B', 'C')]
        return 1 if role == 'PREFLIGHT' else roles.index(role) + 1

    def exchange(self, payload, role):
        seq = self.sequence(role)
        stem = '%03d_%s' % (seq, role)
        path = self.directory / (stem + '.receipt.json')
        if path.exists():
            envelope = load(path)
            if envelope['payload'] != payload:
                raise ValueError('receipt differs from persisted receipt')
        else:
            envelope = dict(self.session.identity, sequence=seq, role=role, payload=payload,
                            created_at=now(), expires_epoch=time.time() + 3600 * self.session.transport['ack_wait_hours'])
            envelope['payload_sha256'] = hashlib.sha256(document_bytes(payload)).hexdigest()
            atomic_record(path, envelope)
        if any(envelope[k] != v for k, v in self.session.identity.items()):
            raise ValueError('receipt identity differs from run')
        deadline = time.monotonic() + max(0, min(3600 * self.session.transport['ack_wait_hours'], envelope['expires_epoch'] - time.time()))
        self.session.phase = 'waiting for acknowledgement ' + stem
        ack_path = self.directory / (stem + '.ack.json')
        while True:
            if self.session.error:
                raise ValueError('heartbeat persistence failed: ' + self.session.error)
            if ack_path.exists():
                ack = load(ack_path)
                validate_ack(envelope, ack)
                self.session.phase = 'running'
                return ack['acknowledgement']
            if time.monotonic() >= deadline:
                raise AcknowledgementTimeout('24-hour acknowledgement deadline expired: ' + stem)
            time.sleep(min(self.session.transport['poll_seconds'], max(0, deadline - time.monotonic())))

    def __call__(self, receipt):
        return self.exchange(receipt, receipt['role'])

    def preflight(self, run_id):
        path = self.directory / '001_PREFLIGHT.receipt.json'
        payload = load(path)['payload'] if path.exists() else dict(id=run_id, nonce=uuid.uuid4().hex)
        return self.exchange(payload, 'PREFLIGHT')


def validate_ack(envelope, response):
    keys = ('run_id', 'freeze_sha256', 'bindings_sha256', 'mode', 'sequence', 'role', 'payload_sha256')
    if any(response.get(k) != envelope[k] for k in keys):
        raise ValueError('acknowledgement does not identify this receipt')
    ack = response.get('acknowledgement', {})
    if envelope['role'] == 'PREFLIGHT':
        if (ack.get('id'), ack.get('nonce')) != (envelope['payload']['id'], envelope['payload']['nonce']):
            raise ValueError('preflight acknowledgement nonce/id mismatch')
        if ack.get('desktop_checks_passed') is not True or not re.fullmatch('[0-9a-f]{64}', ack.get('desktop_sha256', '')):
            raise ValueError('desktop evidence acknowledgement missing')
        if not re.fullmatch('[0-9a-f]{64}', ack.get('sha256', '')) or type(ack.get('last')) is not int:
            raise ValueError('preflight journal acknowledgement invalid')
    elif ack.get('role') != envelope['role'] or not re.fullmatch('[0-9a-f]{64}', ack.get('after_sha256', '')):
        raise ValueError('authoritative journal acknowledgement invalid')


def detached_argv(auth, run_id, preflight, continuing, request, journal_sha):
    argv = [sys.executable, '-B', str(Path(__file__).resolve())]
    for name, value in zip(('freeze', 'freeze-sha', 'bindings', 'bindings-sha'), auth[:4]):
        argv += ['--' + name, value]
    argv += ['--run-id', run_id, '--request', request]
    if preflight:
        argv += ['--preflight', '--journal-sha', journal_sha]
    if continuing:
        argv += ['--continue', run_id]
    return argv


def transport_operation(auth, cfg, operation, request):
    """Short SSH request. No request starts a role except the explicit launch operation."""
    run_id, preflight = request['run_id'], request['mode'] == 'preflight'
    if request['mode'] not in ('preflight', 'truth'):
        raise ValueError('invalid run mode')
    expected = run_identity(auth, run_id, preflight)
    directory = run_directory(cfg, run_id, preflight)
    if operation == 'launch':
        continuing = request.get('continue', False)
        nonce = request['request']
        if not re.fullmatch('[a-f0-9]{32}', nonce):
            raise ValueError('invalid launch request')
        with startup_lock(directory) as folder:
            intent = optional_record(folder / 'identity.json')
            if directory.exists() and intent is None:
                raise ValueError('existing run directory has no authenticated startup intent')
            atomic_record(folder / 'identity.json', expected)
            atomic_record(folder / (nonce + '.request.json'), request)
            directory.mkdir(parents=True, exist_ok=True)
            prior = reconcile_launch(directory, expected)
            committed = [load(p) for p in (directory / 'launches').glob('*.json') if load(p).get('request') == nonce]
            if committed:
                return dict(expected, launched_pid=committed[0]['pid'], request=nonce, committed_generation=committed[0]['generation'])
            if starter_present(directory, expected) or prior and (same_process(prior) or group_present(prior)):
                raise ValueError('continue requires the same identity and no living run/group')
            if continuing:
                continuation_eligible(directory, expected)
            elif prior is not None:
                raise ValueError('run directory already launched; use attach or reviewed continue')
            request_path = directory / 'launch_requests' / (nonce + '.json')
            saved = optional_record(request_path)
            if saved and saved['request'] != request:
                raise ValueError('launch request differs from retained intent')
            atomic_record(request_path, saved or dict(expected, at=now(), request=request))
            argv = detached_argv(auth, run_id, preflight, continuing, nonce, request.get('journal_sha256'))
            command = shlex.join(['setsid', 'nohup', 'env', 'OPENBLAS_NUM_THREADS=1', 'OMP_NUM_THREADS=1',
                                  'MKL_NUM_THREADS=1', 'CL286_RUN_OWNER=' + hashlib.sha256(document_bytes(dict(expected, request=nonce))).hexdigest(), 'nice', '-n', '19'] + argv)
            command += ' >> ' + shlex.quote(str(directory / 'run.log')) + ' 2>&1 < /dev/null & echo $!'
            child = subprocess.run(['/bin/sh', '-c', command], capture_output=True, text=True, timeout=10, check=True)
            return dict(expected, launched_pid=int(child.stdout.strip()), request=nonce)
    if not directory.exists():
        return dict(expected, state='absent', receipts=[])
    with startup_lock(directory):
        launch = reconcile_launch(directory, expected)
    if launch and any(launch[k] != v for k, v in expected.items()):
        raise ValueError('remote launch identity differs')
    if operation == 'ack':
        stem = request['stem']
        if not re.fullmatch('[0-9]{3}_(?:[ABC][1-6]|PREFLIGHT)', stem):
            raise ValueError('invalid acknowledgement name')
        receipt = load(directory / 'journal' / (stem + '.receipt.json'))
        validate_ack(receipt, request['ack'])
        path = directory / 'journal' / (stem + '.ack.json')
        atomic_record(path, request['ack'])
        return dict(expected, ack=load(path), sha256=digest(path))
    if operation not in ('poll', 'reconcile'):
        raise ValueError('unknown transport operation')
    if operation == 'reconcile':
        with startup_lock(directory):
            launch = reconcile_launch(directory, expected)
            reconcile_accesses(directory, expected, transport_config(cfg), launch)
    records = []
    for path in sorted((directory / 'journal').glob('*.receipt.json')):
        stem = path.name[:-len('.receipt.json')]
        ack_path = path.with_name(stem + '.ack.json')
        records.append(dict(stem=stem, receipt=load(path), ack=load(ack_path) if ack_path.exists() else None))
    terminal = optional_record(directory / 'terminal.json')
    if terminal and (not launch or terminal['generation'] != launch['generation']):
        terminal = None
    return dict(expected, state='running' if launch and (same_process(launch) or group_present(launch)) else 'starting' if launch is None and starter_present(directory, expected) else 'exited',
                launch=launch, heartbeat=optional_record(directory / 'heartbeat.json'),
                terminal=terminal, receipts=records,
                reports=[n for n in ('PREFLIGHT_REPORT_CL286.md', 'REPORT_CL286.md', 'STOP_REPORT_CL286.md') if (directory / n).exists()])


def mean_band(roles, rows, field):
    agg = AN.M(roles.D, roles.ES, rows, field)
    if agg is None:
        return {'point': None, 'band': None, 'reason': 'no eligible windows'}
    band = roles.D.band(roles.SI, agg, roles.city)
    return {'point': agg['total'], 'band': [band['ci_low'], band['ci_high']] if band['usable'] else None,
            'reasons': band['reasons'], 'n_windows': agg['n_windows'], 'n_days': agg['n_days']}


def search_summary(roles, seed, data, db):
    src = roles.seed(seed)
    want, selected = roles.u32_support(seed)
    out = {m: {} for m in AN.METHODS}
    for (m, ai), rows in data.items():
        aligned = [r for r in rows if r['L_w'] >= 32]
        if {r['window_id'] for r in aligned} != want:
            raise ValueError(f'{seed}: U32 window identities differ')
        rep = [r for r in rows if r['L_w']]
        ratio = AN.paired_ratios(AN.M(roles.D, roles.ES, rows, 'P'), AN.M(roles.D, roles.ES, rows, 'H'), db)
        s = {field: mean_band(roles, rows, field) for field in ('P', 'mean', 'worst')}
        s.update(rho=AN.estimate(ratio['point'], ratio['band']), P32=mean_band(roles, aligned, 'P32'),
                 U32=AN.number(selected['value']), H=ratio['den_point'], n_replaceable=len(rep),
                 spearman=roles.X.spearman([r['P'] for r in rep], [r['H'] for r in rep]))
        out[m][str(roles.F.AMPS[m][ai])] = s
    return out


def persist_raw_gains(directory, role, seed, roles, cfg, auth, synthetic_root=None):
    """Optional Top-1 gain artifact; an ordinary write failure cannot invalidate a role."""
    temporary, created = None, False
    try:
        import io
        import numpy as np
        root = Path(cfg['paths']['data']).resolve()
        if synthetic_root is not None:
            attempt = Path(directory)
            work = Path(cfg['launch']['work']).resolve()
            root = Path(synthetic_root)
            relative = attempt.resolve().relative_to(work / 'preflight_runs')
            if (attempt != attempt.resolve() or root != attempt or
                    len(relative.parts) != 4 or relative.parts[1] != 'h_attempts' or
                    relative.parts[3] != 'rehearsal' or
                    any(p.is_symlink() for p in (attempt, *attempt.parents)) or
                    not (attempt / 'SYNTHETIC_NOT_RESULTS.txt').is_file()):
                raise ValueError('synthetic raw gains must use the current preflight attempt')
        token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
        target = root / 'raw_gains' / token / (role + '.npz')
        if not re.fullmatch(r'A[123]', role):
            raise ValueError('raw gains require a bound A role')
        if (not target.resolve().is_relative_to(root) or
                any(p.is_symlink() for p in (root/'raw_gains', target.parent, target)) or
                any('confirmation' in part.casefold() or 'sealed' in part.casefold() for part in target.parent.parts)):
            raise ValueError('raw gain destination outside allowed DATA identity')
        if target.exists():
            raise FileExistsError('raw gain destination already exists')
        raw = roles.raw_gains
        windows = raw['windows']
        arrays, shares = {}, []
        for (method, index), value in raw['shares'].items():
            key = method + '_' + str(index)
            gains = np.concatenate(value['chunks'])
            offsets = np.asarray(value['offsets'], dtype=np.int64)
            if (gains.dtype != np.dtype('float64') or gains.ndim != 1 or
                    len(offsets) != len(windows) + 1 or offsets[0] != 0 or
                    offsets[-1] != len(gains) or np.any(offsets[1:] < offsets[:-1])):
                raise ValueError('invalid raw gain array or offset shape')
            arrays[key + '_gains'] = gains
            arrays[key + '_offsets'] = offsets
            shares.append(dict(method=method, amplitude_index=index, amplitude=value['amplitude'],
                               draws=int(len(gains)), gains_key=key + '_gains', offsets_key=key + '_offsets'))
        metadata = dict(schema=1, metric='Top-1 ADE gain', units='mm', role=role, seed=seed,
                        freeze_sha256=auth[1], bindings_sha256=auth[3], shares=shares,
                        window_order='positive-L_w windows in UTF-8 window_id order',
                        draw_order='score_draws score[1] in original ascending q order; values are not sorted')
        arrays['window_ids_utf8'] = np.frombuffer(json.dumps(windows, ensure_ascii=False).encode('utf-8'), dtype=np.uint8)
        arrays['metadata_utf8'] = np.frombuffer(json.dumps(metadata, ensure_ascii=False, sort_keys=True).encode('utf-8'), dtype=np.uint8)
        buffer = io.BytesIO()
        np.savez(buffer, **arrays)
        body = buffer.getbuffer()
        needed = len(body)
        available = shutil.disk_usage(root).free
        if available - needed < cfg['free_bytes']:
            return dict(status='not_written', reason='insufficient free space for raw gains: available=' + str(available) + '; pending=' + str(needed) + '; threshold=' + str(cfg['free_bytes']))
        success = dict(status='written', path=str(target), bytes=needed, sha256=hashlib.sha256(body).hexdigest())
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name('.' + target.name + '.' + uuid.uuid4().hex + '.tmp')
        with temporary.open('xb') as stream:
            created = True
            stream.write(body)
            stream.flush()
            os.fsync(stream.fileno())
        os.rename(temporary, target)
        temporary = None
        return success
    except Exception as exc:
        reason = type(exc).__name__ + ': ' + str(exc)
        if created and temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except Exception as cleanup:
                reason += '; temporary cleanup failed: ' + type(cleanup).__name__ + ': ' + str(cleanup)
        return dict(status='not_written', reason=reason)


def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir, synthetic_root=None):
    """One independent child per authorized role, one completion receipt even after an exception."""
    receipt = {'role': role, 'seed': seed, 'epsilon': epsilon, 'start': now(), 'opens': 0, 'closes': 0,
               'gets': 0, 'unique_windows': 0, 'status': 'stopped', 'purpose': 'scoring'}
    access, result = None, None
    try:
        cfg, binding, _ = authenticated(*auth_args)
        roles = create_roles(cfg, binding)
        if getattr(roles, 'synthetic', False):
            receipt.update(kind='合成，不是结果', development_h5_opens=0, development_gets=0,
                           identity_scope='synthetic stand-in; no measured development H5 identity')
        windows = roles.roster(seed)
        wanted = [k for k, w in windows.items() if role[0] != 'A' or int(w['L_w']) > 0]
        receipt.update(planned_windows=len(wanted), h5_path=roles.paths['h5'], cache=roles.cache,
                       unlock=roles.seed(seed)['unlock'], unlock_sha256=digest(roles.seed(seed)['unlock']),
                       source_sha256=auth_args[3], freeze_sha256=auth_args[1], driver_sha256=digest(__file__))
        receipt.update(driver_path=str(Path(__file__).resolve()), split=cfg['split'],
                       expected_h5_sha256=cfg['h5_sha256'], inputs=roles.input_identities(seed, epsilon),
                       authorities=cfg.get('access_authorities', []),
                       freeze_path=auth_args[0], freeze_signed_at=freeze_time(auth_args[0]),
                       epsilon_index=None if epsilon is None else AN.EPS.index(epsilon),
                       clock='241 server local clock, explicit UTC offset', products={},
                       product_disposition='A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only' if epsilon is None else 'pending')
        if synthetic_root is not None and role.startswith('A'):
            receipt['product_disposition'] = 'A: synthetic scalar continuation payload and reference in the current preflight attempt'
        write_json(Path(run_dir) / (role + '.draft.json'), receipt)
        access = Access(roles.factory, receipt, wanted, cfg['h5_sha256'] if role == 'A1' else None,
                        Path(run_dir) / (role + '.opened.json'))
        if role.startswith('A'):
            result = roles.search(seed, access, windows)
        elif role.startswith('B'):
            roles.score(seed, epsilon, access)
        else:
            roles.describe(seed, epsilon, access)
        access.finish()
        if epsilon is not None:
            folder = roles.share(seed, epsilon) / ('scoring' if role.startswith('B') else 'desc')
            receipt['products'] = {str(p): digest(p) for p in sorted(folder.iterdir()) if p.is_file()}
        receipt['status'] = 'completed'
    except BaseException as exc:
        receipt['error'] = f'{type(exc).__name__}: {exc}'
    finally:
        if access:
            try:
                access.close()
            except Exception as exc:
                receipt['status'] = 'stopped'
                receipt['close_error' if 'error' in receipt else 'error'] = f'close failed: {exc}'
        if epsilon is not None and 'roles' in locals():
            folder = roles.share(seed, epsilon) / ('scoring' if role.startswith('B') else 'desc')
            try:
                receipt['products'] = {str(p): digest(p) for p in sorted(folder.iterdir()) if p.is_file()} if folder.exists() else {}
            except Exception as exc:
                receipt['product_inventory_error'] = str(exc)
                receipt['status'] = 'stopped'
            receipt['product_disposition'] = 'complete, subject to later reconciliation' if receipt['status'] == 'completed' else 'partial, retained unofficial; do not use'
        receipt['end'] = now()
        try:
            if 'cfg' in locals():
                receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result, cfg, auth_args, synthetic_root=synthetic_root, receipt=receipt)
                if role.startswith('A') and receipt['status'] == 'completed' and 'raw_gains' not in receipt:
                    receipt['raw_gains'] = persist_raw_gains(run_dir, role, seed, roles, cfg, auth_args, synthetic_root=synthetic_root)
        except BaseException as exc:
            receipt['status'] = 'stopped'
            receipt['continuation_error' if 'error' in receipt else 'error'] = 'continuation payload persistence failed: ' + str(exc)
        try:
            atomic_record(Path(run_dir) / (role + '.actual.json'), receipt)
        except OSError as exc:
            if synthetic_root is not None:
                raise
            receipt['status'] = 'stopped'
            receipt['actual_error' if 'error' in receipt else 'error'] = 'actual persistence failed: ' + str(exc)
        send.send((receipt, result))
        send.close()


def child_role(auth_args, create_roles, role, seed, epsilon, run_dir):
    ctx = multiprocessing.get_context('spawn')
    receive, send = ctx.Pipe(duplex=False)
    child = ctx.Process(target=run_role, args=(send, auth_args, create_roles, role, seed, epsilon, run_dir))
    child.start()
    send.close()
    try:
        try:
            receipt, result = receive.recv()
            received = True
        except EOFError:
            received = False
            receipt, result = interrupted_receipt(run_dir, role, seed, epsilon), None
    finally:
        receive.close()
        child.join()
    if child.exitcode:
        verified = False
        if (received and receipt.get('status') == 'completed'
                and receipt.get('role') == role and receipt.get('seed') == seed
                and 'epsilon' in receipt and receipt['epsilon'] == epsilon
                and receipt.get('freeze_sha256') == auth_args[1]
                and receipt.get('source_sha256') == auth_args[3]):
            try:
                actual_digest = digest(Path(run_dir) / (role + '.actual.json'))
                verified = actual_digest == hashlib.sha256(document_bytes(receipt)).hexdigest()
            except (OSError, ValueError, TypeError):
                verified = False
        receipt['child_exitcode'] = child.exitcode
        if not verified:
            receipt.update(status='stopped', error=receipt.get('error', '') + f'; child exit {child.exitcode}')
    return receipt, result


def freeze_time(path):
    text = Path(path).read_text(encoding='utf-8')
    marker = '\n\u0060\u0060\u0060json\n'
    return json.loads(text.split(marker)[1].split('\n\u0060\u0060\u0060')[0]).get('signed_at', 'synthetic / see signed record')




def interrupted_receipt(run_dir, role, seed, epsilon):
    base = Path(run_dir)
    actual = base / (role + '.actual.json')
    if actual.exists():
        return load(actual)
    retained = base / (role + '.interrupted.json')
    if retained.exists():
        return load(retained)
    r = dict(role=role, seed=seed, epsilon=epsilon, opens=None, gets=None, unique_windows=None, closes=None)
    evidence = {}
    for suffix in ('.draft.json', '.opened.json'):
        path = base / (role + suffix)
        if path.exists():
            evidence[path.name] = dict(bytes=path.stat().st_size, sha256=digest(path))
            try:
                r.update(load(path))
            except (ValueError, UnicodeError):
                evidence[path.name]['incomplete_json'] = True
    marker = evidence.get(role + '.opened.json')
    confirmed = marker is not None and not marker.get('incomplete_json')
    r.update(opens=1 if confirmed else None, gets=None, unique_windows=None, closes=None,
             access_uncertain=not confirmed, read_state='已打开，读取数未知' if confirmed else '可能已打开，次数不明',
             error='已打开，读取数未知；读取数 ≤ 计划数' if confirmed else '不确定访问：构造函数可能已打开，缺失完整打开标记',
             status='stopped', end=now(), recovery='preserve evidence; no automatic reopen', recovery_evidence=evidence)
    if not evidence:
        r.update(opens=0, access_uncertain=False, read_state='未打开', error='child exited before any pre-open intent was retained')
    atomic_record(retained, r)
    return r


def verify_products(products):
    for name, sha in products.items():
        checked(name, sha)


def extra_retest(roles, rows):
    valid = [r for r in rows if int(r['L_w']) > 0]
    rho = [dict(r, rho_D=float(r['rho_D'])) for r in valid if r['rho_D'] != '']
    same = sum(int(r['same_a']) for r in valid)
    err = [dict(r, absdJ0=float(r['absdJ0'])) for r in rows]
    return {'headroom_spearman': roles.X.spearman([float(r['H_s']) for r in valid], [float(r['H_t']) for r in valid]),
            'rho_D': mean_band(roles, rho, 'rho_D'), 'rho_excluded': len(valid) - len(rho),
            'same_action': [same, len(valid), same / len(valid) if valid else None],
            'native_abs_change': mean_band(roles, err, 'absdJ0')}


def point_average(values):
    return sum(values) / len(values) if all(AN.finite(x) for x in values) else None


def render(report):
    lines = ['# CL286 noise controls', '', '## Search', ''] + report['search_sentences']
    lines += ['', '## Retest', ''] + report['retest_sentences']
    if report['retest_rule'][0] == 'N2-0':
        lines.append('Retest prerequisite failed or unavailable. Investigate the recorded gate and checkpoint status.')
    numbers = {k: v for k, v in report.items() if k not in ('search_sentences', 'retest_sentences')}
    lines += ['', '## Registered aggregate results', '', '\u0060\u0060\u0060json',
              json.dumps(numbers, ensure_ascii=False, indent=2, allow_nan=False), '\u0060\u0060\u0060', '']
    return '\n'.join(lines)


def cross_output_verified(roles, seed, epsilon, base):
    """Adoption requires the unchanged wrapper's complete promotion and reconciliation evidence."""
    out, staging, src = base / 'out', base / 'staging', roles.seed(seed)
    values = load(out / 'WRAPPER_VALUES.json')
    checks = load(out / 'RUN_CHECKS.json')
    files = values['copied_files']
    if (not files or len(set(files)) != len(files) or any(Path(n).name != n for n in files) or
            set(p.name for p in out.iterdir()) != set(files) | {'WRAPPER_VALUES.json'} or
            set(p.name for p in staging.iterdir()) != set(files)):
        raise ValueError('incomplete CL168 promoted set')
    for name in files:
        if (out / name).is_symlink() or (staging / name).is_symlink() or digest(out / name) != digest(staging / name):
            raise ValueError('CL168 promotion bytes differ')
    m = 3.2495481599264366
    if (values['original'] != dict(path=roles.paths['cross'], sha256=roles.W.CL168_SHA) or
            values['original_rc'] != 0 or checks['reconcile']['ok'] is not True or
            values['m_consistency'] != dict(module_M_MM=m, classify_default_m=m, RUN_CHECKS_m_mm=m, equal=True) or
            checks['checks']['m_mm'] != m or values['staging'] != str(staging) or
            values['replaced']['SEED_S'] != seed or values['replaced']['SEED_T'] != f'{seed}-eps{AN.EPS.index(epsilon)}'):
        raise ValueError('CL168 wrapper reconciliation/identity differs')
    inputs = dict(actions_a=src['actions'], windows_a=src['windows'],
                  actions_b=str(base / 'scoring/actions.csv'), windows_b=str(base / 'scoring/windows.csv'))
    if values['inputs'] != inputs:
        raise ValueError('CL168 wrapper input paths differ')
    for key, path in inputs.items():
        registered = key.replace('_a', '_s').replace('_b', '_t')
        if values['replaced']['REGISTERED'][registered]['value'] != digest(path):
            raise ValueError('CL168 wrapper input digest differs')
    for label, path in ((seed, src['t1']), (f'{seed}-eps{AN.EPS.index(epsilon)}', str(base / 'desc/T1_B1.csv'))):
        if values['replaced']['RECON'][label]['value'] != roles.W.read_t1b1(path)[0]:
            raise ValueError('CL168 wrapper T1 reconciliation differs')
    roles.verify_scores(base)
    roles.cross_guard(src, base)
    return {str(p): digest(p) for p in out.iterdir() if p.is_file()}


def cross_transaction(roles, seed, epsilon, index, directory, identity, continuing, sys_path_baseline):
    base = roles.share(seed, epsilon).resolve()
    checkpoint = Path(directory) / ('cross_' + str(index) + '.completed.json')
    inputs = {str(p): digest(p) for p in list((base / 'scoring').iterdir()) + list((base / 'desc').iterdir()) if p.is_file()}
    src = roles.seed(seed)
    inputs.update({src[k]: digest(src[k]) for k in ('actions', 'windows', 't1')})
    expected = dict(identity, base=str(base), seed=seed, epsilon=epsilon, inputs=inputs)
    history = Path(directory) / ('cross_' + str(index) + '.attempts')
    attempts = sorted(history.glob('*.json'))
    attempt = load(attempts[-1]) if attempts else None
    if attempt and attempt['identity'] != expected:
        raise ValueError('CL168 attempt identity/input digest differs')
    if checkpoint.exists():
        saved = load(checkpoint)
        if not continuing or any(saved.get(k) != v for k, v in identity.items()) or attempt is None or saved['attempt_sha256'] != digest(attempts[-1]):
            raise ValueError('cross continuation identity mismatch')
        verify_products(saved['products'])
        return saved['products']
    occupied = [base / name for name in ('staging', 'authorized-out', 'out') if (base / name).exists()]
    if occupied:
        if not continuing or attempt is None:
            raise ValueError('CL168 output has no owned continuation attempt')
        try:
            products = cross_output_verified(roles, seed, epsilon, base)
        except (ValueError, KeyError, FileNotFoundError, json.JSONDecodeError):
            archive = base / 'cross_attempt_history' / (str(time.time_ns()) + '-' + uuid.uuid4().hex)
            if not archive.resolve().is_relative_to(base) or any(p.is_symlink() or not p.resolve().is_relative_to(base) for p in occupied):
                raise ValueError('CL168 archival target outside this task')
            archive.mkdir(parents=True)
            atomic_record(archive / 'attempt.json', attempt)
            for path in occupied:
                os.rename(path, archive / path.name)
        else:
            atomic_record(checkpoint, dict(identity, products=products, attempt_sha256=digest(attempts[-1]), adopted=True))
            return products
    generation = len(attempts) + 1
    attempt_path = history / ('%04d.json' % generation)
    atomic_record(attempt_path, dict(identity=expected, generation=generation, started=now()))
    try:
        roles.cross(seed, epsilon)
    finally:
        sys.path[:] = sys_path_baseline
    products = cross_output_verified(roles, seed, epsilon, base)
    atomic_record(checkpoint, dict(identity, products=products, attempt_sha256=digest(attempt_path), adopted=False))
    return products


def run_truth_stage(auth_args, run_dir, journal, create_roles=Roles, worker=child_role, continuing=False, session=None):
    """Completed roles are recovered from durable scalar state; an incomplete open is never repeated."""
    run_dir = Path(run_dir)
    if session is None and not continuing:
        run_dir.mkdir(exist_ok=False, parents=False)
    elif not run_dir.is_dir():
        raise ValueError('continuation run directory missing')
    receipts, provenance, stage = [], {}, 'authenticate'
    try:
        cfg, binding, manifest = authenticated(*auth_args)
        if create_roles is Roles:
            if run_dir.resolve() != Path(cfg['paths']['run']).resolve() or cfg['split'] != 'dev':
                raise ValueError('unexpected production run path or split')
            if Path(sys.executable).resolve() != Path(cfg['launch']['python']).resolve():
                raise ValueError('unexpected production interpreter')
            resolved(AN, Path(__file__).with_name('cl286_analysis.py'))
        require_role_capacity(run_dir, cfg)
        roles = create_roles(cfg, binding)
        sys_path_baseline = tuple(sys.path)
        identity = dict(freeze_sha256=auth_args[1], bindings_sha256=auth_args[3])
        prepared = run_dir / 'prepared.json'
        if continuing:
            if prepared.exists() and load(prepared) != identity:
                raise ValueError('prepared continuation identity missing or different')
            if not prepared.exists():
                no_role_attempt(run_dir, run_identity(auth_args, 'truth_run_01', False))
                roles.prepare()
                roles.late_checks()
                atomic_record(prepared, identity)
            reject_incomplete_open(run_dir)
            for item in binding['files'].values():
                checked(item['path'], item['sha256'])
        else:
            roles.prepare()
            roles.late_checks()
            atomic_record(prepared, identity)
        roster = roles.roster(AN.SEEDS[0])
        db = AN.DayBundle(roles.SI, roles.city, [r['vehicle_day'] for r in roster.values()])
        gate = load(checked(cfg['gate_v']['path'], cfg['gate_v']['sha256']))
        V_ok = gate['passed'] is True and gate['unequal_shards'] == 0
        provenance = dict(binding['files'])
        by_role = {}
        def run(role, seed, eps=None):
            nonlocal stage
            stage = f'{role} {seed} {eps}'
            actual = run_dir / (role + '.actual.json')
            recovered = continuing and actual.exists()
            if recovered:
                receipt, result = load(actual), None
                if receipt.get('status') != 'completed' or receipt.get('freeze_sha256') != auth_args[1] or receipt.get('source_sha256') != auth_args[3]:
                    raise ValueError('role is not a completed receipt of this freeze; no automatic reopen: ' + role)
                reference = load(run_dir / (role + '.result.json'))
                checked(reference['path'], receipt['resume_result_sha256'])
                verify_products(receipt.get('products', {}))
            else:
                require_role_capacity(run_dir, cfg)
                if any((run_dir / (role + suffix)).exists() for suffix in ('.opened.json', '.actual.json', '.draft.json')):
                    raise ValueError('existing role evidence forbids an automatic reopen: ' + role)
                sys.path[:] = sys_path_baseline
                receipt, result = worker(auth_args, create_roles, role, seed, eps, run_dir)
                if receipt['status'] == 'completed' and receipt.get('child_exitcode'):
                    # Recovery reads actual before exchanging the previously published payload.
                    atomic_record(actual, receipt, replace=True)
            receipts.append(receipt)
            if receipt.get('access_uncertain'):
                receipt.setdefault('freeze_sha256', auth_args[1])
                receipt.setdefault('source_sha256', auth_args[3])
            if receipt['opens'] or receipt.get('access_uncertain'):
                acknowledged = run_dir / (role + '.acknowledged.json')
                if recovered and acknowledged.exists() and not isinstance(journal, FileJournal):
                    receipt['log'] = load(acknowledged)['acknowledgement']
                else:
                    receipt['log'] = journal(receipt)
                if receipt['status'] == 'completed':
                    atomic_record(acknowledged, dict(identity, role=role, acknowledgement=receipt['log']))
            if receipt['status'] != 'completed':
                raise ValueError(receipt.get('error', 'child failed'))
            if recovered:
                result = recover_role_result(run_dir, receipt, cfg, auth_args)
            by_role[role] = receipt
            return result
        search, shares, extras = {}, {}, {}
        for index, seed in enumerate(AN.SEEDS, 1):
            rows = run('A' + str(index), seed)
            search[seed] = search_summary(roles, seed, rows, db)
        for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
            run('B' + str(index), seed, eps)
            verify_products(by_role['B' + str(index)]['products'])
            run('C' + str(index), seed, eps)
            verify_products(by_role['C' + str(index)]['products'])
            stage = f'CL168 {seed} {eps}'
            base = roles.share(seed, eps)
            products = cross_transaction(roles, seed, eps, index, run_dir, identity, continuing, sys_path_baseline)
            provenance[stage] = products
            for r in ('B', 'C'):
                provenance[r + str(index)] = by_role[r + str(index)]['products']
        stage = 'authenticated scalar reporting'
        for item in binding['files'].values():
            checked(item['path'], item['sha256'])
        for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
            base = roles.share(seed, eps)
            verify_products(provenance[f'CL168 {seed} {eps}'])
            verify_products(provenance['B' + str(index)])
            rt = list(csv_rows(base / 'out/window_cross.csv'))
            shares[seed, eps] = {'retest': rt, 'windows': csv_rows(base / 'scoring/windows.csv'),
                                 'actions': csv_rows(base / 'scoring/actions.csv')}
            extras[seed, eps] = extra_retest(roles, rt)
        pairs = {pair: list(csv_rows(binding[key])) for key, pair in zip(('p12', 'p13', 'p23'),
                 ((AN.SEEDS[0], AN.SEEDS[1]), (AN.SEEDS[0], AN.SEEDS[2]), (AN.SEEDS[1], AN.SEEDS[2])))}
        report = AN.report_noise_controls(roles.D, roles.ES, db, pairs, shares, search, V_ok, provenance)
        for (s, e), extra in extras.items():
            entry = report['retest'][s][str(e)]
            entry.update(extra)
            t = report['retest'][s]['0.1']['T']['point']
            r = entry['R']['point']
            entry.update({'1−R': None if r is None else 1 - r, 'R−T': None if r is None or t is None else r - t})
        avg = {}
        for m in AN.METHODS:
            avg[m] = {}
            for amp in roles.F.AMPS[m]:
                group = [search[s][m][str(amp)] for s in AN.SEEDS]
                avg[m][str(amp)] = {k: point_average([g[k]['point'] for g in group]) for k in ('rho','P','mean','worst','P32')}
                avg[m][str(amp)]['spearman'] = point_average([g['spearman'] for g in group])
        for e in AN.EPS:
            group = [report['retest'][s][str(e)] for s in AN.SEEDS]
            avg['N2 at ' + str(e)] = {k: point_average([g[k]['point'] for g in group]) for k in ('R','rho_D','native_abs_change')}
            avg['N2 at ' + str(e)].update(headroom_spearman=point_average([g['headroom_spearman'] for g in group]),
                                          same_action=point_average([g['same_action'][2] for g in group]))
        report['three_seed_point_means'] = avg
        report['accesses'] = [{k: v for k, v in r.items() if k != 'last_window'} for r in receipts]
        replace_report(run_dir / 'REPORT_CL286.md', render(report))
        return report
    except BaseException as exc:
        replace_report(run_dir / 'STOP_REPORT_CL286.md', f'# CL286 stop\n\nStage {stage}\n\n{type(exc).__name__}: {exc}\n\n' +
                 json.dumps([{k: r.get(k) for k in ('role','seed','epsilon','opens','gets','closes','status','read_state','error')} for r in receipts], ensure_ascii=False) +
                 '\n\nPreserve all *.draft.json, *.opened.json, *.actual.json, *.interrupted.json, '
                 '*.result.json, journal/, *.acknowledged.json and DATA/continuation/ when freeing space.\n')
        raise


def remote_journal(receipt, session):
    return FileJournal(session)(receipt)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    for n in ('freeze','freeze-sha','bindings','bindings-sha'):
        ap.add_argument('--' + n, required=True)
    ap.add_argument('--preflight', action='store_true')
    ap.add_argument('--preflight-id')
    ap.add_argument('--run-id')
    ap.add_argument('--continue', dest='continue_id')
    ap.add_argument('--request')
    ap.add_argument('--journal-sha')
    ap.add_argument('--transport-op', choices=('launch', 'poll', 'ack', 'reconcile'))
    ap.add_argument('--request-json')
    args = ap.parse_args(argv)
    auth = (args.freeze, args.freeze_sha, args.bindings, args.bindings_sha)
    from cl286_preflight import assert_clean_environment, run_preflight
    assert_clean_environment()
    cfg, _, _ = authenticated(*auth)
    transport_config(cfg)
    if args.transport_op:
        request = json.loads(base64.b64decode(args.request_json, validate=True))
        print('CL286_RPC ' + json.dumps(transport_operation(auth, cfg, args.transport_op, request), ensure_ascii=True))
        return 0
    run_id = args.continue_id or args.run_id or args.preflight_id or 'truth_run_01'
    try:
        with RunSession(auth, cfg, run_id, args.preflight, bool(args.continue_id), args.request, args.journal_sha) as session:
            journal = FileJournal(session)
            if args.preflight:
                run_preflight(auth, run_id, destination=session.directory, journal=journal.preflight,
                              continuing=bool(args.continue_id), session=session)
            else:
                run_truth_stage(auth, session.directory, journal, continuing=bool(args.continue_id), session=session)
        return 0
    except BaseException as exc:
        import traceback
        traceback.print_exc()
        return 75 if getattr(exc, 'training_pause', False) else 1


if __name__ == '__main__':
    sys.exit(main())
