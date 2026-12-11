#!/usr/bin/env python3
"""CL v0.94 rev1: thin out-of-process settlement for ONE explicitly bound training run.  A lifecycle tool, not a deployment script.

It wraps the ledger's existing hold and close_held calls and nothing else.  Every write goes through the ledger service; this
file never opens the database.  There is no scanning, batching, cleanup, release, kill, SSH or extend, and no takeover: a
reservation outside stage autobot_training, or a root with no matching reservation.json, is refused, whatever its state.

Binding.  Token, task and root are compared with the ledger.  The ledger does not record the worker, so PID and start identity are
compared with the reservation.json the run wrote beside its output.

Comparability comes first: the boot id and PID namespace seen here must equal the ones the worker recorded before its reservation.
Missing, different or unreadable is unknown, and the four states below are not even read.  A run with no such record, any older
record included, cannot be closed through this tool, and none is made up for it.

Process state, from /proc/<pid>/stat field 22:
  no such entry                      exited
  entry with another start identity  exited (the PID was reused)
  entry with the same start identity alive
  anything unreadable                unknown
Only `exited` may proceed.  Unknown is never read as exited.  The ledger's own check treats an unreadable start time as not running
(cross_stage_ledger.py lines 122-128, 512-514), so this refusal has to happen here, before the call.  A zombie counts as alive.

usage: settle_held.py hold|close-held --endpoint JSON --token T --task K --root R --pid P --start-ticks S [--reason X]
exit: 0 done; 10 refused before any ledger write; 11 HOLD_REFUSED; 12 CLOSE_HELD_REFUSED"""
import argparse
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import entry_ledger  # noqa: E402
from entry_budget import BudgetStop, tree_allocated_bytes  # noqa: E402

EXIT_REFUSED, EXIT_HOLD_REFUSED, EXIT_CLOSE_REFUSED = 10, 11, 12
EXITED, ALIVE, UNKNOWN = 'exited', 'alive', 'unknown'


class SettleRefused(RuntimeError):
    pass


def process_state(pid, start_ticks, proc_root='/proc'):
    """(state, detail).  The only way to `exited` is a positive reading; every doubt lands on `unknown`."""
    if not os.path.isdir(proc_root):
        return UNKNOWN, '%s is not available' % proc_root
    path = os.path.join(proc_root, str(pid), 'stat')
    try:
        with open(path, encoding='utf-8') as handle:
            raw = handle.read()
    except FileNotFoundError:
        if os.path.isdir(os.path.join(proc_root, str(pid))):
            return UNKNOWN, 'entry exists but its stat is gone'
        return EXITED, 'no such process entry'
    except ProcessLookupError:
        return EXITED, 'no such process'
    except (OSError, UnicodeDecodeError) as exc:
        return UNKNOWN, 'stat unreadable: %s' % type(exc).__name__
    try:
        observed = int(raw[raw.rfind(')') + 2:].split()[19])
    except (ValueError, IndexError):
        return UNKNOWN, 'stat could not be parsed'
    if observed == start_ticks:
        return ALIVE, 'same start identity %d' % observed
    return EXITED, 'pid reused: start identity %d, bound %d' % (observed, start_ticks)


def _same_path(a, b):
    return os.path.normcase(os.path.realpath(str(a))) == os.path.normcase(os.path.realpath(str(b)))


def load_reservation_file(root):
    """The run's own record.  A link or a missing file is no binding: refused, for a person to rule on."""
    path = os.path.join(root, 'reservation.json')
    if os.path.islink(path) or not os.path.isfile(path):
        raise SettleRefused('no reservation.json in %s: this tool cannot bind the worker' % root)
    try:
        with open(path, encoding='utf-8') as handle:
            return json.load(handle)
    except ValueError:
        raise SettleRefused('reservation.json in %s is not JSON' % root)


def check_binding(rpc, token, task, root, pid, start_ticks):
    """Each bound value against its record.  Returns the ledger row."""
    if type(pid) is not int or pid <= 0 or type(start_ticks) is not int or start_ticks < 0:
        raise SettleRefused('pid and start identity must be explicit valid integers')
    rows = [r for r in rpc('status').get('reservations') or [] if r.get('token') == token]
    if len(rows) != 1:
        raise SettleRefused('token is not one reservation in the ledger')
    row = rows[0]
    if row.get('stage') != entry_ledger.STAGE_NAME:
        raise SettleRefused('stage %s is outside this tool: it never takes over another stage' % row.get('stage'))
    if row.get('task_id') != task:
        raise SettleRefused('task differs from the ledger')
    if not _same_path(row.get('output_root'), root):
        raise SettleRefused('root differs from the ledger')
    record = load_reservation_file(root)
    if record.get('token') != token or record.get('task_id') != task:
        raise SettleRefused('reservation.json names another token or task')
    if record.get('worker_pid') != pid:
        raise SettleRefused('pid differs from reservation.json')
    if record.get('worker_start_ticks') != start_ticks:
        raise SettleRefused('start identity differs from reservation.json')
    return row, record


