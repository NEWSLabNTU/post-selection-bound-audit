#!/usr/bin/env python3
"""CL v0.94 entry side of ledger direction A.  This is an interface: the ledger itself is not changed by this task.

One run identity + one fresh output root = one reservation in stage autobot_training, made before the first byte:
reserve once, authorize_write ahead of each save and each log chunk, then commit the whole root on success or hold it on
failure.  close_held runs later from outside the process, after exit is proved (LEDGER_ADAPTATION_PLAN_A.md).

Three things are absent on purpose: no extend call (a shortage is a stop, 13:38 point 1), no way to name another stage, no
way to continue an existing reservation (a resume gets a new identity, root and reservation, 23:14 and 23:20).

CL v0.99 rev10, formal branch: the formal run application takes the place of the test application, and the stage must hold the
cap the formal config and its application name (formal_stage_cap_bytes).  The stage is still autobot_training: whether formal
training needs a stage or cap of its own is a ledger change for its own ruling, and nothing here makes or changes a stage."""
import json
import os
import re
import socket

from entry_budget import BudgetStop, LedgerNotClosed, tree_allocated_bytes

STAGE_NAME = 'wayformer_training'  # CL471
STAGE_TEST_CAP_BYTES = 17_179_869_184  # 16 GiB, 13:38 point 1: a limit chosen for the test stage, not a size estimate
COMPONENT = 'training_run'
RPC_TIMEOUT_SECONDS = 60
TERMINAL_STATES = ('COMMITTED', 'CLOSED_RESIDUAL')
BOOT_ID_RE = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')
NAMESPACE_RE = re.compile(r'^pid:\[[0-9]+\]$')


class IdentityUnavailable(BudgetStop):
    """The worker cannot state who it is, so nobody could later prove it exited.  Raised before the reservation exists."""


class LedgerRpcError(RuntimeError):
    def __init__(self, code, message):
        super().__init__('%s: %s' % (code, message))
        self.code = code


class SocketRpc:
    """Same wire form as the bound ledger_client.py (b048aabe...): one JSON line per connection."""

    def __init__(self, endpoint):
        self.endpoint = dict(endpoint)

    def __call__(self, op, **payload):
        kind = self.endpoint['kind']
        if kind == 'unix':
            sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            target = str(self.endpoint['path'])
        else:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            target = (str(self.endpoint['host']), int(self.endpoint['port']))
        sock.settimeout(RPC_TIMEOUT_SECONDS)
        try:
            sock.connect(target)
            sock.sendall((json.dumps(dict(payload, op=op), sort_keys=True) + '\n').encode('utf-8'))
            with sock.makefile('rb') as handle:
                response = json.loads(handle.readline(1 << 20).decode('utf-8'))
        finally:
            sock.close()
        if not response.get('ok'):
            error = response.get('error', {})
            raise LedgerRpcError(str(error.get('code', 'UNKNOWN')), str(error.get('message', '')))
        return dict(response['result'])


def check_stage(status, stage_name=STAGE_NAME, cap_bytes=STAGE_TEST_CAP_BYTES):
    """The running ledger must already hold this stage at exactly this cap.  An undeployed ledger refuses here."""
    stage = (status.get('stages') or {}).get(stage_name)
    if stage is None:
        raise LedgerNotClosed('the ledger has no stage %s: the adaptation is not deployed' % stage_name)
    if stage.get('cap_bytes') != cap_bytes:
        raise LedgerNotClosed('stage %s cap is %r, the ruled test cap is %d' % (stage_name, stage.get('cap_bytes'), cap_bytes))
    return stage


