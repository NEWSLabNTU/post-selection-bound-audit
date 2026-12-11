#!/usr/bin/env python3
"""CL v0.94 budget guard and the controlled write path (prompt section 4.1; 23:14 ruling point 2).

Every file a run creates goes through one of two gates, and both sit behind one reservation made before the first byte:
  ControlledFiles  run record, manifest, events, step log, exposure, lineage, verification records, budget log.  Space is
                   authorized in chunks ahead of the write, and the budget log's own rows are charged too.
  BoundedWriter    checkpoints and initial_model_state.pt, each with a pre-save gate, a mid-write recheck and a post-save gate.

How the save peak is bounded, as far as this code goes:
  1. before a save, the task's remaining reservation AND the live global free space must both hold the peak, which is
     twice the write hard limit (temporary file plus published copy, 1403 line 30);
  2. during a save, BoundedWriter refuses any byte past the hard limit and rechecks the global floor as it goes;
  3. after a save, logical and allocated bytes are measured separately and compared with the reservation.
Steps 1 and 3 cannot show that nothing overran during the write; step 2 bounds this process's own file, and other
writers on the disk are bounded by nobody here.  The hard limit comes from the run configuration, never from a
measured checkpoint.  The guard never extends a reservation and never deletes anything.

The ledger side is an interface (entry_ledger.py).  The stage exists in no deployed ledger, so any run outside test mode
is refused at the ledger until a separately approved deployment."""
import json
import os
import shutil

FOUR_TB_FLOOR = 4_000_000_000_000  # prompt line 94; same constant as shared_budget.py line 2
ALLOCATION_QUANTUM_BYTES = 4096  # cross_stage_ledger.py line 230 default; each new file or directory is charged this first
AUX_CHUNK_BYTES = 1 << 20  # small-write space is authorized ahead of the write, one chunk at a time
AUX_ROW_SLACK_BYTES = 1 << 14  # room for the budget-log rows an authorization itself writes


class BudgetStop(RuntimeError):
    pass


class SaveLimitExceeded(BudgetStop):
    pass


class LedgerNotClosed(RuntimeError):
    pass


class BudgetLimits:
    def __init__(self, reservation_bytes, save_hard_limit_bytes, log_reserve_bytes, recovery_copy_reserve_bytes,
                 failure_retention_reserve_bytes, verification_reserve_bytes=0):
        self.reservation_bytes = reservation_bytes
        self.save_hard_limit_bytes = save_hard_limit_bytes
        self.log_reserve_bytes = log_reserve_bytes
        self.recovery_copy_reserve_bytes = recovery_copy_reserve_bytes
        self.failure_retention_reserve_bytes = failure_retention_reserve_bytes
        self.verification_reserve_bytes = verification_reserve_bytes

    @classmethod
    def from_values(cls, values):
        return cls(values['budget_reservation_bytes'], values['budget_save_hard_limit_bytes'],
                   values['budget_log_reserve_bytes'], values['budget_recovery_copy_reserve_bytes'],
                   values['budget_failure_retention_reserve_bytes'], values['budget_verification_reserve_bytes'])

    def margins(self):
        return (self.log_reserve_bytes + self.recovery_copy_reserve_bytes + self.failure_retention_reserve_bytes
                + self.verification_reserve_bytes)

    def sub_reserve(self, budget):
        return {'log': self.log_reserve_bytes, 'verification': self.verification_reserve_bytes,
                'failure': self.failure_retention_reserve_bytes}[budget]


def _allocated(path):
    stat = os.stat(path)
    blocks = getattr(stat, 'st_blocks', None)
    return int(blocks * 512) if blocks is not None else (stat.st_size if os.path.isfile(path) else 0)


def tree_allocated_bytes(root):
    """Same measure as the ledger's _tree_state (cross_stage_ledger.py lines 84-110): directories count, a link is an error."""
    if not os.path.lexists(root):
        return 0
    if os.path.islink(root):
        raise BudgetStop('the output root is a symlink: %s' % root)
    total = 0
    for base, dirs, names in os.walk(root):
        total += _allocated(base)
        for name in dirs + names:
            if os.path.islink(os.path.join(base, name)):
                raise BudgetStop('symlink in the output root: %s' % os.path.join(base, name))
        total += sum(_allocated(os.path.join(base, name)) for name in names)
    return total


