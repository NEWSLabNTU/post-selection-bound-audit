"""Full-batch acceptance validator v5 for the role-aware rchar formula.

The reviewed v4 validator remains unchanged.  This wrapper changes only the
rchar-formula check: D0/A retain v4 arithmetic and V0 uses the approved 1.1
multiplier from formal_rchar_formula_v5.py.  Every v4 ledger, runtime, grid,
receipt, ratio, control-upload and ordering check remains active.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import types
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE_PATH = (HERE.parent / "POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_V1" /
             "validate_full_batch_acceptance_v4.py")
TOOLS = Path(__file__).resolve().parents[4] / "tools"
BASE_SHA256 = "7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067"
FORMULA_V5_SHA256 = "8c18be8afb344862688731f3e31c6bae534c5168e0d960c8d32b97200e53a7cd"


def load_exact(name: str, path: Path, expected_sha256: str):
    raw = path.read_bytes()
    actual = hashlib.sha256(raw).hexdigest()
    if actual != expected_sha256:
        raise RuntimeError("pinned validator-v5 dependency differs: " + path.name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


base = load_exact("_skillformer_full_acceptance_v4_for_v5", BASE_PATH, BASE_SHA256)
formula_v5 = load_exact("_skillformer_rchar_formula_v5_for_acceptance",
                        TOOLS / "formal_rchar_formula_v5.py", FORMULA_V5_SHA256)
Refused = base.Refused
require = base.require


def validate_role_aware_formula(limits, receipt, role):
    expected = formula_v5.rchar_limit_bytes(
        role, limits["shard_bytes"], limits["map_bytes"], limits["max_records"])
    require(limits["rchar_limit"] == expected,
            "hard-limit rchar formula differs from adopted role-aware v5")
    provenance = receipt.get("rchar_formula")
    legacy = base.v3.rchar_formula
    require(isinstance(provenance, dict)
            and provenance.get("version") == legacy.FORMULA_VERSION
            and provenance.get("max_records") == limits["max_records"]
            and provenance.get("record_term_bytes_per_max_record")
                == legacy.RECORD_TERM_BYTES_PER_MAX_RECORD,
            "receipt rchar formula provenance differs")
    return expected


def validate_limits_and_receipt(row, receipt, role, parent):
    limits, checked, wall = base.v3._OLD_VALIDATE_LIMITS(
        row, receipt, role, parent)
    validate_role_aware_formula(limits, receipt, role)
    return limits, checked, wall


def validate(spec_path, spec_sha, output):
    output_path = Path(output).resolve()
    original = base.v2.validate_limits_and_receipt
    base.v2.validate_limits_and_receipt = validate_limits_and_receipt
    try:
        # v4 itself creates a nested temporary name.  Keep the intermediate
        # root short so a long evidence path cannot cross the Windows limit.
        with tempfile.TemporaryDirectory(prefix="sf-accept-v5-") as tmp:
            result = base.validate(spec_path, spec_sha,
                                   str(Path(tmp) / "inner.json"))
    finally:
        base.v2.validate_limits_and_receipt = original
    result = dict(result)
    result["schema"] = "skillformer_full_batch_acceptance_validation_v5"
    result["role_aware_rchar_validation"] = {
        "formula_sha256": FORMULA_V5_SHA256,
        "formula_version": formula_v5.FORMULA_VERSION,
        "v0_multiplier_numerator": formula_v5.V0_MULTIPLIER_NUMERATOR,
        "v0_multiplier_denominator": formula_v5.V0_MULTIPLIER_DENOMINATOR,
        "receipt_payload_provenance_note": (
            "receipt v6 preserves the legacy v4 provenance fields while its "
            "pinned v5 wrapper validates the role-aware supervisor result"
        ),
    }
    result["validator_v4_sha256"] = BASE_SHA256
    final_path = base.v1.new_output(str(output_path))
    with open(final_path, "xb") as handle:
        handle.write(base.v1.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_full_batch_acceptance_v5.py SPEC SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, RuntimeError, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({
        "status": result["status"],
        "batch_id": result["batch_id"],
        "accepted_parent_count": len(result["accepted_parents"]),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
