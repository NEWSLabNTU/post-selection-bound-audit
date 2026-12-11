# -*- coding: utf-8 -*-
"""Derive P2F/attempt_ledger_v2f.py from the frozen P2B/attempt_ledger_v2.py (925e045e...) by asserted insertions.
PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 1.1 (design PASS CODEX_REVIEW_ATTEMPT42).
Additions only: a new module docstring header, four constants, one proof checker, and two Ledger methods
(last_transition, launch_withdrawn_on_proof). The on-disk format, LEDGER_VERSION, EVENTS, TRANSITION_KEYS, the owner
record and every reader stay byte-identical.
usage: python -I -B derive_ledger_v2f.py <P2B/attempt_ledger_v2.py> <P2F/attempt_ledger_v2f.py (new)>
"""
import hashlib
import sys
from pathlib import Path

SRC_SHA = "925e045eb9a43a36208a078b0abb4318bb03d6a46a838875b87f57864a8cf130"

HEADER = '''Attempt ledger v2f (package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 1.1, design PASS
CODEX_REVIEW_ATTEMPT42). Derived from the frozen attempt_ledger_v2 (925e045e...) by
P2F_BUILD_PARTS/derive_ledger_v2f.py. Additions, and nothing else:
- launch_withdrawn_on_proof: a second writer of the EXISTING event "launch_withdrawn". The frozen writer
  launch_withdrawn (kept unchanged) admits it only when the launch made no SSH call; this one admits it when an SSH
  call was made but non-start is proven, by either
  (a) the remote never-started proof accepted by accept v17f (schema skillformer_a4_detached_never_started_v1, phase
      PIDFD_PREFLIGHT, task root absent, no marker child); action_record_sha256 = the launch SUMMARY SHA that carries
      it (gate v26f and finish_proven_withdraw_v1, both through common v26f proven_withdraw); or
  (b) a pinned recovery record (schema skillformer_s2_nonstart_recovery_v1, written by recover_nonstart_v1);
      action_record_sha256 = the record's SHA.
  In both cases, as with the frozen writer, the attempt never entered the history: the history bytes are unchanged
  and pending_launch becomes null. The two writers are told apart only by what action_record_sha256 pins.
- last_transition: the row's current transition record, read after state() verified every version and the chain.
LEDGER_VERSION stays "attempt_ledger_v2" (it names the on-disk format, which is unchanged), so LEDGER_OWNER.json
stays valid and every module that imports the frozen attempt_ledger_v2 reads rows written here as ordinary
withdrawals. The frozen v2 text (including its own docstring's description of launch_withdrawn) follows unchanged.

'''

CONSTANTS_ANCHOR = 'FROZEN_AFTER_LOCK = "Q1"\n'
CONSTANTS = '''NEVER_STARTED_PROOF_SCHEMA = "skillformer_a4_detached_never_started_v1"  # v2f
RECOVERY_SCHEMA = "skillformer_s2_nonstart_recovery_v1"  # v2f
RECOVERY_KEYS = frozenset({"schema", "launch_entry", "launch_plan_sha256", "e_plan_sha256", "summary_sha256",
                           "stdout_sha256", "remote_error", "remote_v18_sha256", "readbacks", "probe", "rows",
                           "tool_sha256", "user_decision", "created_at_utc"})  # v2f
'''

CHECKER_ANCHOR = "\nclass Ledger:\n"
CHECKER = '''

def _check_proof(proof, entry, record_sha256, e_plan_sha256, run_id, attempt_id):
    """v2f: proof (a) the exact accepted remote never-started proof, or (b) a pin {path, sha256} of a recovery record
    whose canonical bytes hash to record_sha256 and that names this launch entry, this E plan and this row's attempt."""
    _require(isinstance(proof, dict), "the non-start proof is not an object")
    if proof.get("schema") == NEVER_STARTED_PROOF_SCHEMA:
        _require(set(proof) == {"schema", "phase", "task_root_absent", "marker_child_spawned"}
                 and proof["phase"] == "PIDFD_PREFLIGHT" and proof["task_root_absent"] is True
                 and proof["marker_child_spawned"] is False, "the remote never-started proof differs")
        return "remote_proof"
    _require(set(proof) == {"path", "sha256"} and _is_sha(proof["sha256"]) and proof["sha256"] == record_sha256,
             "the proof is neither the remote never-started proof nor a pin of this recovery record")
    path = Path(proof["path"])
    _require(path.is_file() and not path.is_symlink(), "the recovery record is missing or not a plain file")
    raw = path.read_bytes()
    _require(len(raw) <= MAX_FILE_BYTES and digest(raw) == record_sha256, "the recovery record bytes differ")
    try:
        record = sch.strict_loads(raw)
    except sch.AttemptSchemaError as exc:
        raise LedgerError("the recovery record is not strict JSON: %s" % exc) from exc
    _require(isinstance(record, dict) and raw == canonical(record) and set(record) == RECOVERY_KEYS
             and record["schema"] == RECOVERY_SCHEMA, "the recovery record keys, schema or form differ")
    _require(record["launch_entry"] == entry and record["e_plan_sha256"] == e_plan_sha256,
             "the recovery record names another launch or plan")
    _require(isinstance(record["rows"], dict) and record["rows"].get(run_id) == attempt_id,
             "the recovery record does not name this row's attempt")
    return "recovery_record"
'''

METHODS_ANCHOR = "\n\ndef current_history_bytes(ledger, row, rulings=None):\n"
METHODS = '''
    # -- v2f: withdrawal on proof of non-start (package 2f, design V3 section 1.1) --------------------------------
    def last_transition(self, row, rulings=None):
        """The row's current transition record; state() verifies every version and the chain first."""
        _, _, top = self.state(row, rulings)
        _, record = self._read(self._dir(row) / ("t%d.json" % top))
        return record

    def launch_withdrawn_on_proof(self, row, attempt_id, action_entry, action_record_sha256, proof, rulings=None):
        """Writes the existing event launch_withdrawn for a launch whose SSH call was made but whose non-start is
        proven (module docstring). Only the launch's own entry withdraws its own pending launch."""
        self._action(action_entry, action_record_sha256)
        history, pending, _ = self.state(row, rulings)
        _require(pending is not None and pending["attempt_id"] == attempt_id, "no pending launch of this attempt")
        _require(pending["launch_entry"] == action_entry, "only the launch's own entry withdraws its pending launch")
        _require(all(a["attempt_id"] != attempt_id for a in history["attempts"]),
                 "the pending attempt id is already in the history")
        _check_proof(proof, action_entry, action_record_sha256, self.plan_sha256, self.identity(row)["run_id"],
                     attempt_id)
        return self._write(row, history, "launch_withdrawn", rulings, attempt_id=attempt_id,
                           request_sha256=pending["request_sha256"], action_entry=action_entry,
                           action_record_sha256=action_record_sha256, pending=None)
'''


def once(text, anchor, new, after=True):
    assert text.count(anchor) == 1, anchor
    return text.replace(anchor, anchor + new if after else new + anchor)


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    assert not out.exists(), "output exists"
    raw = src.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC_SHA, "not the frozen attempt_ledger_v2"
    assert b"\r" not in raw
    text = raw.decode("utf-8")
    start = text.index('"""')
    text = text[:start + 3] + HEADER + text[start + 3:]
    text = once(text, CONSTANTS_ANCHOR, CONSTANTS)
    text = once(text, CHECKER_ANCHOR, CHECKER + "\n", after=False)
    text = once(text, METHODS_ANCHOR, METHODS, after=False)
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(text.encode("utf-8"))
    print(out.name, hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
