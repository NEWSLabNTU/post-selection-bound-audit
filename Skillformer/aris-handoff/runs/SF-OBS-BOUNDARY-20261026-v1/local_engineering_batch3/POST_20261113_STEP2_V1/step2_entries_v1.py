# -*- coding: utf-8 -*-
"""Write-once local entry layouts of the step-2 readbacks (package 2a; PACKAGE2_DESIGN_ADDENDUM_V2 sections 3.2, 3.3,
3.8). One module defines them so accept v16 (stage 1), accept_evidence_v1 (C7) and build_u_inputs_v1 cannot drift.

Stage-1 entry <entries>/<readback_entry>/ (written by accept v16):
- STAGE1_SUMMARY.json, canonical, schema skillformer_step2_stage1_summary_v1:
  {schema, entry, batch_entry, plan_sha256, batch_status, runs {run_id: RUN1}}
  RUN1 = {attempt_id, request_sha256, status (e_attempt_schema_v1 STAGE1), not_started_cause|null,
          checkpoint {present bool, bytes int|null, sha256 hex|null}|null   (null only for never-started runs),
          prefix_names [str]|null, completion_sha256 hex|null, pins {relative path: {bytes, sha256, truncated}}}
  The ledger's stage1.summary_sha256 is this file's SHA-256.
- completion/<run_id>.json: the completion receipt bytes returned in stage 1 (only when completion_sha256 is set).
Evidence entry <entries>/<evidence_entry>/ (written by accept_evidence_v1):
- EVIDENCE_SUMMARY.json, canonical, schema skillformer_step2_evidence_summary_v1:
  {schema, entry, stage1_entry, plan_sha256, reread bool, runs {run_id: RUN2}}
  RUN2 = {attempt_id, request_sha256, status (e_attempt_schema_v1 STAGE2), reason str|null,
          returned {RETURNED_PATH: sha256}}
  The ledger's stage2.summary_sha256 is this file's SHA-256.
- returned/<run_id>/<RETURNED_PATH>: the returned bytes (only paths in artifacts v8 RETURNED_PATHS).
Pure apart from reading and exclusively writing these files; standard library + e_attempt_schema_v1 + artifacts v8.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import e_attempt_schema_v1 as sch
import stabilization_artifacts_v8 as art
from formal_data_boundary_v3 import canonical

SCHEMA_STAGE1 = "skillformer_step2_stage1_summary_v1"
SCHEMA_EVIDENCE = "skillformer_step2_evidence_summary_v1"
STAGE1_NAME, EVIDENCE_NAME = "STAGE1_SUMMARY.json", "EVIDENCE_SUMMARY.json"
S1_KEYS = frozenset({"schema", "entry", "batch_entry", "plan_sha256", "batch_status", "runs"})
RUN1_KEYS = frozenset({"attempt_id", "request_sha256", "status", "not_started_cause", "checkpoint", "prefix_names",
                       "completion_sha256", "pins"})
CKPT_KEYS = frozenset({"present", "bytes", "sha256"})
PIN_KEYS = frozenset({"bytes", "sha256", "truncated"})
S2_KEYS = frozenset({"schema", "entry", "stage1_entry", "plan_sha256", "reread", "runs"})
RUN2_KEYS = frozenset({"attempt_id", "request_sha256", "status", "reason", "returned"})
BATCH_STATUSES = ("ALL_RUNS_ENDED", "PAUSED_AFTER_FAILURE")
COMPLETION_CAP = 1 << 20
RETURNED_CAP = 512 << 20


class EntryError(ValueError):
    """A malformed or tampered entry: stop and report."""


def require(ok, message):
    if not ok:
        raise EntryError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _hex(value):
    return isinstance(value, str) and sch.SHA_RE.fullmatch(value) is not None


def check_stage1(summary):
    require(isinstance(summary, dict) and set(summary) == S1_KEYS and summary["schema"] == SCHEMA_STAGE1,
            "stage-1 summary keys or schema differ")
    require(sch._is_entry(summary["entry"]) and sch._is_entry(summary["batch_entry"]) and _hex(summary["plan_sha256"])
            and summary["batch_status"] in BATCH_STATUSES, "stage-1 summary header malformed")
    runs = summary["runs"]
    require(isinstance(runs, dict) and runs, "stage-1 summary has no runs")
    for run_id, run in runs.items():
        require(isinstance(run, dict) and set(run) == RUN1_KEYS, run_id + ": stage-1 run keys differ")
        require(isinstance(run["attempt_id"], str) and run["attempt_id"].endswith(run_id)
                and _hex(run["request_sha256"]) and run["status"] in sch.STAGE1, run_id + ": stage-1 run malformed")
        never = run["status"] in sch.NEVER_STARTED
        require((run["not_started_cause"] is not None) == never, run_id + ": not_started_cause only for never-started")
        ckpt = run["checkpoint"]
        if never:
            require(ckpt is None, run_id + ": a never-started run has no checkpoint observation")
        elif run["status"] == "UNKNOWN" and ckpt is None:
            pass  # a batch that ended without per-run classes: UNKNOWN, OPEN, never evidence (no stage 2 follows)
        else:  # every COMPLETE/FAILED run is observed (carry-forward item 4: UNOBSERVED never appears)
            require(isinstance(ckpt, dict) and set(ckpt) == CKPT_KEYS and type(ckpt["present"]) is bool,
                    run_id + ": checkpoint observation missing")
            if ckpt["present"]:
                require(type(ckpt["bytes"]) is int and ckpt["bytes"] > 0 and _hex(ckpt["sha256"]),
                        run_id + ": present checkpoint without size/SHA")
            else:
                require(ckpt["bytes"] is None and ckpt["sha256"] is None, run_id + ": absent checkpoint carries a SHA")
        names = run["prefix_names"]
        require(names is None or (isinstance(names, list) and all(isinstance(n, str) for n in names)),
                run_id + ": prefix listing malformed")
        require(run["completion_sha256"] is None or _hex(run["completion_sha256"]), run_id + ": completion SHA")
        require(run["completion_sha256"] is None or run["status"] == "COMPLETE",
                run_id + ": only a COMPLETE run carries a completion receipt")
        pins = run["pins"]
        require(isinstance(pins, dict) and all(
            isinstance(p, str) and isinstance(v, dict) and set(v) == PIN_KEYS and type(v["bytes"]) is int
            and v["bytes"] >= 0 and _hex(v["sha256"]) and type(v["truncated"]) is bool for p, v in pins.items()),
            run_id + ": pins malformed")
    return summary


def check_evidence(summary):
    require(isinstance(summary, dict) and set(summary) == S2_KEYS and summary["schema"] == SCHEMA_EVIDENCE,
            "evidence summary keys or schema differ")
    require(sch._is_entry(summary["entry"]) and sch._is_entry(summary["stage1_entry"])
            and _hex(summary["plan_sha256"]) and type(summary["reread"]) is bool, "evidence summary header malformed")
    runs = summary["runs"]
    require(isinstance(runs, dict) and runs, "evidence summary has no runs")
    for run_id, run in runs.items():
        require(isinstance(run, dict) and set(run) == RUN2_KEYS and run["status"] in sch.STAGE2
                and isinstance(run["attempt_id"], str) and run["attempt_id"].endswith(run_id)
                and _hex(run["request_sha256"]), run_id + ": evidence run malformed")
        require(run["reason"] is None or isinstance(run["reason"], str), run_id + ": reason malformed")
        returned = run["returned"]
        require(isinstance(returned, dict) and set(returned) <= set(art.RETURNED_PATHS)
                and all(_hex(v) for v in returned.values()), run_id + ": returned paths outside RETURNED_PATHS")
    return summary


def load(folder, name, check):
    """(summary, sha256) of an entry's summary file; strict canonical bytes."""
    path = Path(folder) / name
    require(path.is_file() and not path.is_symlink(), "entry summary missing: %s" % path)
    raw = path.read_bytes()
    try:
        value = sch.strict_loads(raw)
    except sch.AttemptSchemaError as exc:
        raise EntryError("entry summary is not canonical strict JSON: %s" % exc) from exc
    return check(value), sha(raw)