class FixtureBudgetBackend:
    """Test double.  Usage is scanned from a real directory, so failed leftovers count; free space is scripted."""

    fixture_only = True

    def __init__(self, directory, free_bytes, inflight_unwritten_bytes=0, allocated_factor=1.0):
        self.directory = directory
        self.free_bytes = free_bytes
        self.inflight_unwritten_bytes = inflight_unwritten_bytes
        self.allocated_factor = allocated_factor
        self.calls = []

    def _walk(self):
        for base, _dirs, names in os.walk(self.directory):
            for name in names:
                yield os.path.join(base, name)

    def used_logical_bytes(self):
        return sum(os.path.getsize(p) for p in self._walk())

    def used_allocated_bytes(self):
        return sum(self.file_sizes(p)[1] for p in self._walk())

    def global_free_bytes(self):
        return self.free_bytes

    def global_inflight_unwritten_bytes(self):
        return self.inflight_unwritten_bytes

    def file_sizes(self, path):
        logical = os.path.getsize(path)
        return logical, int(logical * self.allocated_factor)

    def open_run(self):
        self.calls.append(('open_run',))
        return {'token': None, 'fixture_only': True}

    def authorize(self, used, upcoming):
        self.calls.append(('authorize', used, upcoming))

    def settle_success(self, sha256=None):
        self.calls.append(('settle_success', sha256))
        return {'state': 'FIXTURE_COMMITTED'}

    def settle_failure(self, reason):
        self.calls.append(('settle_failure', reason))
        return {'state': 'FIXTURE_HELD'}


class LocalBudgetBackend:
    """rev11, RULINGS_2026-11-10_0100 point 3: a target host without the ledger.  The payload declares a fixed quota for this run's
    output root (equal to budget_reservation_bytes) and a free-space floor for the disk under write_domain.  Checked before the run
    starts (open_run), before every save and small-write grant (authorize, plus the guard's own gates with this floor) and after every
    save (the guard's after_save and post_complete); a shortfall is a BudgetStop, as a ledger refusal is.  No reservation is recorded
    anywhere, other writers are not counted (inflight is 0), and a failed root is left as it is: a registered deviation."""

    fixture_only = False
    local_budget = True

    def __init__(self, output_root, quota_bytes, floor_bytes, disk_path, disk_usage=None):
        self.output_root = os.path.abspath(output_root)
        self.quota_bytes = quota_bytes
        self.floor_bytes = floor_bytes
        self.disk_path = disk_path
        self.disk_usage = disk_usage or shutil.disk_usage
        self.opened = None
        self.high_water = 0

    def global_free_bytes(self):
        try:
            return int(self.disk_usage(self.disk_path).free)
        except OSError as exc:
            raise BudgetStop('local budget: free space of %s unreadable: %s' % (self.disk_path, exc))

    def global_inflight_unwritten_bytes(self):
        return 0

    def open_run(self):
        """Before the first byte: the root must not exist and the disk must hold the whole quota above the floor."""
        if self.opened is not None:
            raise BudgetStop('this backend already opened a run')
        if os.path.lexists(self.output_root):
            raise BudgetStop('output root already exists: %s' % self.output_root)
        free = self.global_free_bytes()
        if free - self.quota_bytes < self.floor_bytes:
            raise BudgetStop('local budget: free %d - quota %d < floor %d; the run does not start' % (free, self.quota_bytes, self.floor_bytes))
        self.opened = {'mode': 'local_budget', 'token': None, 'quota_bytes': self.quota_bytes, 'free_floor_bytes': self.floor_bytes,
                       'disk_path': self.disk_path, 'global_free_bytes_at_open': free, 'notice': 'no ledger: nothing is reserved outside this process'}
        return dict(self.opened)

    def used_allocated_bytes(self):
        self.high_water = max(self.high_water, tree_allocated_bytes(self.output_root))
        return self.high_water

    def file_sizes(self, path):
        stat = os.stat(path)
        blocks = getattr(stat, 'st_blocks', None)
        return stat.st_size, int(blocks * 512) if blocks is not None else stat.st_size

    def authorize(self, used, upcoming):
        """Stands where the ledger's authorize_write stands: the quota and the live floor, both."""
        free = self.global_free_bytes()
        reasons = []
        if used + upcoming > self.quota_bytes:
            reasons.append('used %d + upcoming %d > quota %d' % (used, upcoming, self.quota_bytes))
        if free - upcoming < self.floor_bytes:
            reasons.append('free %d - upcoming %d < floor %d' % (free, upcoming, self.floor_bytes))
        if reasons:
            raise BudgetStop('local budget refused: %s' % '; '.join(reasons))

    def settle_success(self, sha256=None):
        return {'mode': 'local_budget', 'state': 'LOCAL_SETTLED', 'used_allocated_bytes': self.used_allocated_bytes(), 'quota_bytes': self.quota_bytes,
                'sha256': sha256, 'notice': 'no ledger billing exists in this mode'}

    def settle_failure(self, reason):
        used = self.used_allocated_bytes() if self.opened is not None else 0
        return {'mode': 'local_budget', 'state': 'LOCAL_FAILED' if self.opened is not None else 'NOT_OPENED', 'used_allocated_bytes': used,
                'reason': str(reason)[:500], 'notice': 'the root is left as it is; nothing holds it for a person'}


