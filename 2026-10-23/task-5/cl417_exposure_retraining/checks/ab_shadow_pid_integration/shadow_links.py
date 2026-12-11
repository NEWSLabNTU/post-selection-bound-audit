"""Reviewable CL417 shadow identity and supervisor links. No I/O or launch side effects."""

from dataclasses import dataclass
import hashlib
import json
from pathlib import PurePosixPath
import re


LAB = PurePosixPath('/home/thsxw/cl417_exposure/ab_shadow')
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ATTEMPT = re.compile(r'cl417-ab-rehearsal-[a-z0-9-]+')
RUN = re.compile(r'[0-9a-f]{32}')
SHA = re.compile(r'[0-9a-f]{64}')
NS = re.compile(r'pid:\[\d+\]')
BOOT = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}')
GPU_UUID = re.compile(r'GPU-[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}')
GPU_ACTION_LIMIT = 2580
EXIT_RESERVE = 120


@dataclass(frozen=True)
class View:
    boot: str
    namespace: str
    unfiltered: bool


@dataclass(frozen=True)
class HostProcess:
    pid: int
    ticks: int
    boot: str
    directory_uid: int
    uids: tuple[int, ...]
    sid: int


@dataclass(frozen=True)
class Birth:
    host: HostProcess
    namespace: str
    nspid: tuple[int, ...]
    cgroup: str
    attempt: str
    host_parent: int


@dataclass(frozen=True)
class InnerBirth:
    pid: int
    ticks: int
    boot: str
    namespace: str


def valid_view(view):
    return bool(view.unfiltered is True and BOOT.fullmatch(view.boot) and NS.fullmatch(view.namespace))


def known_host_process(view, requested_pid, before, after):
    """Interpret a PID from the genuine GPU query in its own host PID view."""
    if (not valid_view(view) or before is None or before != after
            or requested_pid <= 1 or before.pid != requested_pid or before.boot != view.boot
            or before.ticks <= 0 or before.sid <= 0 or before.directory_uid < 0
            or len(before.uids) != 4 or any(uid < 0 for uid in before.uids)):
        return None
    return before


def watcher_owner(view, gpu_pid, before, after):
    """Keep watcher's directory-UID interpretation, including None for unknown."""
    host = known_host_process(view, gpu_pid, before, after)
    return host.directory_uid if host is not None else None


def job_owner(view, gpu_pid, before, after):
    """Keep job.gpu_owner's all-UID interpretation and original error branch."""
    host = known_host_process(view, gpu_pid, before, after)
    if host is None:
        raise ValueError('GPU PID host owner is unknown')
    return sorted(set(host.uids))


def owned_birth(view, attempt, private_namespace, cgroup, uid, inner, before, after):
    """Verify a host/inner join before interpreting an NVML row as this attempt."""
    if before is None or after is None:
        return 'UNKNOWN'
    host = known_host_process(view, before.host.pid, before.host, after.host)
    if host is None or before != after:
        return 'UNKNOWN'
    if (not ATTEMPT.fullmatch(attempt) or not NS.fullmatch(private_namespace)
            or private_namespace == view.namespace or not cgroup or not cgroup.strip()):
        return 'UNKNOWN'
    if (before.namespace != private_namespace or before.attempt != attempt or before.cgroup != cgroup
            or host.uids[1] != uid or inner.pid < 1 or before.nspid != (host.pid, inner.pid)
            or (inner.boot, inner.namespace, inner.ticks) != (view.boot, private_namespace, host.ticks)):
        return 'MISMATCH'
    return 'MATCH'


def active_entry_on_gpu(view, attempt, private_namespace, cgroup, uid, inner, before, after, gpu_rows, uuid):
    """Return the original GPU row for a proven process, leaving raw PIDs intact."""
    status = owned_birth(view, attempt, private_namespace, cgroup, uid, inner, before, after)
    if status != 'MATCH':
        return status, None
    if not GPU_UUID.fullmatch(uuid) or any(len(row) != 4 for row in gpu_rows):
        return 'UNKNOWN', None
    rows = [row for row in gpu_rows if row[1] == str(before.host.pid)]
    if not rows:
        return 'UNKNOWN', None
    if len(rows) != 1 or rows[0][0] != uuid or before.host.sid != before.host.pid:
        return 'MISMATCH', None
    return 'MATCH', rows[0]


