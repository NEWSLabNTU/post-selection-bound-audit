# -*- coding: utf-8 -*-
"""Dedicated gate and entry for one run of batch E, the engineering-coverage batch (FORMAL_GRID_CHAIN_DESIGN_V5
section 2.1; DELEGATED_DECISIONS_V5 D3 "Entry and the approval source of U").

Derived from formal_diag_calibration_run_v1 and bound to boundary v16 / run v16 (trainer v7, native v4, recorder v1).
- Purpose `engineering_coverage_E` under the `calibration_pilot` authorization: not confirmatory, engineering only.
  Its products never enter formal selection, U or B scoring. It needs no S6 freeze, reads no B and changes no
  registration. K must be frozen, as for every D0/V0 training.
- The E plan is user-approved and pinned: the request names its path and SHA-256, and the authorization repeats the
  SHA. Schema `skillformer_e_plan_v1`:
  {schema, contract_id, purpose, branch "L"|"Q", segment "L"|"Q1"|"Q2a"|"Q2b"|"Edet", U, attention,
   grids {raw_waypoint, output_only_frozen_D, joint_original}, u_sources {compute_u, confirmation, rulings|null},
   q_lock {path, sha256}|null, runs [{run_id, q, head, learning_rate, seed, updates}]}.
- U's approval source: u_approval_check_v1 on the pinned compute_u output, the user's confirmation and, on the pending
  path, the user's rulings. The plan's U must be the approved U.
- Branch and attention: L trains standard attention and Q trains qk_rms (step-2 decision D1 and the Q branch).
- Q segments:
  - the first segment (Q1) runs q full at 1e-3;
  - the second (Q2a / Q2b) needs the pinned lock_q_grid_v1 output, whose decision names that segment and whose grid
    is the plan's.
- The run: the request's `e_run_id` names one plan row. q, head, learning rate, seed and update count must equal that
  row. Attention must equal the plan's, and `registered_learning_rates` must be the plan's grid for the head. The
  update count is U, or 960 for the E-det segment.
"""
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import CONTRACT, BoundaryError, argument_entries, canonical, read_verified, require
from formal_data_supervisor_v3 import bounded_call
from formal_training_boundary_v16 import common_gate, read_training_controls, registered_constants
from formal_training_run_v16 import accept_candidate, parser, training_worker
from u_approval_check_v1 import UApprovalError, check_u_approval

K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"
ENTRY_FILES = ("formal_eng_coverage_run_v1.py", "u_approval_check_v1.py")
PURPOSE = "engineering_coverage_E"
PLAN_SCHEMA = "skillformer_e_plan_v1"
ATTENTION = {"L": "standard", "Q": "qk_rms"}
SEGMENTS = {"L": ("L", "Edet"), "Q": ("Q1", "Q2a", "Q2b", "Edet")}
HEADS = ("raw_waypoint", "output_only_frozen_D", "joint_original")
QS = ("full", "ego_only", "ego_map")
SEEDS = (1001, 1002, 1003)
EDET_UPDATES = 960
Q_LOCK = {"Q2a": ("Q-a", [1e-4, 3e-4, 1e-3]), "Q2b": ("Q-b", [3e-5, 1e-4, 3e-4])}


def frozen_k(prereg):
    """The diagnostic entry's check, verbatim: the user-authorized K freeze with evidence references."""
    item = prereg["unresolved"][K_ITEM]
    require(item.get("status") == "FROZEN" and item.get("basis") and item.get("frozen_by")
            and item.get("evidence"), "batch E requires an approved K freeze with evidence")
    values = item.get("value", {})
    for key, candidates in (("K_E", [4, 6, 8, 12, 16]), ("K_M", [2, 3, 4]), ("K_N", [2, 3])):
        require(type(values.get(key)) is int and values[key] in candidates,
                "frozen K is outside the registered candidate set")
    require(type(values.get("n_min")) is int and values["n_min"] == 30, "frozen n_min differs")
    for evidence in item["evidence"]:
        require(isinstance(evidence.get("path"), str) and evidence["path"]
                and isinstance(evidence.get("sha256"), str) and len(evidence["sha256"]) == 64
                and all(c in "0123456789abcdef" for c in evidence["sha256"]), "K freeze evidence malformed")


def _pinned(entry, label):
    require(isinstance(entry, dict) and set(entry) == {"path", "sha256"} and isinstance(entry["path"], str)
            and Path(entry["path"]).is_absolute(), label + " reference differs")
    return read_verified(entry["path"], entry["sha256"])