def load_stage1(entries, entry):
    folder = Path(entries) / entry
    summary, digest = load(folder, STAGE1_NAME, check_stage1)
    require(summary["entry"] == entry, "the stage-1 summary names another entry")
    return summary, digest, folder


def load_evidence(entries, entry):
    folder = Path(entries) / entry
    summary, digest = load(folder, EVIDENCE_NAME, check_evidence)
    require(summary["entry"] == entry, "the evidence summary names another entry")
    return summary, digest, folder


def completion_path(folder, run_id):
    return Path(folder) / "completion" / (run_id + ".json")


def returned_path(folder, run_id, rel):
    require(rel in art.RETURNED_PATHS, "not a returned path: " + rel)
    return Path(folder) / "returned" / run_id / rel


def pinned_file(path, expected, cap):
    """{path, sha256} of an existing write-once entry file whose bytes equal `expected`."""
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), "entry file missing: %s" % path)
    require(path.stat().st_size <= cap, "entry file too large: %s" % path)
    raw = path.read_bytes()
    require(sha(raw) == expected, "entry file differs from its recorded SHA: %s" % path)
    return {"path": str(path.resolve()), "sha256": expected}


def write_new(path, raw):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as handle:
        handle.write(raw)
    return sha(raw)


def dumps(value):
    return canonical(value)