def require_exited(record, pid, start_ticks, proc_root, host_identity=None):
    """Same boot and namespace first, then the process itself.  Exit proved here is one condition; the ledger still runs its own."""
    try:
        here = (host_identity or (lambda: entry_ledger.read_namespace_identity(proc_root)))()
    except entry_ledger.IdentityUnavailable as exc:
        raise SettleRefused('worker is %s (%s): not settled' % (UNKNOWN, exc))
    if not record.get('worker_boot_id') or not record.get('worker_pid_namespace'):
        raise SettleRefused('worker is %s (the run recorded no boot or PID namespace identity): not settled' % UNKNOWN)
    if here.get('boot_id') != record['worker_boot_id'] or here.get('pid_namespace') != record['worker_pid_namespace']:
        raise SettleRefused('worker is %s (boot or PID namespace differs from the record, so the PID cannot be compared): not settled' % UNKNOWN)
    state, detail = process_state(pid, start_ticks, proc_root)
    if state != EXITED:
        raise SettleRefused('worker is %s (%s): not settled' % (state, detail))
    return {'state': state, 'detail': detail}


def do_hold(rpc, token, task, root, pid, start_ticks, reason, proc_root='/proc', host_identity=None):
    """For a run killed before it could hold.  A live worker holds for itself, and its byte count would not be stable."""
    row, record = check_binding(rpc, token, task, root, pid, start_ticks)
    if row['state'] != 'ACTIVE':
        raise SettleRefused('reservation is %s, hold needs ACTIVE' % row['state'])
    proof = require_exited(record, pid, start_ticks, proc_root, host_identity)
    try:
        actual = max(tree_allocated_bytes(root), row['actual_written_bytes'])
    except BudgetStop as exc:
        raise SettleRefused(str(exc))
    result = rpc('hold', token=token, actual_written_bytes=actual, reason=str(reason)[:500])
    return dict(result, process=proof)


def do_close(rpc, token, task, root, pid, start_ticks, proc_root='/proc', host_identity=None):
    """PID and start identity are always passed: without them the ledger falls back to LEGACY_UNBOUND_PATH_QUIESCENCE."""
    row, record = check_binding(rpc, token, task, root, pid, start_ticks)
    if row['state'] != 'HELD':
        raise SettleRefused('reservation is %s, close_held needs HELD' % row['state'])
    proof = require_exited(record, pid, start_ticks, proc_root, host_identity)
    result = rpc('close_held', token=token, expected_task_id=task, expected_output_root=row['output_root'],
                 worker_pid=pid, worker_start_ticks=start_ticks)
    return dict(result, process=proof)


def run(argv, rpc=None, proc_root='/proc', host_identity=None):
    """(exit code, report)."""
    parser = argparse.ArgumentParser(description='settle one explicitly bound training run')
    parser.add_argument('action', choices=('hold', 'close-held'))
    parser.add_argument('--endpoint', required=True)
    parser.add_argument('--token', required=True)
    parser.add_argument('--task', required=True)
    parser.add_argument('--root', required=True)
    parser.add_argument('--pid', required=True, type=int)
    parser.add_argument('--start-ticks', required=True, type=int)
    parser.add_argument('--reason', default='settled from outside the process')
    args = parser.parse_args(argv)
    rpc = rpc or entry_ledger.SocketRpc(json.loads(args.endpoint))
    bound = (rpc, args.token, args.task, args.root, args.pid, args.start_ticks)
    try:
        if args.action == 'hold':
            return 0, do_hold(*bound, args.reason, proc_root, host_identity)
        return 0, do_close(*bound, proc_root, host_identity)
    except SettleRefused as exc:
        return EXIT_REFUSED, {'status': 'REFUSED', 'message': str(exc)}
    except entry_ledger.LedgerRpcError as exc:
        if args.action == 'hold':
            # A tool result: the reservation stays as it was and has NOT become HELD.
            return EXIT_HOLD_REFUSED, {'status': 'HOLD_REFUSED', 'converted_to_held': False, 'code': exc.code, 'message': str(exc)}
        return EXIT_CLOSE_REFUSED, {'status': 'CLOSE_HELD_REFUSED', 'code': exc.code, 'message': str(exc)}


def main(argv=None):
    code, report = run(sys.argv[1:] if argv is None else argv)
    print(json.dumps(dict(report, exit_code=code), ensure_ascii=False, sort_keys=True))
    return code


if __name__ == '__main__':
    sys.exit(main())