def probe_filesystem(path):
    """Live facts for the later real backend; not used by the guard until a backend is approved."""
    usage = shutil.disk_usage(path)
    stat = os.stat(path)
    return {'free_bytes': usage.free, 'logical_bytes': stat.st_size, 'allocated_bytes': getattr(stat, 'st_blocks', 0) * 512}


class BudgetGuard:
    """Task reservation and live global space, both, at every gate (1409 line 19).  Nothing is written before open()."""

    def __init__(self, limits, backend, log_path=None):
        self.limits = limits
        self.backend = backend
        self.log_path = log_path
        self.files = None
        self.history = []
        self.spent = {'log': 0, 'verification': 0, 'failure': 0}
        self.opened = None

    def open(self, files=None):
        """The one reservation, before anything exists on disk.  A refusal here means nothing was written."""
        self.opened = self.backend.open_run()
        self.files = files
        return self.opened

    def _log(self, row, budget='log'):
        self.history.append(row)
        if self.files is None or not self.log_path:
            return
        try:
            self.files.append_row(self.log_path, row, budget=budget)
        except BudgetStop:
            if budget != 'failure':  # a stop row that no longer fits stays in memory; it must not write past the budget
                raise

    def peak_bytes(self):
        """Temporary file plus published copy, even though a same-directory rename makes the second copy cheap."""
        return 2 * self.limits.save_hard_limit_bytes

    def unspent_margins(self):
        """What the sub-reserves still hold back; what they already paid for is in the measured tree."""
        limits = self.limits
        granted_not_written = sum(max(v, 0) for v in self.files._ready.values()) if self.files is not None else 0
        return (max(limits.log_reserve_bytes - self.spent['log'], 0) + limits.recovery_copy_reserve_bytes
                + max(limits.failure_retention_reserve_bytes - self.spent['failure'], 0)
                + max(limits.verification_reserve_bytes - self.spent['verification'], 0) + granted_not_written)

    def _gates(self, needed, held_back=None):
        used = self.backend.used_allocated_bytes()
        margins = self.unspent_margins() if held_back is None else held_back
        remaining = self.limits.reservation_bytes - used - margins
        free = self.backend.global_free_bytes()
        inflight = self.backend.global_inflight_unwritten_bytes()
        projected = free - inflight - needed
        floor = self.floor_bytes()
        reasons = []
        if remaining < needed:
            reasons.append('reservation: remaining %d < needed %d' % (remaining, needed))
        if projected < floor:
            reasons.append('global: free %d - inflight %d - needed %d < floor %d' % (free, inflight, needed, floor))
        return {'used_allocated_bytes': used, 'margins_bytes': margins, 'remaining_reservation_bytes': remaining,
                'global_free_bytes': free, 'global_inflight_unwritten_bytes': inflight, 'needed_bytes': needed,
                'projected_free_bytes': projected, 'floor_bytes': floor, 'reasons': reasons}

    def floor_bytes(self):
        """rev11: the local budget backend names its own disk floor; the ledger and fixture backends have none, so rev10's 4 TB floor stands."""
        return getattr(self.backend, 'floor_bytes', FOUR_TB_FLOOR)

    def _authorize(self, row, needed):
        """The local gates passed; the ledger gets its say.  Its refusal is a stop, never a reason to extend."""
        try:
            self.backend.authorize(row['used_allocated_bytes'], needed)
        except BudgetStop as exc:
            self._log(dict(row, reasons=['ledger: %s' % exc]), budget='failure')
            raise

    def authorize_small_write(self, needed, budget):
        """Room for controlled small writes.  This space sits inside a sub-reserve, so it is not held back from itself."""
        if self.spent[budget] + needed > self.limits.sub_reserve(budget):
            raise BudgetStop('%s reserve: spent %d + %d > %d' % (budget, self.spent[budget], needed, self.limits.sub_reserve(budget)))
        row = dict(self._gates(needed, held_back=0), event='small_write_space', budget=budget)
        self.history.append(row)
        if row['reasons']:
            raise BudgetStop('cannot authorize %s space: %s' % (budget, '; '.join(row['reasons'])))
        self._authorize(row, needed)
        self.spent[budget] += needed

    def before_save(self, epoch, needed=None):
        needed = self.peak_bytes() if needed is None else needed
        row = dict(self._gates(needed), event='before_save', epoch=epoch)
        if row['reasons']:
            self._log(row, budget='failure')
            raise BudgetStop('cannot guarantee the next save within budget: %s' % '; '.join(row['reasons']))
        self._authorize(row, needed)
        self._log(row)
        return row

    def recheck_during_write(self, written_bytes):
        """Live global floor while the file grows.  What this file may still add is the limit minus what it wrote."""
        remaining_write = max(self.limits.save_hard_limit_bytes - written_bytes, 0)
        free = self.backend.global_free_bytes()
        inflight = self.backend.global_inflight_unwritten_bytes()
        if free - inflight - remaining_write < self.floor_bytes():
            self._log({'event': 'mid_write_stop', 'written_bytes': written_bytes, 'global_free_bytes': free}, budget='failure')
            raise BudgetStop('global space fell below the floor during the save')

    def after_save(self, path, epoch, checkpoint_sha256=None):
        """Passing here is what lets a completion line be written; the row is the evidence the checker asks for."""
        logical, allocated = self.backend.file_sizes(path)
        used = self.backend.used_allocated_bytes()
        row = {'event': 'after_save', 'epoch': epoch, 'path': os.path.basename(path), 'checkpoint_sha256': checkpoint_sha256,
               'logical_bytes': logical, 'allocated_bytes': allocated, 'used_allocated_bytes': used,
               'over_reservation': used + self.unspent_margins() > self.limits.reservation_bytes,
               'over_hard_limit': logical > self.limits.save_hard_limit_bytes}
        if getattr(self.backend, 'local_budget', False):  # rev11, ruling 3: the local mode also checks the disk floor after each save
            row['global_free_bytes'] = self.backend.global_free_bytes()
            row['global_floor_ok'] = row['global_free_bytes'] >= self.floor_bytes()
        row['passed'] = not (row['over_reservation'] or row['over_hard_limit']) and row.get('global_floor_ok', True)
        if not row['passed']:
            self._log(row, budget='failure')
            raise BudgetStop('post-save accounting exceeds the budget: %s' % json.dumps(row, sort_keys=True))
        self._log(row)
        return row

    def post_complete(self, epoch, checkpoint_sha256):
        """After the completion line: the line and these rows take space too.  A failure here takes the checkpoint out."""
        used = self.backend.used_allocated_bytes()
        free = self.backend.global_free_bytes()
        floor_ok = free - self.backend.global_inflight_unwritten_bytes() >= self.floor_bytes()
        row = {'event': 'post_complete', 'epoch': epoch, 'checkpoint_sha256': checkpoint_sha256, 'used_allocated_bytes': used,
               'global_free_bytes': free, 'global_floor_ok': floor_ok,
               'passed': floor_ok and used + self.unspent_margins() <= self.limits.reservation_bytes}
        self._log(row, budget='log' if row['passed'] else 'failure')
        if not row['passed']:
            raise BudgetStop('post-completion accounting failed for epoch %s: %s' % (epoch, json.dumps(row, sort_keys=True)))
        return row


