# -*- coding: utf-8 -*-
"""Dedicated gate and entry for one run of the 2026-11-08 A4 stabilization diagnostic batch.

Derived from `formal_calibration_run_v13` (A4 calibration gate), bound to boundary v15 / run v15 (trainer v6,
native v4, recorder v1). The amendment entry of 2026-11-08 (AMENDMENT_REQUEST.md) and the user's decisions define
what this gate accepts. Section 3.2 sets the configurations, 3.3 the scope and 3.4 the gates; the user later chose
one 18-run batch and pre-registered A4 reuse of seed 1001.
- Purpose `A4_stabilization_diagnostic_batch`; calibration-only, not confirmatory; frozen K, as for A4.
- Each run is an S6 job on D0/V0 with:
  - q = full;
  - head raw_waypoint or output_only_frozen_D (codec-1);
  - seed in {1001, 1002, 1003};
  - updates = 19,200;
  - diagnostic variant B (lr 3e-4, standard), L (lr 1e-4, standard) or Q (lr 3e-4, qk_rms).
- `diagnostic_observation` is true in the request and in the training block. The request carries the exact
  `diagnostic` recorder block (cadences fixed by the amendment).
- `a4_designated` is true exactly for seed 1001. Whether such a run actually serves as an A4 calibration run is
  decided after the batch, from the pre-registered gates. This entry never decides it.
This entry never borrows engineering authorization, never reads B and never changes the registration.
"""
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import BoundaryError, argument_entries, canonical, read_verified, require
from formal_data_supervisor_v3 import bounded_call
from formal_training_boundary_v15 import common_gate, read_training_controls, registered_constants
from formal_training_run_v15 import accept_candidate, parser, training_worker

K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"
CALIBRATION_FILE = "formal_diag_calibration_run_v1.py"
PURPOSE = "A4_stabilization_diagnostic_batch"
VARIANTS = {"B": 3e-4, "L": 1e-4, "Q": 3e-4}
HEADS = ("raw_waypoint", "output_only_frozen_D")
SEEDS = (1001, 1002, 1003)
UPDATES = 19200
DIAGNOSTIC = {"diag_every": 100, "anomaly_norm": 100.0, "anomaly_gap": 10, "snapshot_every": 960}
MIN_RECORDER_CAP = 1 << 20


def frozen_k(prereg):
    """Same check as the A4 calibration gate: the user-authorized K freeze with evidence references."""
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


def diagnostic_gate(data, hashes, output):
    scope = common_gate(data, hashes, output, "calibration_pilot")
    request, auth, spec = scope["request"], scope["auth"], scope["request"]["training"]
    require(auth.get("purpose") == PURPOSE and request.get("not_confirmatory") is True,
            "dedicated diagnostic purpose and calibration-only declaration required")
    codes = request.get("calibration_code_sha256", {})
    require(set(codes) == {CALIBRATION_FILE} and codes == auth.get("calibration_tool_sha256"),
            "diagnostic entry authorization missing")
    read_verified(Path(__file__).resolve(), codes[CALIBRATION_FILE])
    registered_constants(scope["prereg"])
    frozen_k(scope["prereg"])
    require(request.get("calibration_stage") == "diagnostic" and spec.get("kind") == "s6",
            "not a diagnostic S6 run")
    variant = spec.get("diagnostic_variant")
    require(variant in VARIANTS and spec.get("learning_rate") == VARIANTS[variant]
            and spec.get("head") in HEADS and spec.get("q") == "full" and spec.get("seed") in SEEDS
            and spec.get("codec_id") == "codec-1" and spec.get("updates") == UPDATES
            and spec.get("diagnostic_observation") is True and request.get("diagnostic_observation") is True,
            "diagnostic variant / head / q / seed / rate / horizon differs")
    require(request.get("updates_are_provisional") is True, "diagnostic horizon is not final U")
    require(request.get("a4_designated") is (spec["seed"] == 1001), "A4 designation must be exactly seed 1001")
    block = request.get("diagnostic")
    require(isinstance(block, dict) and set(block) == set(DIAGNOSTIC) | {"recorder_byte_cap"}
            and all(block[key] == value and type(block[key]) is type(value) for key, value in DIAGNOSTIC.items())
            and type(block["recorder_byte_cap"]) is int and block["recorder_byte_cap"] >= MIN_RECORDER_CAP,
            "diagnostic recorder block differs from the amendment")
    if spec["head"] == "output_only_frozen_D":
        require(isinstance(request.get("codec"), dict), "codec-1 completion reference required")
    return scope


def run(entries, extra_entries, output):
    started = time.monotonic()
    data, hashes = read_training_controls(entries, extra_entries)
    scope = diagnostic_gate(data, hashes, output)
    expiry = datetime.fromisoformat(scope["auth"]["expires_at"])
    seconds_left = (expiry - datetime.now(timezone.utc)).total_seconds()
    deadline = min(started + scope["request"]["limits"]["seconds"], time.monotonic() + seconds_left)
    candidate = bounded_call(training_worker, (scope, deadline), deadline)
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
