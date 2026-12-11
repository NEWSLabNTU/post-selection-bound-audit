"""Local real-entry and formula-negative tests for acceptance validator v5."""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
VALIDATOR = HERE / "validate_full_batch_acceptance_v5.py"
ROOT = HERE.parent
BATCH = ROOT / "SCALEOUT_BATCHES_20261031" / "v0b06"
SPEC = BATCH / "LOCAL_ACCEPTANCE_V2" / "V0B06_FULL_BATCH_ACCEPTANCE_SPEC_V2.json"
SPEC_SHA256 = "ab8545c0e2f8b386d55ed6b79a566afe1cb50da76d9da465b70f75a89c1f7ef1"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def load_validator():
    spec = importlib.util.spec_from_file_location("acceptance_v5_under_test", VALIDATOR)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def main():
    require(hashlib.sha256(SPEC.read_bytes()).hexdigest() == SPEC_SHA256,
            "real v0b06 acceptance spec SHA differs")
    module = load_validator()
    acceptance = json.loads(SPEC.read_bytes())
    first = acceptance["receipts"][0]
    limits = json.loads(Path(first["limits"]["path"]).read_bytes())
    receipt = json.loads(Path(first["receipt"]["path"]).read_bytes())

    expected = module.validate_role_aware_formula(limits, receipt, "V0")
    require(expected == limits["rchar_limit"], "real V0 limit did not pass")

    bad = copy.deepcopy(limits)
    bad["rchar_limit"] -= 1
    try:
        module.validate_role_aware_formula(bad, receipt, "V0")
    except module.Refused:
        pass
    else:
        raise AssertionError("altered V0 rchar limit was accepted")

    try:
        module.validate_role_aware_formula(limits, receipt, "B")
    except ValueError:
        pass
    else:
        raise AssertionError("invalid role was accepted")

    with tempfile.TemporaryDirectory(prefix="v0b06-acceptance-v5-") as tmp:
        output = Path(tmp) / "result.json"
        result = module.validate(str(SPEC), SPEC_SHA256, str(output))
        require(result["status"] ==
                "BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY",
                "real-entry status differs")
        require(result["batch_id"] == "v0b06", "real-entry batch differs")
        require(len(result["accepted_parents"]) == 52,
                "real-entry accepted count differs")
        require(output.is_file(), "real-entry output missing")

    payload = {
        "schema": "skillformer_acceptance_v5_test_result_v1",
        "status": "PASS",
        "tests": {
            "real_v0b06_entry": "PASS_52_OF_52",
            "actual_v0_formula_binding": "PASS",
            "altered_rchar_limit_rejected": "PASS",
            "invalid_role_rejected": "PASS",
        },
        "server_connected": False,
        "numeric_arrays_opened": False,
    }
    print(json.dumps(payload, sort_keys=True))


if __name__ == "__main__":
    main()