class ControlledFiles:
    """The only way a run creates its small files.  Space comes first, from a named sub-reserve; the write follows."""

    def __init__(self, root, guard):
        self.root = os.path.abspath(root)
        self.guard = guard
        self._ready = {'log': 0, 'verification': 0, 'failure': 0}
        self._busy = False
        self._known = set()

    def _inside(self, path):
        full = os.path.abspath(path)
        root = os.path.normcase(self.root)
        if os.path.normcase(full) != root and not os.path.normcase(full).startswith(root + os.sep):
            raise BudgetStop('write outside the reserved root refused: %s' % path)
        return full

    def _charge(self, size, budget):
        """Authorize ahead by the chunk, bounded by what the sub-reserve can still pay."""
        if not self._busy and self._ready[budget] < size:
            left = self.guard.limits.sub_reserve(budget) - self.guard.spent[budget]
            if left + self._ready[budget] < size:
                raise BudgetStop('%s reserve exhausted: %d left, %d needed' % (budget, left + self._ready[budget], size))
            grant = min(max(size + AUX_ROW_SLACK_BYTES, AUX_CHUNK_BYTES), left)
            self._busy = True
            try:
                self.guard.authorize_small_write(grant, budget)
            finally:
                self._busy = False
            self._ready[budget] += grant
        self._ready[budget] -= size

    def make_root(self):
        self._charge(ALLOCATION_QUANTUM_BYTES, 'log')
        os.makedirs(self.root, exist_ok=False)

    def makedirs(self, path):
        full = self._inside(path)
        self._charge(ALLOCATION_QUANTUM_BYTES, 'log')
        os.makedirs(full, exist_ok=True)

    def _write(self, full, data, budget, exclusive):
        extra = ALLOCATION_QUANTUM_BYTES if full not in self._known else 0
        self._charge(len(data) + extra, budget)
        self._known.add(full)
        handle = open(full, 'xb') if exclusive else open(full, 'ab')
        with handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())

    def write_new(self, path, data, budget='log'):
        """Whole file, created exclusively."""
        self._write(self._inside(path), data, budget, True)

    def append_row(self, path, row, budget='log'):
        """One complete JSON line, flushed and fsynced; the file is never rewritten."""
        data = (json.dumps(row, sort_keys=True, ensure_ascii=False, separators=(',', ':')) + '\n').encode('utf-8')
        self._write(self._inside(path), data, budget, False)


