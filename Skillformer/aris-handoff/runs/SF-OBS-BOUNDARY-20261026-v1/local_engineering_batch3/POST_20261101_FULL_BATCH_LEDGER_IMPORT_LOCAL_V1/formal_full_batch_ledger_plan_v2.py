"""Versioned full-batch plan gate with the legacy first-D0 import guard.

v1 is preserved.  v2 reuses every v1 ledger/coverage check and adds one
pre-import rule: the already extracted first D0 parent may not be scheduled
while it is still represented as NOT_STARTED in the role ledger.  Until its
separately approved receipt import completes, it must be explicitly deferred.
"""
from __future__ import annotations

import json
import sys

import formal_full_batch_ledger_plan_v1 as v1


FIRST_D0_PENDING_IMPORT = "2021.05.14.00.01.18_veh-30"
DEFER_REASON = "legacy_first_d0_pending_receipt_import"

Refused = v1.Refused
CONTRACT = v1.CONTRACT


def validate_full_plan(spec, spec_sha):
    result = v1.validate_full_plan(spec, spec_sha)
    scheduled = {
        parent
        for batch in spec["batches"]
        for parent in batch["parents"]
    }
    if FIRST_D0_PENDING_IMPORT in scheduled:
        raise Refused(
            "the legacy first D0 parent is forbidden from scheduling before its receipt import"
        )
    deferred = {
        row["parent_log"]: row
        for row in spec["deferred"]
    }
    row = deferred.get(FIRST_D0_PENDING_IMPORT)
    if row is not None:
        v1.require(
            row["state"] == "NOT_STARTED"
            and row["reason"] == DEFER_REASON
            and isinstance(row["decision_reference"], str)
            and row["decision_reference"],
            "legacy first D0 deferral fields differ",
        )
        result = dict(result)
        result["legacy_first_d0_preimport_guard"] = "DEFERRED_NOT_SCHEDULABLE"
    return result


def run(mode, spec_path, spec_sha, output):
    spec, _ = v1.read_canonical(spec_path, spec_sha, "input spec")
    if mode == "plan":
        value = validate_full_plan(spec, spec_sha)
    elif mode == "reconcile":
        value = v1.reconcile_heads(spec, spec_sha)
    else:
        raise Refused("mode must be plan or reconcile")
    v1.write_output(output, value)
    return value


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        v1.require(
            len(argv) == 4,
            "usage: formal_full_batch_ledger_plan_v2.py plan|reconcile SPEC SHA OUTPUT",
        )
        result = run(argv[0], argv[1], argv[2], argv[3])
    except (Refused, OSError, ValueError, KeyError, TypeError, UnicodeError,
            json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"],
                      "schema": result["schema"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