def check_application(application, status, identity, output_root, reservation_bytes, cap_bytes=STAGE_TEST_CAP_BYTES, cap_key='stage_test_cap_bytes'):
    """Stage billing + open reservations + every approved run not started yet <= the one shared cap.

    The application lists all test runs once; 16 GiB is never granted per run.  A shortage is a stop, with no extension and
    no deletion.  Returns the arithmetic so the run record can show it."""
    if application.get('stage_name') != STAGE_NAME or application.get(cap_key) != cap_bytes:
        raise BudgetStop('the test application names another stage or cap')
    rows = application.get('runs')
    if not isinstance(rows, list) or not rows:
        raise BudgetStop('the test application lists no runs')
    identities = [r.get('run_identity') for r in rows]
    if len(set(identities)) != len(identities):
        raise BudgetStop('a run identity repeats in the test application')
    roots = [os.path.normcase(os.path.abspath(str(r.get('output_dir')))) for r in rows]
    if len(set(roots)) != len(roots):
        raise BudgetStop('an output root repeats in the test application')
    mine = [r for r in rows if r.get('run_identity') == identity]
    if len(mine) != 1:
        raise BudgetStop('run identity %r is not in the test application' % (identity,))
    if os.path.normcase(os.path.abspath(str(mine[0].get('output_dir')))) != os.path.normcase(os.path.abspath(output_root)):
        raise BudgetStop('output root differs from the test application')
    if mine[0].get('budget_reservation_bytes') != reservation_bytes:
        raise BudgetStop('reservation differs from the test application')
    stage = check_stage(status, STAGE_NAME, cap_bytes)
    known = {r.get('task_id') for r in status.get('reservations') or []}
    if task_id_for(identity) in known:
        raise BudgetStop('run identity %r already has a reservation: a run never reuses one' % (identity,))
    not_started = sum(r['budget_reservation_bytes'] for r in rows if task_id_for(r['run_identity']) not in known)
    total = stage['committed_bytes'] + stage['reserved_bytes'] + stage.get('fixed_overhead_bytes', 0) + not_started
    result = {'committed_bytes': stage['committed_bytes'], 'reserved_bytes': stage['reserved_bytes'],
              'fixed_overhead_bytes': stage.get('fixed_overhead_bytes', 0), 'approved_not_started_bytes': not_started,
              'total_bytes': total, 'cap_bytes': cap_bytes}
    if total > cap_bytes:
        raise BudgetStop('stage total exceeds the shared cap: %s' % json.dumps(result, sort_keys=True))
    return result


def task_id_for(identity):
    return '%s:%s' % (STAGE_NAME, identity)


def parent_state(status, root):
    """A parent root must be settled; an ACTIVE or HELD one is refused, and being settled proves nothing about its files."""
    wanted = os.path.normcase(os.path.abspath(root))
    states = [r.get('state') for r in status.get('reservations') or []
              if os.path.normcase(os.path.abspath(str(r.get('output_root')))) == wanted]
    if len(states) != 1 or states[0] not in TERMINAL_STATES:
        raise BudgetStop('parent root %s is in ledger state %s, not one settled reservation' % (root, states))
    return states[0]


