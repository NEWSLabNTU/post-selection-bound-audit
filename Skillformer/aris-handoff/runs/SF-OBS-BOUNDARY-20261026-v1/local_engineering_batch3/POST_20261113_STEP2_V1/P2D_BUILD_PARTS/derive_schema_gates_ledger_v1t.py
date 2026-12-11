"""Derive e_attempt_schema_v1t, eng_gates_v2t and attempt_ledger_v1t (package 2d; PACKAGE2D_TIMELIMIT_DESIGN_V2.md
sections 3.1-3.3, design PASS CODEX_REVIEW_ATTEMPT32) from the frozen 2a files by asserted replacements.
usage: python -I -B derive_schema_gates_ledger_v1t.py <POST_20261110_FORMAL_CHAIN_V1> <POST_20261113_STEP2_V1> <out P2D>
"""
import hashlib
import sys
from pathlib import Path

P1, STEP2, OUT = (Path(a) for a in sys.argv[1:4])
SRC = {P1 / "e_attempt_schema_v1.py": "e4515a419048df6065f6743ec714325a2b8ed953f42f8939612d80a295f42e01",
       P1 / "eng_gates_v2.py": "ec5d9944a9d061d098704bdf9c4a07e7b947ec8f61fd0a639857353da14f7e55",
       STEP2 / "attempt_ledger_v1.py": "dc298e928765473c65573c027c3c95b59a1fc33943df1010cbcb29bf09d7bd21"}


def load(path):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC[path], "not the frozen " + path.name
    text = raw.decode("utf-8")
    assert "\r\n" not in text
    return text


def swap(text, old, new, count=1):
    assert text.count(old) == count, (text.count(old), old[:100])
    return text.replace(old, new)


def head(text, header):
    assert text.startswith('# -*- coding: utf-8 -*-\n"""')
    return text.replace('# -*- coding: utf-8 -*-\n"""', '# -*- coding: utf-8 -*-\n"""' + header + "\n\nPredecessor text follows.\n\n", 1)


out = {}
# ------------------------------------------------------------------------------------------------ e_attempt_schema_v1t
t = load(P1 / "e_attempt_schema_v1.py")
t = head(t, """e_attempt_schema_v1t (package 2d, 2026-11-15; amendment v6.2 V2 in force, user-confirmed "确认 v6.2 1a44d42beb3d";
PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.1, design PASS CODEX_REVIEW_ATTEMPT32). Derived from the frozen
e_attempt_schema_v1 (e4515a41...) by P2D_BUILD_PARTS/derive_schema_gates_ledger_v1t.py; calibration line only. Changes:
- a second record type in the `rulings` map: the time-limit extension (schema skillformer_timelimit_extension_v1),
  valid ONLY for the ORIGINAL batch-1 attempt of ucal_out_1001: plan, attempt id, request, stage-1 and stage-2 records
  and the failure record SHA (which fixes the whole failure file, phase "training" included) are code constants, and
  the failure projection must equal the eligible values; validate_ruling dispatches on the schema;
- disposition TIME_LIMIT_EXTENDED for that attempt with its record: it may be followed by another attempt (at most
  one per history), it is not a retry (retries count only INFRA_OOM_EVIDENCE) and requeue_eligible is true when it is
  the last attempt;
- every other rule, shape and the tier-B ruling are unchanged.""")
t = swap(t, 'DISPOSITIONS = ("NEVER_STARTED", "INFRA_OOM_EVIDENCE", "OPEN", "CLOSED")',
         'DISPOSITIONS = ("NEVER_STARTED", "INFRA_OOM_EVIDENCE", "OPEN", "CLOSED", "TIME_LIMIT_EXTENDED")  # v1t')
