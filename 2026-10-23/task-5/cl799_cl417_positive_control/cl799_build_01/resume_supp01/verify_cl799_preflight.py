"""Recheck CL799's frozen action inventory under the signed P4 correction."""

import importlib.util
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

import numpy as np


ROOT = Path(__file__).resolve().parent
BUILD = ROOT.parent
T5 = BUILD.parents[1]
STEM = "SUPPLEMENT_01_CL799_P4_CORRECTION"
SUPPLEMENT_SHA = "e22056973da81c964d2297eca8d82425d5f54be8c73f898e2fb1013f9abd62a1"
METRICS = T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/metrics.py"
PINS = {
    BUILD.parent / f"{STEM}.md": SUPPLEMENT_SHA,
    BUILD.parent / f"CLAIMS_{STEM}.txt": "cd9d95bdd49c5b6590f0cc39be35e99347ef4acea29ae4ca75734c6ec0e869cd",
    BUILD / "REPORT_CL799_TRAIN_WINDOW_LEDGERS_STOP.md":
        "308bc13376575dc9fdd4b2e5c03613ae3f64768ce15111126d5a1e93ac2b5062",
    BUILD / "PREFLIGHT_CL799.md": "8af985fbac0cd36036e6387e44fbf43ef01dfdbe53d3ab166ca9e2db54c2fb98",
    BUILD / "verify_cl799_preflight.py": "98c68d3b2c5ae58e200f85c832cf2dd470adbe66a93fc3e483b041525c2899dd",
    METRICS: "98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4",
}


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def scoring_actions(actions, meta, const):
    rows = []
    for kind, slot, candidate in actions:
        rows.append(dict(window_id=meta["window_id"], a_type=kind, o_slot=slot,
                         o_id="" if kind == const.A_S0 else meta["slot_ids"][slot],
                         i_id="" if candidate < 0 else meta["cand_ids"][candidate],
                         J_top1_mm=1.0, D_mm=0.0, G_del_mm=0.0, G_fill_mm=0.0,
                         R_geom_mm=0.0, R_switch_mm=0.0, T6_residual_mm=0.0))
    return rows


def test_window(n, const, ledger, metrics, require):
    k = const.K
    occupied, length = min(n, k), max(n - k, 0)
    slots = ["syn_ego"] + [f"syn_o{o}" for o in range(1, occupied + 1)] + [None] * (k - occupied)
    meta = dict(window_id=f"syn_{n}", slot_ids=slots, cand_ids=[f"syn_i{i}" for i in range(length)],
                N_w=n, vehicle_day="syn_day", recording_id="syn_recording")
    observed = ledger.actions_for(meta)
    expected = [(const.A_S0, -1, -1)]
    expected.extend((const.A_DEL, s, -1) for s in range(1, occupied + 1))
    expected.extend((const.A_REP, s, i) for s in range(1, occupied + 1) for i in range(length))
    counts = {name: sum(a[0] == kind for a in observed)
              for name, kind in (("S0", const.A_S0), ("deletion", const.A_DEL), ("replacement", const.A_REP))}
    print(f"P4 N={n} L={length} observed={json.dumps(counts)} expected={1, occupied, occupied * length} "
          f"ordered_match={observed == expected}", flush=True)
    require(observed == expected, f"P4 ordered action inventory differs for N={n}")

    row = dict(window_id=meta["window_id"], vehicle_day=meta["vehicle_day"], recording_id=meta["recording_id"],
               N_w=n, L_w=length, scorable="True", J_S0_mm=1.0, H_w_mm=0.0, T6_max_abs_mm=0.0)
    actual = scoring_actions(observed, meta, const)
    result = metrics.extract_window(row, actual, meta)
    require((result["J"], result["H"], result["Hdel"]) == (1.0, 0.0, 0.0), "synthetic extractor sanity")
    print(f"COVERAGE_POSITIVE N={n} rows={len(actual)} observed=accepted expected=accepted", flush=True)
    if occupied:
        without_deletion = actual[:1] + actual[2:]
        try:
            metrics.extract_window(row, without_deletion, meta)
        except ValueError as error:
            print(f"COVERAGE_NEGATIVE N={n} removed_slot=1 observed={str(error)!r} expected='action count differs'",
                  flush=True)
            require(str(error) == "action count differs", "scoring refused for the wrong reason")
        else:
            raise ValueError(f"missing deletion was accepted for N={n}")


def main():
    old_path = BUILD / "verify_cl799_preflight.py"
    # Check the old verifier bytes before loading its stable pin and reference helpers.
    import hashlib
    if hashlib.sha256(old_path.read_bytes()).hexdigest() != PINS[old_path]:
        raise ValueError("original preflight verifier changed")
    old = load_module("original_cl799_preflight", old_path)
    for path, expected in PINS.items():
        observed = old.sha(path)
        print(f"SUPPLEMENT_PIN {path.relative_to(T5).as_posix()} observed={observed} expected={expected}", flush=True)
        old.require(path.resolve(strict=True) == path and observed == expected, f"bound source differs: {path}")
    receipt = (BUILD.parent / f"CLAIMS_{STEM}.txt").read_text(encoding="utf-8").splitlines()
    old.require(receipt[-1] == "RESULT: PASS" and receipt.count(f"draft sha256 after fill: {SUPPLEMENT_SHA}") == 1,
                "supplement receipt binding")
    revised_plan = (ROOT / "PREFLIGHT_CL799_P4_CORRECTED.md").read_text(encoding="utf-8").splitlines()
    prior_plan = (BUILD / "PREFLIGHT_CL799.md").read_text(encoding="utf-8").splitlines()
    differences = [(a, b) for a, b in zip(prior_plan, revised_plan) if a != b]
    old.require(len(prior_plan) == len(revised_plan) and len(differences) == 1 and
                all(line.startswith("| P4.") for line in differences[0]), "revised plan changes more than P4")
    plan_record = json.loads((ROOT / "records/00_preflight_pins.json").read_text(encoding="utf-8"))
    for path in (ROOT / "PREFLIGHT_CL799_P4_CORRECTED.md", Path(__file__).resolve()):
        old.require(old.sha(path) == plan_record["sha256"][path.name], f"frozen local preflight changed: {path.name}")
    old.check_pins()
    old.previous_count()
    sys.path.insert(0, str(old.PACKAGE.parent))
    from cl131 import common, ledger, semantics

    old.require(all(Path(module.__file__).resolve().parent == old.PACKAGE for module in (common, ledger, semantics)),
                "CL131 import root differs")
    observed = common.tools_sha256()
    print(f"PACKAGE observed={observed} expected={old.BUNDLE_SHA}", flush=True)
    old.require(observed == old.BUNDLE_SHA and common.K == 14, "CL131 binding changed")
    old.require("acts += [(A_DEL, o, -1) for o in range(1, nv)]" in
                (old.PACKAGE / "semantics.py").read_text(encoding="utf-8").splitlines()[31], "semantics line pin")
    old.require("for slot in range(1, occupied + 1)]" in METRICS.read_text(encoding="utf-8").splitlines()[50],
                "metrics line pin")
    metrics = load_module("original_cl770_metrics", METRICS)
    for n in (0, 3, 14, 15):
        test_window(n, common, ledger, metrics, old.require)
    print("P4_CORRECTED_PREFLIGHT_PASS windows=4 missing_deletion_refusals=3", flush=True)


if __name__ == "__main__":
    stamp = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="milliseconds")
    print(f"TAIPEI {stamp} python={sys.version.split()[0]} numpy={np.__version__}", flush=True)
    main()