class TrainingLedgerBackend:
    """Backend for BudgetGuard.  Ledger refusals become BudgetStop; nothing here retries, extends or deletes."""

    fixture_only = False

    def __init__(self, rpc, identity, output_root, reservation_bytes, application=None, identity_reader=None, cap_bytes=STAGE_TEST_CAP_BYTES,
                 cap_key='stage_test_cap_bytes'):
        self.rpc = rpc
        self.cap_bytes, self.cap_key = cap_bytes, cap_key
        self.identity = identity
        self.output_root = os.path.abspath(output_root)
        self.reservation_bytes = reservation_bytes
        self.application = application
        self.identity_reader = identity_reader
        self.token = None
        self.task_id = task_id_for(identity)
        self.high_water = 0

    def _call(self, op, **payload):
        try:
            return self.rpc(op, **payload)
        except LedgerRpcError as exc:
            raise BudgetStop('ledger %s refused: %s' % (op, exc))

    def status(self):
        return self._call('status')

    def open_run(self):
        """Once only.  The root must not exist yet: never a root that was written before, whatever its state."""
        if self.token is not None:
            raise BudgetStop('this backend already holds a reservation')
        if os.path.lexists(self.output_root):
            raise BudgetStop('output root already exists: %s' % self.output_root)
        worker = (self.identity_reader or read_worker_identity)()  # this process, the worker, ahead of the reservation
        status = self.status()
        check_stage(status, STAGE_NAME, self.cap_bytes)
        arithmetic = None
        if self.application is not None:
            arithmetic = check_application(self.application, status, self.identity, self.output_root, self.reservation_bytes, self.cap_bytes, self.cap_key)
        result = self._call('reserve', task_id=self.task_id, stage=STAGE_NAME, component=COMPONENT,
                            output_root=self.output_root, bytes_requested=self.reservation_bytes)
        self.token = result['token']
        return dict(worker, token=self.token, task_id=self.task_id, stage=STAGE_NAME, reserved_bytes=self.reservation_bytes,
                    application_arithmetic=arithmetic)

    def used_allocated_bytes(self):
        """Never below an earlier reading: the ledger refuses a shrinking count, and a filesystem may release preallocated blocks."""
        self.high_water = max(self.high_water, tree_allocated_bytes(self.output_root))
        return self.high_water

    def global_free_bytes(self):
        return self.status()['current_free_bytes']

    def global_inflight_unwritten_bytes(self):
        """Everybody's unwritten reservations except this run's own, which the guard's `needed` already covers."""
        status = self.status()
        own = [r for r in status['reservations'] if r.get('token') == self.token]
        mine = sum(max(r['reserved_bytes'] - r['actual_written_bytes'], 0) for r in own)
        return status['inflight_unwritten_bytes'] - mine

    def file_sizes(self, path):
        stat = os.stat(path)
        blocks = getattr(stat, 'st_blocks', None)
        return stat.st_size, int(blocks * 512) if blocks is not None else stat.st_size

    def authorize(self, used, upcoming):
        """ExtensionRequired and DiskRejected both arrive as a stop: there is no extend path in this file."""
        self._call('authorize_write', token=self.token, actual_written_bytes=used, next_write_bytes=upcoming)

    def settle_success(self, sha256=None):
        """Whole-root commit.  COMMITTED is billing only; it is no acceptance of anything inside."""
        actual = self.used_allocated_bytes()
        return self._call('commit', token=self.token, actual_allocated_bytes=actual, artifact_path=self.output_root, sha256=sha256)

    def settle_failure(self, reason):
        """HELD keeps the whole reservation counted until close_held proves exit from outside this process."""
        if self.token is None:
            return {'state': 'NOT_RESERVED'}
        return self._call('hold', token=self.token, actual_written_bytes=self.used_allocated_bytes(), reason=str(reason)[:500])


def read_namespace_identity(proc_root='/proc'):
    """The boot and PID namespace this process sees; a PID and start time only compare inside the same pair.  Unreadable raises."""
    try:
        with open(os.path.join(proc_root, 'sys', 'kernel', 'random', 'boot_id'), encoding='utf-8') as handle:
            boot_id = handle.read().strip()
        namespace = os.readlink(os.path.join(proc_root, 'self', 'ns', 'pid'))
    except (OSError, UnicodeDecodeError, NotImplementedError, ValueError) as exc:
        raise IdentityUnavailable('boot or PID namespace identity unreadable: %s' % type(exc).__name__)
    if not BOOT_ID_RE.match(boot_id) or not NAMESPACE_RE.match(namespace):
        raise IdentityUnavailable('boot or PID namespace identity has an unexpected form')
    return {'boot_id': boot_id, 'pid_namespace': namespace}