t = swap(t, '''RULINGS = ("REGISTERED_OOM", "NOT_OOM")
''', '''RULINGS = ("REGISTERED_OOM", "NOT_OOM")

# v1t: the amendment v6.2 time-limit extension, bound to the ORIGINAL attempt (design V2 section 3.1, round 1 B2)
SCHEMA_EXTENSION = "skillformer_timelimit_extension_v1"
EXTENSION_KEYS = frozenset({"schema", "attempt_id", "failure_record_sha256", "amendment_excerpt_sha256",
                            "user_decision_verbatim", "decided_at_utc"})
EXTENSION_VALUE = "TIME_LIMIT_EXTENSION"
V62_EXCERPT_SHA256 = "1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4"
V62_DECISION_VERBATIM = "确认 v6.2 1a44d42beb3d"
ORIGINAL = {
    "plan_schema": "skillformer_ucal_plan_v1",
    "plan_sha256": "ce286e9e0736f684f5e6c3a8886abeab97a8dde6c52fb4862713ae868e03e2f2",
    "run_id": "ucal_out_1001", "head": "output_only_frozen_D",
    "attempt_id": "s2_k1_ucal_out_1001",
    "request_sha256": "b56d29e57041be556a03a330118973a317855e938a710b95bdeadd3aa87d5079",
    "stage1": {"status": "FAILED", "readback_entry": "a4_s2u_ce286e9e_b1_r1",
               "summary_sha256": "bae60c3bb9a1b354cf9a49e2cfb21583c4afe3e0d0e5bbb478773e82ab97da18"},
    "stage2": {"status": "FAILED_ACCEPTED", "evidence_entry": "a4_s2u_ce286e9e_b1_e1",
               "summary_sha256": "af62aa9dbabc4a5739a06647e9b95b989facb9f951cea2b10aa83d57925d6a33",
               "evidence_rereads_used": 0},
    "failure_record_sha256": "159522360dab05a05201224b64c3f7adfc918be02f8483a918fbaf70e962b5dd",
    "failure_class": "OTHER", "failure_kind": "time_or_authorization_limit",
    "error": "training time budget exceeded",
    "failure_evidence": {"check": "BoundaryError", "phase": "pre_step_check", "raised_by_check": True,
                         "update": 30321},
    "failure_file_phase": "training",  # a fact of the failure record file (fixed by its SHA); prepare v1t re-reads it
}


def _validate_extension(extension, record):
    """v1t: the time-limit extension record for one validated attempt. Valid only for the ORIGINAL attempt (every
    identifying field equal to the constants); returns EXTENSION_VALUE, otherwise refuses."""
    o = ORIGINAL
    _require(isinstance(extension, dict) and set(extension) == EXTENSION_KEYS
             and extension["schema"] == SCHEMA_EXTENSION, "time-limit extension keys or schema differ")
    identity = record["identity"]
    _require(identity["plan_schema"] == o["plan_schema"] and identity["plan_sha256"] == o["plan_sha256"]
             and identity["run_id"] == o["run_id"] and identity["head"] == o["head"],
             "a time-limit extension is valid only for the original batch-1 attempt of ucal_out_1001 (v6.2)")
    _require(record["attempt_id"] == o["attempt_id"] and record["request_sha256"] == o["request_sha256"]
             and record["transport_failed"] is False and record["stage1"] == o["stage1"]
             and record["stage2"] == o["stage2"], "the time-limit extension names an attempt other than the original")
    failure = record["failure"]
    _require(failure is not None and failure["record_sha256"] == o["failure_record_sha256"]
             and failure["failure_class"] == o["failure_class"] and failure["failure_kind"] == o["failure_kind"]
             and failure["error"] == o["error"]
             and all(failure["failure_evidence"].get(k) == v for k, v in o["failure_evidence"].items())
             and type(failure["failure_evidence"].get("raised_by_check")) is bool,
             "the attempt's failure is not the original eligible time-limit failure")
    _require(extension["attempt_id"] == o["attempt_id"]
             and extension["failure_record_sha256"] == o["failure_record_sha256"]
             and extension["amendment_excerpt_sha256"] == V62_EXCERPT_SHA256
             and extension["user_decision_verbatim"] == V62_DECISION_VERBATIM
             and isinstance(extension["decided_at_utc"], str) and re.fullmatch(
                 r"\\d{4}-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\d(\\.\\d+)?(Z|\\+00:00)", extension["decided_at_utc"]) is not None,
             "the time-limit extension record differs from the amendment v6.2 constants")
    return EXTENSION_VALUE


def is_extension(item):
    """v1t: True when a rulings value is a time-limit extension record (by schema; validity is checked separately)."""
    return isinstance(item, dict) and item.get("schema") == SCHEMA_EXTENSION
''')
t = swap(t, '''    from the recorded evidence, and it must carry the user's verbatim reply and its time. Returns the ruling value."""
    _require(isinstance(ruling, dict) and set(ruling) == RULING_KEYS,''',
         '''    from the recorded evidence, and it must carry the user's verbatim reply and its time. Returns the ruling value.
    v1t: a time-limit extension record (schema SCHEMA_EXTENSION) is dispatched to _validate_extension."""
    if is_extension(ruling):
        return _validate_extension(ruling, record)
    _require(isinstance(ruling, dict) and set(ruling) == RULING_KEYS,''')