def r2_capture_argv(root, lock_sha, approval_sha, job_pid, entry_pid, native_run_id):
    root = PurePosixPath(root)
    if (root.parent != LAB or not ATTEMPT.fullmatch(root.name)
            or not SHA.fullmatch(lock_sha) or not SHA.fullmatch(approval_sha)
            or not RUN.fullmatch(native_run_id) or min(job_pid, entry_pid) <= 1 or job_pid == entry_pid):
        raise ValueError('unbound r2 observation invocation')
    return [PYTHON, '-B', str(root / 'control/observe_shared_r2.py'), str(root),
            '--lock-sha256', lock_sha, '--approval-sha256', approval_sha,
            '--job-pid', str(job_pid), '--entry-pid', str(entry_pid), '--run-id', native_run_id]


def stop_document(root, config_bytes, config_sha, run_record, request_id):
    """Prepare the native stop document from an already bound entry's records."""
    root = PurePosixPath(root)
    if (root.parent != LAB or not ATTEMPT.fullmatch(root.name)
            or hashlib.sha256(config_bytes).hexdigest() != config_sha):
        raise ValueError('unbound candidate stop configuration')
    config = json.loads(config_bytes)['fields']
    if (config['run_identity']['value'], run_record['run_identity'], run_record['config_file_sha256']) != (
            root.name, root.name, config_sha):
        raise ValueError('unbound entry stop identity')
    raw = config['controlled_stop']['value']['control_path']
    path = PurePosixPath(raw)
    if path.parent != root / 'control' or str(path) != raw:
        raise ValueError('stop path must be a file directly within shadow control')
    run_id, branch_id = run_record['run_id'], run_record['branch_id']
    if (not RUN.fullmatch(run_id) or not isinstance(branch_id, str) or not branch_id
            or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,63}', request_id)):
        raise ValueError('unbound stop run, branch or request ID')
    return path, {'schema': 'cl99-stop-request-v1', 'run_identity': root.name, 'run_id': run_id,
                  'branch_id': branch_id, 'request_id': request_id}


def independent_exit(original, current, first_transport, read_transport, process_births, results,
                     gpu_checked, remaining_gpu_pids):
    """Consume exact exit_identity_r2-style evidence and the later GPU readback."""
    if (not valid_view(original) or current != original or not first_transport or not read_transport
            or first_transport == read_transport or not process_births or gpu_checked is not True):
        return 'UNKNOWN'
    if set(results) != set(process_births) or 'namespace_init' not in process_births:
        return 'UNKNOWN'
    host_view = {'boot_id': original.boot, 'pid_view': original.namespace, 'unfiltered_proc': True}
    if any(birth.boot != original.boot or birth.pid <= 1 or birth.ticks <= 0 for birth in process_births.values()):
        return 'UNKNOWN'
    for role, birth in process_births.items():
        observed = results[role]
        if (observed.get('state') != 'gone' or observed.get('pid') != birth.pid
                or observed.get('expected_ticks') != birth.ticks or observed.get('view') != host_view
                or observed.get('pid_directory_observations') != [None, None]):
            return 'UNKNOWN'
    if {birth.pid for birth in process_births.values()}.intersection(remaining_gpu_pids):
        return 'UNKNOWN'
    return 'GONE'


def supervisor_step(*, elapsed, limit, disconnected_at, grace_seconds, watcher_returned, receipt_bound,
                    live_private_tree, live_bound_entry, r2_called, stop_published):
    """Route while the outer supervisor still owns the private scope.

    Inputs are verified events. Returned actions have no authority by themselves.
    Only the outer containment may be closed. No action targets a numeric GPU PID.
    """
    if (not 0 < limit <= GPU_ACTION_LIMIT or elapsed < 0 or not 0 < grace_seconds < EXIT_RESERVE
            or disconnected_at is not None and not 0 <= disconnected_at <= elapsed):
        raise ValueError('invalid supervised timeline')
    if not live_private_tree:
        return ('WAIT_INDEPENDENT_READBACK',)
    stop_at = limit if disconnected_at is None else min(disconnected_at, limit)
    if elapsed >= stop_at + grace_seconds:
        return ('CLOSE_OWNED_NAMESPACE', 'WAIT_INDEPENDENT_READBACK')
    if elapsed >= stop_at:
        if live_bound_entry and not stop_published:
            return ('HOLD_FURTHER_LAUNCH', 'REQUEST_BOUND_ENTRY_STOP')
        if not live_bound_entry:
            return ('HOLD_FURTHER_LAUNCH',)
        return ('WAIT_FOR_BOUND_STOP',)
    if watcher_returned and receipt_bound and live_bound_entry and not r2_called:
        return ('CAPTURE_R2', 'CONTINUE_SUPERVISION')
    return ('CONTINUE_SUPERVISION',)
