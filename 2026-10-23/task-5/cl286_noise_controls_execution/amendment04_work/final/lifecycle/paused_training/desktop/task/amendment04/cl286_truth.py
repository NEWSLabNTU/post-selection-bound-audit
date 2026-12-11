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


def replace_report(path, body):
    path = Path(path)
    if path.exists():
        prior = path.read_bytes()
        atomic_bytes(path.parent / 'report_history' / (path.stem + '.' + hashlib.sha256(prior).hexdigest() + path.suffix), prior)
    atomic_bytes(path, body.encode('utf-8'), replace=True)


def persist_role_result(directory, role, result):
    """Only the already-reduced scalar IPC payload is retained, never truth/trajectory arrays."""
    rows = []
    if result is not None:
        fields = {'P', 'mean', 'worst', 'P32', 'n', 'window_id', 'vehicle_day', 'recording_id', 'L_w', 'H'}
        for (method, index), values in result.items():
            if method not in AN.METHODS or type(index) is not int or any(set(v) != fields for v in values):
                raise ValueError('invalid scalar-only continuation payload')
            rows.append(dict(method=method, index=index, values=values))
    return atomic_record(Path(directory) / (role + '.result.json'), dict(schema=1, role=role, rows=rows, is_none=result is None))


def recover_role_result(directory, receipt):
    path = checked(Path(directory) / (receipt['role'] + '.result.json'), receipt['resume_result_sha256'])
    value = load(path)
    if value['schema'] != 1 or value['role'] != receipt['role']:
        raise ValueError('continuation payload identity mismatch')
    return None if value['is_none'] else {(r['method'], r['index']): r['values'] for r in value['rows']}


def process_identity(pid):
    """Read-only identity, including start ticks so a reused PID is not our process."""
    try:
        row = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
        return dict(pid=int(pid), process_group=int(row[2]), start_ticks=row[19], state=row[0],
                    boot_id=Path('/proc/sys/kernel/random/boot_id').read_text().strip())
    except FileNotFoundError:
        return None


def same_process(record):
    actual = process_identity(record['pid'])
    return actual is not None and actual['state'] != 'Z' and all(
        actual[key] == record[key] for key in ('pid', 'start_ticks', 'boot_id'))


def group_present(record):
    # Signal zero only queries this run's recorded process group; no process is signalled.
    try:
        os.killpg(record['process_group'], 0)
        return True
    except ProcessLookupError:
        return False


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
    for marker in Path(directory).glob('*.opened.json'):
        if not marker.with_name(marker.name.replace('.opened.json', '.actual.json')).exists():
            raise ValueError('opened role has no actual receipt; no automatic reopen: ' + marker.name)