t = swap(t, '''    same single retry); NOT_OOM or no ruling leaves it CLOSED (stop and report)."""
    if record["transport_failed"]:''', '''    same single retry); NOT_OOM or no ruling leaves it CLOSED (stop and report).
    v1t: the validated extension value gives TIME_LIMIT_EXTENDED (only the original attempt can carry it)."""
    if ruling == EXTENSION_VALUE:
        return "TIME_LIMIT_EXTENDED"
    if record["transport_failed"]:''')
t = swap(t, '''    for position, disposition in enumerate(dispositions[:-1]):
        _require(disposition in ("NEVER_STARTED", "INFRA_OOM_EVIDENCE"),
                 "attempt %d is %s but is followed by another attempt" % (position, disposition))''',
         '''    for position, disposition in enumerate(dispositions[:-1]):
        _require(disposition in ("NEVER_STARTED", "INFRA_OOM_EVIDENCE", "TIME_LIMIT_EXTENDED"),
                 "attempt %d is %s but is followed by another attempt" % (position, disposition))
    _require(dispositions.count("TIME_LIMIT_EXTENDED") <= 1, "more than one time-limit extension in one history")''')
t = swap(t, '''    if dispositions[-1] == "NEVER_STARTED":
        return True
    if dispositions[-1] == "INFRA_OOM_EVIDENCE":''', '''    if dispositions[-1] in ("NEVER_STARTED", "TIME_LIMIT_EXTENDED"):  # v1t: the extended original is requeued once
        return True
    if dispositions[-1] == "INFRA_OOM_EVIDENCE":''')
out["e_attempt_schema_v1t.py"] = t

# ------------------------------------------------------------------------------------------------ eng_gates_v2t
t = load(P1 / "eng_gates_v2.py")
t = head(t, """eng_gates_v2t (package 2d, 2026-11-15; PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.2, design PASS
CODEX_REVIEW_ATTEMPT32). Derived from the frozen eng_gates_v2 (ec5d9944...) by
P2D_BUILD_PARTS/derive_schema_gates_ledger_v1t.py; calibration line only. Changes: imports e_attempt_schema_v1t; in
classify_calibration_row, a last attempt whose rulings carry a valid time-limit extension (only the original batch-1
attempt of ucal_out_1001 can) is REQUEUE_UNDER_APPROVAL with cause TIME_LIMIT_EXTENSION; every later attempt is
classified exactly as before, so a time limit under the new cap is STOP_REPORT TIME_LIMIT (no second extension can
exist). Nothing else changes; the E classifier is not used by the calibration line.""")
t = swap(t, "import e_attempt_schema_v1 as sch\n", "import e_attempt_schema_v1t as sch\n")
t = swap(t, '''    if status2 == "FAILED_ACCEPTED":
        failure = last["failure"]
        if failure["failure_class"] == "NUMERIC":
            return _cal_result("CAL_STOP_STABILITY", "NUMERIC", **common)''', '''    if status2 == "FAILED_ACCEPTED":
        failure = last["failure"]
        extension = (rulings or {}).get(last["attempt_id"])
        if sch.is_extension(extension):  # v2t: amendment v6.2 (validated: only the original attempt)
            sch.validate_ruling(extension, last)
            return _cal_result("REQUEUE_UNDER_APPROVAL", "TIME_LIMIT_EXTENSION", **common)
        if failure["failure_class"] == "NUMERIC":
            return _cal_result("CAL_STOP_STABILITY", "NUMERIC", **common)''', count=1)
out["eng_gates_v2t.py"] = t

# ------------------------------------------------------------------------------------------------ attempt_ledger_v1t
t = load(STEP2 / "attempt_ledger_v1.py")
assert t.startswith('# -*- coding: utf-8 -*-\n"""')
t = head(t, """attempt_ledger_v1t (package 2d, 2026-11-15; PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.3, design PASS
CODEX_REVIEW_ATTEMPT32). Derived from the frozen attempt_ledger_v1 (dc298e92...) by
P2D_BUILD_PARTS/derive_schema_gates_ledger_v1t.py. Changes: imports e_attempt_schema_v1t and eng_gates_v2t (the
time-limit extension of amendment v6.2 travels in the existing `rulings` argument); file formats and events are
unchanged, so it reads and writes the same LEDGER_S2 as v1.""")
t = swap(t, "import e_attempt_schema_v1 as sch\nimport eng_gates_v2 as gates\n",
         "import e_attempt_schema_v1t as sch\nimport eng_gates_v2t as gates\n")
out["attempt_ledger_v1t.py"] = t

OUT.mkdir(exist_ok=True)
for name, text in out.items():
    (OUT / name).write_bytes(text.encode("utf-8"))
    print(name, hashlib.sha256(text.encode("utf-8")).hexdigest())
