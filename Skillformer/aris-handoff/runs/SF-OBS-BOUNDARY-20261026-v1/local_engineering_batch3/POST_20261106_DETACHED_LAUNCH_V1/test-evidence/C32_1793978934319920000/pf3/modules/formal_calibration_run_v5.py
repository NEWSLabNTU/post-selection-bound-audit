"""R05 dedicated A4 calibration gate; contract sections 5/9/12 and A4 plan.
v4/v3 (review 062): bound to the v5 data layer; logic unchanged.
v2 (scale-up 2026-10-29): uses training v3 (v4 store); calibration gate unchanged.

Only separately approved D0/V0 codec-1, full/raw and full/output-only jobs run.
K is already frozen, while final U/grid/codec-2 choices are calibration outputs.
This entry never borrows engineering authorization or changes registration.
"""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import BoundaryError, argument_entries, canonical, read_verified, require
from formal_data_supervisor_v3 import bounded_call
from formal_training_boundary_v6 import common_gate, read_training_controls, registered_constants
from formal_training_run_v5 import accept_candidate, parser, training_worker as standard_worker
from formal_training_run_v6 import training_worker as diagnostic_worker

K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"
CALIBRATION_FILE = "formal_calibration_run_v5.py"


def frozen_k(prereg):
    """Check actual K values in the exact user-authorized registration bytes.

    Evidence references are required but not opened here. Their verification
    belongs to the human-approved K freeze, not to a new input-data read.
    """
    item = prereg["unresolved"][K_ITEM]
    require(item.get("status") == "FROZEN" and item.get("basis") and item.get("frozen_by")
            and item.get("evidence"), "A4 requires an approved K freeze with evidence")
    values = item.get("value", {})
    for key, candidates in (("K_E", [4, 6, 8, 12, 16]), ("K_M", [2, 3, 4]), ("K_N", [2, 3])):
        require(type(values.get(key)) is int and values[key] in candidates,
                "frozen K is outside the registered candidate set")
    require(type(values.get("n_min")) is int and values["n_min"] == 30, "frozen n_min differs")
    for evidence in item["evidence"]:
        require(isinstance(evidence.get("path"), str) and evidence["path"]
                and isinstance(evidence.get("sha256"), str) and len(evidence["sha256"]) == 64
                and all(c in "0123456789abcdef" for c in evidence["sha256"]), "K freeze evidence malformed")


def calibration_gate(data, hashes, output):
    scope = common_gate(data, hashes, output, "calibration_pilot")
    request, auth, spec = scope["request"], scope["auth"], scope["request"]["training"]
    require(auth.get("purpose") == "A4_calibration_only" and request.get("not_confirmatory") is True,
            "dedicated A4 purpose and calibration-only declaration required")
    codes = request.get("calibration_code_sha256", {})
    require(set(codes) == {CALIBRATION_FILE} and codes == auth.get("calibration_tool_sha256"),
            "calibration tool authorization missing")
    read_verified(Path(__file__).resolve(), codes[CALIBRATION_FILE])
    registered_constants(scope["prereg"])
    frozen_k(scope["prereg"])
    stage = request.get("calibration_stage")
    if stage == "codec-1":
        require(spec["kind"] == "codec-1" and spec.get("seed") == 1
                and type(spec.get("epochs")) is int and 1 <= spec["epochs"] <= 400,
                "A4 codec-1 seed/epochs differ")
    else:
        require(stage in {"raw", "output_only"} and spec["kind"] == "s6", "not an A4 stage")
        head = {"raw": "raw_waypoint", "output_only": "output_only_frozen_D"}[stage]
        require(spec.get("head") == head and spec.get("q") == "full"
                and spec.get("seed") == 1001 and spec.get("learning_rate") == 3e-4
                and spec.get("codec_id") == "codec-1", "A4 q/head/seed/rate/codec differs")
        require(request.get("updates_are_provisional") is True, "pilot horizon is not final U")
        require(type(spec.get("updates")) is int and spec["updates"] >= 20
                and spec["updates"] % 20 == 0, "explicit pilot horizon must allow twenty validations")
        if stage == "output_only":
            require(isinstance(request.get("codec"), dict), "new codec completion reference required")
    return scope


def select_worker(scope):
    return diagnostic_worker if scope["request"].get("diagnostic_observation") is True else standard_worker


def run(entries, extra_entries, output):
    started = time.monotonic()
    data, hashes = read_training_controls(entries, extra_entries)
    scope = calibration_gate(data, hashes, output)
    expiry = datetime.fromisoformat(scope["auth"]["expires_at"])
    seconds_left = (expiry - datetime.now(timezone.utc)).total_seconds()
    deadline = min(started + scope["request"]["limits"]["seconds"], time.monotonic() + seconds_left)
    candidate = bounded_call(select_worker(scope), (scope, deadline), deadline)
    return accept_candidate(scope, candidate, deadline)


def main(argv=None):
    args = parser().parse_args(argv)
    extras = {name: (getattr(args, name), getattr(args, name + "_sha256"))
              for name in ("preregistration", "old_assets")}
    try:
        result = run(argument_entries(args), extras, args.output)
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