def read_worker_identity(proc_root='/proc'):
    """The calling process's own identity.  Never passed in and never taken from the launcher's record."""
    pid = os.getpid()
    try:
        with open(os.path.join(proc_root, str(pid), 'stat'), encoding='utf-8') as handle:
            raw = handle.read()
        ticks = int(raw[raw.rfind(')') + 2:].split()[19])
    except (OSError, UnicodeDecodeError, ValueError, IndexError) as exc:
        raise IdentityUnavailable('start identity unreadable: %s' % type(exc).__name__)
    names = read_namespace_identity(proc_root)
    return {'worker_pid': pid, 'worker_start_ticks': ticks, 'worker_boot_id': names['boot_id'], 'worker_pid_namespace': names['pid_namespace']}


def load_application(binding):
    with open(binding['path'], 'rb') as handle:
        data = handle.read()
    import hashlib
    if hashlib.sha256(data).hexdigest() != binding['sha256']:
        raise BudgetStop('test application SHA differs')
    return json.loads(data.decode('utf-8'))


APPLICATION_ROW_FIELDS = ('devices', 'budget_reservation_bytes', 'budget_save_hard_limit_bytes', 'budget_log_reserve_bytes',
                          'budget_recovery_copy_reserve_bytes', 'budget_failure_retention_reserve_bytes', 'budget_verification_reserve_bytes')


def check_application_row(application, values):
    """The config must say what the application row says: the bound GPU id, the reservation, its sub-reserves and the save limit."""
    rows = [r for r in application.get('runs') or [] if r.get('run_identity') == values['run_identity']]
    if len(rows) != 1:
        raise BudgetStop('run identity %r is not once in the test application' % (values['run_identity'],))
    differs = [k for k in APPLICATION_ROW_FIELDS if k not in rows[0] or rows[0][k] != values[k]]
    if differs:
        raise BudgetStop('config differs from its test application row: %s' % differs)


FORMAL_APPLICATION_SCHEMA = 'cl99-formal-run-application-v1'
FORMAL_ROW_FIELDS = APPLICATION_ROW_FIELDS + ('output_dir', 'controlled_stop', 'load_num_workers', 'gpu_allocator_limit_mib', 'seed')


def load_formal_application(values):
    """The formal run application, by its bound SHA: the one thing that opens the formal branch (CL v0.99 section 1.1)."""
    application = load_application(values['formal_run_application'])
    problems = []
    if application.get('schema') != FORMAL_APPLICATION_SCHEMA:
        problems.append('schema %r' % (application.get('schema'),))
    if application.get('stage_name') != STAGE_NAME or application.get('formal_stage_cap_bytes') != values['formal_stage_cap_bytes']:
        problems.append('stage %r cap %r, the config says %s %r' % (application.get('stage_name'), application.get('formal_stage_cap_bytes'),
                                                                    STAGE_NAME, values['formal_stage_cap_bytes']))
    rows = [r for r in application.get('runs') or [] if r.get('run_identity') == values['run_identity']]
    if len(rows) != 1:
        problems.append('run identity %r is not once in the formal run application' % (values['run_identity'],))
    else:
        differs = [k for k in FORMAL_ROW_FIELDS if k not in rows[0] or rows[0][k] != values[k]]
        if differs:
            problems.append('config differs from its formal application row: %s' % differs)
    if problems:
        raise BudgetStop('formal run application: %s' % '; '.join(problems))
    return application


def backend_from_values(values):
    """Every value comes from the approved configuration; the endpoint is never guessed."""
    import entry_config
    if entry_config.is_formal_branch(values):
        application = load_formal_application(values)
        return TrainingLedgerBackend(SocketRpc(values['ledger_endpoint']), values['run_identity'], values['output_dir'],
                                     values['budget_reservation_bytes'], application, cap_bytes=values['formal_stage_cap_bytes'],
                                     cap_key='formal_stage_cap_bytes')
    application = load_application(values['test_application'])
    check_application_row(application, values)
    return TrainingLedgerBackend(SocketRpc(values['ledger_endpoint']), values['run_identity'], values['output_dir'],
                                 values['budget_reservation_bytes'], application)