class BoundedWriter:
    """File object for torch.save: refuses any write past the limit, and rechecks at intervals while it grows."""

    def __init__(self, path, limit_bytes, recheck=None, recheck_every_bytes=1 << 26):
        self.handle = open(path, 'xb')
        self.limit = limit_bytes
        self.written = 0
        self.recheck = recheck
        self.every = recheck_every_bytes
        self._next = recheck_every_bytes
        self.stop_error = None  # kept because torch.save may rewrap an exception raised from write()

    def write(self, data):
        size = len(data)
        if self.written + size > self.limit:
            self.stop_error = SaveLimitExceeded('save would exceed the hard limit of %d bytes at %d' % (self.limit, self.written + size))
            raise self.stop_error
        count = self.handle.write(data)
        self.written += count
        if self.recheck is not None and self.written >= self._next:
            self._next = self.written + self.every
            try:
                self.recheck(self.written)
            except BudgetStop as exc:
                self.stop_error = exc
                raise
        return count

    def flush(self):
        self.handle.flush()

    def tell(self):
        return self.handle.tell()

    def seek(self, offset, whence=0):
        return self.handle.seek(offset, whence)

    def seekable(self):
        return True

    def writable(self):
        return True

    def readable(self):
        return False

    def close(self):
        if not self.handle.closed:
            self.handle.flush()
            os.fsync(self.handle.fileno())
            self.handle.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False


def save_state_bounded(torch, state, path, limit_bytes, recheck):
    """torch.save through BoundedWriter; a stop raised inside write() comes out as itself, however torch wraps it."""
    with BoundedWriter(str(path), limit_bytes, recheck) as writer:
        try:
            torch.save(state, writer)
        except Exception:
            if writer.stop_error is not None:
                raise writer.stop_error
            raise


def backend_for(mode, values, output_dir, fixture=None):
    """Test mode gets the fixture backend; every other mode reaches the ledger through entry_ledger, which fails closed."""
    if mode == 'test':
        if fixture is None:
            raise LedgerNotClosed('test mode needs a fixture budget backend')
        return FixtureBudgetBackend(output_dir, **fixture)
    if values.get('local_budget') is not None:  # rev11: the local budget mode; the ledger path below is rev10's
        local = values['local_budget']
        return LocalBudgetBackend(output_dir, local['quota_bytes'], local['free_floor_bytes'], values['write_domain'])
    import entry_ledger
    return entry_ledger.backend_from_values(values)