def check_plan(plan, spec, run_id, approved_u):
    """The plan's own consistency, then the run against its plan row."""
    branch, segment = plan.get("branch"), plan.get("segment")
    require(plan.get("schema") == PLAN_SCHEMA and plan.get("contract_id") == CONTRACT
            and plan.get("purpose") == PURPOSE and branch in SEGMENTS and segment in SEGMENTS[branch]
            and plan.get("attention") == ATTENTION[branch] and plan.get("U") == approved_u,
            "E plan schema, branch, segment, attention or U differs")
    grids = plan.get("grids")
    require(isinstance(grids, dict) and set(grids) == set(HEADS)
            and all(isinstance(g, list) and g and len(set(g)) == len(g) and all(type(r) is float for r in g)
                    for g in grids.values()), "E plan grids differ")
    rows = plan.get("runs")
    require(isinstance(rows, list) and rows and len({row.get("run_id") for row in rows}) == len(rows),
            "E plan runs differ")
    row = next((row for row in rows if row.get("run_id") == run_id), None)
    require(row is not None and set(row) == {"run_id", "q", "head", "learning_rate", "seed", "updates"}
            and row["q"] in QS and row["head"] in HEADS and row["seed"] in SEEDS
            and row["learning_rate"] in grids[row["head"]], "the run is not a valid row of the E plan")
    expected_updates = EDET_UPDATES if segment == "Edet" else approved_u
    require(row["updates"] == expected_updates, "the plan row's update count is neither U nor the E-det length")
    if segment == "Q1":
        require(row["q"] == "full" and row["learning_rate"] == 1e-3 and row["head"] != "joint_original",
                "the first Q segment runs q full at 1e-3 on the two main arms")
    require(all(spec.get(key) == row[key] for key in ("q", "head", "learning_rate", "seed", "updates"))
            and spec.get("attention") == plan["attention"]
            and spec.get("registered_learning_rates") == grids[row["head"]],
            "the training block differs from its E plan row")
    return row


def check_q_lock(plan, lock_raw):
    """The second Q segment follows the pinned lock_q_grid_v1 output; no other segment carries a lock."""
    if plan["segment"] not in Q_LOCK:
        require(lock_raw is None and plan.get("q_lock") is None, "only the second Q segment carries a grid lock")
        return None
    decision, grid = Q_LOCK[plan["segment"]]
    require(lock_raw is not None, "the second Q segment needs the grid lock")
    lock = json.loads(lock_raw)
    require(isinstance(lock, dict) and lock.get("decision") == decision and lock.get("grid") == grid
            and plan["grids"]["raw_waypoint"] == plan["grids"]["output_only_frozen_D"] == grid,
            "the second Q segment does not follow the locked grid")
    return lock


def eng_gate(data, hashes, output):
    scope = common_gate(data, hashes, output, "calibration_pilot")
    request, auth, spec = scope["request"], scope["auth"], scope["request"]["training"]
    require(auth.get("purpose") == PURPOSE and request.get("not_confirmatory") is True
            and request.get("engineering_only") is True, "dedicated E purpose and engineering-only declaration required")
    codes = request.get("engineering_code_sha256", {})
    require(set(codes) == set(ENTRY_FILES) and codes == auth.get("engineering_tool_sha256"),
            "E entry authorization missing")
    here = Path(__file__).resolve().parent
    for name in ENTRY_FILES:
        read_verified(here / name, codes[name])
    registered_constants(scope["prereg"])
    frozen_k(scope["prereg"])
    require(spec.get("kind") == "s6" and spec.get("device") == "cuda:0", "batch E runs S6 on the GPU")
    plan_entry = request.get("e_plan")
    require(isinstance(plan_entry, dict) and auth.get("e_plan_sha256") == plan_entry.get("sha256"),
            "the E plan is not the approved one")
    plan = json.loads(_pinned(plan_entry, "E plan"))
    sources = plan.get("u_sources")
    require(isinstance(sources, dict) and set(sources) == {"compute_u", "confirmation", "rulings"},
            "E plan U sources differ")
    try:
        approval = check_u_approval(_pinned(sources["compute_u"], "compute_u output"),
                                    _pinned(sources["confirmation"], "U confirmation"), plan.get("U"),
                                    None if sources["rulings"] is None else _pinned(sources["rulings"], "U rulings"))
    except UApprovalError as exc:
        raise BoundaryError("U approval: " + str(exc)) from exc
    check_plan(plan, spec, request.get("e_run_id"), approval["U"])
    check_q_lock(plan, None if plan.get("q_lock") is None else _pinned(plan["q_lock"], "Q grid lock"))
    if spec["head"] != "raw_waypoint":
        require(isinstance(request.get("codec"), dict) and spec.get("codec_id") == "codec-1",
                "codec-1 completion reference required")
    scope["e_approval"] = approval
    return scope


def run(entries, extra_entries, output):
    started = time.monotonic()
    data, hashes = read_training_controls(entries, extra_entries)
    scope = eng_gate(data, hashes, output)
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
