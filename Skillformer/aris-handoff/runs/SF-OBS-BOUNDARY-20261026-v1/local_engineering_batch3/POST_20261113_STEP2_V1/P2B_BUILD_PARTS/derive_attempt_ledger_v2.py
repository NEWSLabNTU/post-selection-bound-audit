"""Derive attempt_ledger_v2.py from the frozen attempt_ledger_v1.py (asserted replacements).
PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 2, 4.4 and 7 (design PASS CODEX_REVIEW_ATTEMPT20).
usage: python -I -B derive_attempt_ledger_v2.py <attempt_ledger_v1.py> <out attempt_ledger_v2.py>
"""
import hashlib
import sys
from pathlib import Path

V1 = "dc298e928765473c65573c027c3c95b59a1fc33943df1010cbcb29bf09d7bd21"
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V1, "not the frozen attempt_ledger_v1"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('# -*- coding: utf-8 -*-\n"""', '''# -*- coding: utf-8 -*-
"""Attempt ledger, version 2: the single producer of batch-E attempt histories (package 2b, 2026-11-14;
PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 2, 4.4, 7; design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen
attempt_ledger_v1 (dc298e92..., which keeps the pre-U calibration plan) by P2B_BUILD_PARTS/derive_attempt_ledger_v2.py.
Changes, and nothing else:
- imports e_attempt_schema_v2 and eng_gates_v3 (roster v2: plan schema skillformer_e_plan_v3, segment Q1c);
- E plans only: a calibration identity (plan schema skillformer_ucal_plan_v1) is refused, so the calibration plan keeps
  its single producer attempt_ledger_v1 (v1 in turn refuses v3 E identities through schema v1);
- plan-folder ownership: register_plan creates <root>/<plan8>/LEDGER_OWNER.json exclusively on the plan's first row
  (or requires it to name this ledger version and plan); every read and write requires it. A folder without it, or
  owned by another version, is refused;
- first-lock freeze (design 4.4): once <root>/<plan8>/QLOCK/lock.json exists (q_lock_registry_v1), every new event on a
  Q1 row is refused (stop and report). A lock exists only when no Q1 row is unresolved, so no lawful event is lost.
Transitions, storage, chain checks and event rules are v1's.

v1 text follows.

''')
swap("import e_attempt_schema_v1 as sch\nimport eng_gates_v2 as gates\n",
     "import e_attempt_schema_v2 as sch\nimport eng_gates_v3 as gates\n")
swap('''LOCK_NAME = ".lock"
''', '''LOCK_NAME = ".lock"
OWNER_NAME = "LEDGER_OWNER.json"
OWNER_SCHEMA = "skillformer_attempt_ledger_owner_v1"
LEDGER_VERSION = "attempt_ledger_v2"
QLOCK_FILE = ("QLOCK", "lock.json")
FROZEN_AFTER_LOCK = "Q1"
''')
swap('''        self.base = self.root / plan_sha256[:8]
''', '''        self.base = self.root / plan_sha256[:8]
        _require(plan_schema == sch.roster.PLAN_SCHEMA_E, "attempt_ledger_v2 keeps batch-E plans only (v3)")

    # -- ownership (v2) ---------------------------------------------------------------------------------------------
    def _owner_record(self):
        return {"schema": OWNER_SCHEMA, "ledger": LEDGER_VERSION, "plan_sha256": self.plan_sha256}

    def _check_owner(self, create=False):
        path = self.base / OWNER_NAME
        if create and not path.exists():
            self.base.mkdir(parents=True, exist_ok=True)
            try:
                with path.open("xb") as handle:
                    handle.write(canonical(self._owner_record()))
            except FileExistsError:
                pass
        _require(path.is_file() and not path.is_symlink(), "the plan folder has no attempt_ledger_v2 owner record")
        _require(path.read_bytes() == canonical(self._owner_record()),
                 "the plan folder is owned by another ledger version or plan")

    def _check_not_frozen(self):
        if self.segment == FROZEN_AFTER_LOCK:
            _require(not self.base.joinpath(*QLOCK_FILE).exists(),
                     "a Q lock is registered for this plan: Q1 rows take no new event (stop and report)")
''')
swap('''        identity = self.identity(row)
        folder = self._dir(row)
        _require(folder.is_dir(), "no ledger for row %s (register_plan first; never read as empty)" % identity["run_id"])
''', '''        identity = self.identity(row)
        self._check_owner()
        folder = self._dir(row)
        _require(folder.is_dir(), "no ledger for row %s (register_plan first; never read as empty)" % identity["run_id"])
''')
swap('''        identity = self.identity(row)
        folder = self._dir(row)
        try:
            checked = gates.validate_history(history, identity, rulings)''', '''        identity = self.identity(row)
        self._check_owner(create=first)
        self._check_not_frozen()
        folder = self._dir(row)
        try:
            checked = gates.validate_history(history, identity, rulings)''')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