class RunSession:
    """A process-held lock and append-only launch history surround one execution attempt."""
    def __init__(self, auth, cfg, run_id, preflight, continuing=False, request=None, journal_sha=None):
        self.directory = run_directory(cfg, run_id, preflight)
        self.identity = run_identity(auth, run_id, preflight)
        self.transport = transport_config(cfg)
        self.continuing, self.request, self.journal_sha = continuing, request, journal_sha
        self.phase, self.error = 'starting', None
        self.done = threading.Event()

    def __enter__(self):
        import fcntl
        self.directory.mkdir(parents=True, exist_ok=True)
        self.lock = (self.directory / 'run.lock').open('a+b')
        try:
            fcntl.flock(self.lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            previous = load(self.directory / 'launch.json') if (self.directory / 'launch.json').exists() else None
            if self.continuing:
                if previous is None or any(previous[k] != v for k, v in self.identity.items()):
                    raise ValueError('continue identity differs or launch record missing')
                if same_process(previous) or group_present(previous):
                    raise ValueError('original run or its child process group is still alive')
                if self.identity['mode'] == 'truth':
                    reject_incomplete_open(self.directory)
                terminal = self.directory / 'terminal.json'
                if terminal.exists() and load(terminal)['status'] not in ('interrupted', 'paused_training'):
                    raise ValueError('completed/failed run cannot continue; inspect or attach instead')
                self.journal_sha = previous.get('journal_sha256')
            elif previous is not None:
                raise ValueError('run directory already launched; use attach or reviewed continue')
            self.generation = previous['generation'] + 1 if previous else 1
            self.launch = dict(self.identity, **process_identity(os.getpid()), generation=self.generation,
                               started=now(), request=self.request, journal_sha256=self.journal_sha)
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
        status = 'completed' if error is None else ('paused_training' if getattr(error, 'training_pause', False) else 'failed')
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
                raise TimeoutError('24-hour acknowledgement deadline expired: ' + stem)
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
        if continuing:
            prior = load(directory / 'launch.json')
            if any(prior[k] != v for k, v in expected.items()) or same_process(prior) or group_present(prior):
                raise ValueError('continue requires the same identity and no living run/group')
            if not preflight:
                reject_incomplete_open(directory)
        else:
            directory.mkdir(parents=True, exist_ok=False)
        nonce = request['request']
        if not re.fullmatch('[a-f0-9]{32}', nonce):
            raise ValueError('invalid launch request')
        atomic_record(directory / 'launch_requests' / (nonce + '.json'), dict(expected, at=now(), request=request))
        argv = detached_argv(auth, run_id, preflight, continuing, nonce, request.get('journal_sha256'))
        command = shlex.join(['setsid', 'nohup', 'env', 'OPENBLAS_NUM_THREADS=1', 'OMP_NUM_THREADS=1',
                              'MKL_NUM_THREADS=1', 'nice', '-n', '19'] + argv)
        command += ' >> ' + shlex.quote(str(directory / 'run.log')) + ' 2>&1 < /dev/null & echo $!'
        child = subprocess.run(['/bin/sh', '-c', command], capture_output=True, text=True, timeout=10, check=True)
        return dict(expected, launched_pid=int(child.stdout.strip()), request=nonce)
    if not directory.exists():
        return dict(expected, state='absent', receipts=[])
    launch = load(directory / 'launch.json') if (directory / 'launch.json').exists() else None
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
    if operation != 'poll':
        raise ValueError('unknown transport operation')
    records = []
    for path in sorted((directory / 'journal').glob('*.receipt.json')):
        stem = path.name[:-len('.receipt.json')]
        ack_path = path.with_name(stem + '.ack.json')
        records.append(dict(stem=stem, receipt=load(path), ack=load(ack_path) if ack_path.exists() else None))
    terminal = load(directory / 'terminal.json') if (directory / 'terminal.json').exists() else None
    if terminal and (not launch or terminal['generation'] != launch['generation']):
        terminal = None
    return dict(expected, state='running' if launch and same_process(launch) else 'starting' if launch is None else 'exited',
                launch=launch, heartbeat=load(directory / 'heartbeat.json') if (directory / 'heartbeat.json').exists() else None,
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


def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir):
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
                       product_disposition='A: no files; aggregates only in final report' if epsilon is None else 'pending')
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
                receipt.update(status='stopped', error=f'close failed: {exc}')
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
            receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result)
        except BaseException as exc:
            receipt.update(status='stopped', error='continuation payload persistence failed: ' + str(exc))
        atomic_record(Path(run_dir) / (role + '.actual.json'), receipt)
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
        except EOFError:
            receipt, result = interrupted_receipt(run_dir, role, seed, epsilon), None
    finally:
        receive.close()
        child.join()
    if child.exitcode:
        receipt.update(status='stopped', child_exitcode=child.exitcode,
                       error=receipt.get('error', '') + f'; child exit {child.exitcode}')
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
    draft = base / (role + '.draft.json')
    r = load(draft) if draft.exists() else dict(role=role, seed=seed, epsilon=epsilon, opens=0, gets=0, unique_windows=0, closes=0)
    marker = base / (role + '.opened.json')
    if marker.exists():
        r.update(load(marker))
        r.update(gets=None, unique_windows=None, closes=None,
                 error='已打开，读取数未知；读取数 ≤ 计划数', read_state='已打开，读取数未知')
    else:
        r.update(opens=0, error='未打开：只有草稿或无已打开标记', read_state='未打开')
    r.update(status='stopped', end=now(), recovery='preserve evidence; no automatic reopen')
    write_json(base / (role + '.interrupted.json'), r)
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
        roles = create_roles(cfg, binding)
        identity = dict(freeze_sha256=auth_args[1], bindings_sha256=auth_args[3])
        prepared = run_dir / 'prepared.json'
        if continuing:
            if not prepared.exists() or load(prepared) != identity:
                raise ValueError('prepared continuation identity missing or different')
            for marker in run_dir.glob('*.opened.json'):
                if not marker.with_name(marker.name.replace('.opened.json', '.actual.json')).exists():
                    raise ValueError('opened role has no actual receipt; no automatic reopen: ' + marker.name)
            for item in binding['files'].values():
                checked(item['path'], item['sha256'])
        else:
            roles.prepare()
            roles.late_checks()
            atomic_record(prepared, identity)
        if shutil.disk_usage(run_dir).free < cfg['free_bytes']:
            raise ValueError('insufficient free space before truth access')
        roster = roles.roster(AN.SEEDS[0])
        db = AN.DayBundle(roles.SI, roles.city, [r['vehicle_day'] for r in roster.values()])
        gate = load(checked(cfg['gate_v']['path'], cfg['gate_v']['sha256']))
        V_ok = gate['passed'] is True and gate['unequal_shards'] == 0
        provenance = dict(binding['files'])
        by_role = {}
        def run(role, seed, eps=None):
            nonlocal stage
            stage = f'{role} {seed} {eps}'
            if shutil.disk_usage(run_dir).free < cfg['free_bytes']:
                raise ValueError('insufficient free space')
            actual = run_dir / (role + '.actual.json')
            recovered = continuing and actual.exists()
            if recovered:
                receipt, result = load(actual), None
                if receipt.get('status') != 'completed' or receipt.get('freeze_sha256') != auth_args[1] or receipt.get('source_sha256') != auth_args[3]:
                    raise ValueError('role is not a completed receipt of this freeze; no automatic reopen: ' + role)
                checked(run_dir / (role + '.result.json'), receipt['resume_result_sha256'])
                verify_products(receipt.get('products', {}))
            else:
                if any((run_dir / (role + suffix)).exists() for suffix in ('.opened.json', '.actual.json', '.draft.json')):
                    raise ValueError('existing role evidence forbids an automatic reopen: ' + role)
                receipt, result = worker(auth_args, create_roles, role, seed, eps, run_dir)
            receipts.append(receipt)
            if receipt['opens']:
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
                result = recover_role_result(run_dir, receipt)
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
            checkpoint = run_dir / ('cross_' + str(index) + '.completed.json')
            if continuing and checkpoint.exists():
                saved = load(checkpoint)
                if any(saved[k] != v for k, v in identity.items()):
                    raise ValueError('cross continuation identity mismatch')
                products = saved['products']
                verify_products(products)
            else:
                roles.cross(seed, eps)
                products = {str(p): digest(p) for p in (base / 'out').iterdir() if p.is_file()}
                atomic_record(checkpoint, dict(identity, products=products))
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
                 json.dumps([{k: r.get(k) for k in ('role','seed','epsilon','opens','gets','closes','status','read_state','error')} for r in receipts], ensure_ascii=False))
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
    ap.add_argument('--transport-op', choices=('launch', 'poll', 'ack'))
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
