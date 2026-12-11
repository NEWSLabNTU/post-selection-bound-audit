#!/usr/bin/env python3
"""CL v0.89 checkpoint budget guard: interface and fixture counterexamples only (approval note lines 31-32).

How the save peak is bounded, as far as this code goes:
  1. before a save, the task's remaining reservation AND the live global free space must both hold the peak, which is
     twice the write hard limit (temporary file plus published copy, 1403 line 30);
  2. during a save, BoundedWriter refuses any byte past the hard limit and rechecks the global floor as it goes;
  3. after a save, logical and allocated bytes are measured separately and compared with the reservation.
Steps 1 and 3 cannot show that nothing overran during the write; step 2 bounds this process's own file, and other
writers on the disk are bounded by nobody here.  The hard limit comes from the run configuration, never from a
measured checkpoint.  The guard never extends a reservation and never deletes anything.

The real ledger is not connected: RealLedgerBackend refuses, so every non-test mode refuses before training starts.
Whether training output can be expressed in the existing ledger is the user's decision (LEDGER_FIT_REVIEW.md)."""
import json
import os
import shutil

FOUR_TB_FLOOR = 4_000_000_000_000  # prompt line 94; same constant as shared_budget.py line 2
LEDGER_ADAPTER_CLOSED = False


class BudgetStop(RuntimeError):
    pass


class SaveLimitExceeded(BudgetStop):
    pass


class LedgerNotClosed(RuntimeError):
    pass


class BudgetLimits:
    def __init__(self, reservation_bytes, save_hard_limit_bytes, log_reserve_bytes, recovery_copy_reserve_bytes,
                 failure_retention_reserve_bytes):
        self.reservation_bytes = reservation_bytes
        self.save_hard_limit_bytes = save_hard_limit_bytes
        self.log_reserve_bytes = log_reserve_bytes
        self.recovery_copy_reserve_bytes = recovery_copy_reserve_bytes
        self.failure_retention_reserve_bytes = failure_retention_reserve_bytes

    @classmethod
    def from_values(cls, values):
        return cls(values['budget_reservation_bytes'], values['budget_save_hard_limit_bytes'],
                   values['budget_log_reserve_bytes'], values['budget_recovery_copy_reserve_bytes'],
                   values['budget_failure_retention_reserve_bytes'])

    def margins(self):
        return self.log_reserve_bytes + self.recovery_copy_reserve_bytes + self.failure_retention_reserve_bytes


class RealLedgerBackend:
    """Placeholder for the real ledger.  It stays refused until the user rules on LEDGER_FIT_REVIEW.md."""

    def __init__(self, *_args, **_kwargs):
        raise LedgerNotClosed('ledger adapter is not closed: formal runs are refused (approval note line 31)')


class FixtureBudgetBackend:
    """Test double.  Usage is scanned from a real directory, so failed leftovers count; free space is scripted."""

    fixture_only = True

    def __init__(self, directory, free_bytes, inflight_unwritten_bytes=0, allocated_factor=1.0):
        self.directory = directory
        self.free_bytes = free_bytes
        self.inflight_unwritten_bytes = inflight_unwritten_bytes
        self.allocated_factor = allocated_factor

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


def probe_filesystem(path):
    """Live facts for the later real backend; not used by the guard until a backend is approved."""
    usage = shutil.disk_usage(path)
    stat = os.stat(path)
    return {'free_bytes': usage.free, 'logical_bytes': stat.st_size, 'allocated_bytes': getattr(stat, 'st_blocks', 0) * 512}


class BudgetGuard:
    def __init__(self, limits, backend, log_path=None):
        self.limits = limits
        self.backend = backend
        self.log_path = log_path
        self.history = []

    def _log(self, row):
        self.history.append(row)
        if self.log_path:
            with open(self.log_path, 'a', encoding='utf-8', newline='\n') as handle:
                handle.write(json.dumps(row, sort_keys=True) + '\n')

    def peak_bytes(self):
        """Temporary file plus published copy, even though a same-directory rename makes the second copy cheap."""
        return 2 * self.limits.save_hard_limit_bytes

    def _gates(self, needed):
        used = self.backend.used_allocated_bytes()
        remaining = self.limits.reservation_bytes - used - self.limits.margins()
        free = self.backend.global_free_bytes()
        inflight = self.backend.global_inflight_unwritten_bytes()
        projected = free - inflight - needed
        reasons = []
        if remaining < needed:
            reasons.append('reservation: remaining %d < needed %d' % (remaining, needed))
        if projected < FOUR_TB_FLOOR:
            reasons.append('global: free %d - inflight %d - needed %d < floor %d' % (free, inflight, needed, FOUR_TB_FLOOR))
        return {'used_allocated_bytes': used, 'margins_bytes': self.limits.margins(), 'remaining_reservation_bytes': remaining,
                'global_free_bytes': free, 'global_inflight_unwritten_bytes': inflight, 'needed_bytes': needed,
                'projected_free_bytes': projected, 'floor_bytes': FOUR_TB_FLOOR, 'reasons': reasons}

    def before_save(self, epoch):
        row = dict(self._gates(self.peak_bytes()), event='before_save', epoch=epoch)
        self._log(row)
        if row['reasons']:
            raise BudgetStop('cannot guarantee the next save within budget: %s' % '; '.join(row['reasons']))
        return row

    def recheck_during_write(self, written_bytes):
        """Live global floor while the file grows.  What this file may still add is the limit minus what it wrote."""
        remaining_write = max(self.limits.save_hard_limit_bytes - written_bytes, 0)
        free = self.backend.global_free_bytes()
        inflight = self.backend.global_inflight_unwritten_bytes()
        if free - inflight - remaining_write < FOUR_TB_FLOOR:
            self._log({'event': 'mid_write_stop', 'written_bytes': written_bytes, 'global_free_bytes': free})
            raise BudgetStop('global space fell below the floor during the save')

    def after_save(self, path, epoch):
        logical, allocated = self.backend.file_sizes(path)
        used = self.backend.used_allocated_bytes()
        row = {'event': 'after_save', 'epoch': epoch, 'path': os.path.basename(path), 'logical_bytes': logical,
               'allocated_bytes': allocated, 'used_allocated_bytes': used,
               'over_reservation': used + self.limits.margins() > self.limits.reservation_bytes,
               'over_hard_limit': logical > self.limits.save_hard_limit_bytes}
        self._log(row)
        if row['over_reservation'] or row['over_hard_limit']:
            raise BudgetStop('post-save accounting exceeds the budget: %s' % json.dumps(row, sort_keys=True))
        return row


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


def backend_for(mode, values, output_dir, fixture=None):
    """Test mode gets the fixture backend; every other mode reaches the refusing real backend."""
    if mode == 'test':
        if fixture is None:
            raise LedgerNotClosed('test mode needs a fixture budget backend')
        return FixtureBudgetBackend(output_dir, **fixture)
    return RealLedgerBackend(values)
