"""Acceptance 己: original AutoBot substitute data path to the fitted training gate."""
import hashlib
import importlib
import importlib.util
import json
import math
import os
import socket
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent
STAGE = ROOT / "t5"
COMMON = STAGE / "cl1329_keyan11/primary_29a/p12_29h/link_h/29i"
CUSTODY = STAGE / "cl436_womd_reader_implementation/s12/records/p12_29h"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bound_module(name, path, expected):
    require(digest(path) == expected, "software-digest")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    require(Path(module.__file__).resolve() == path, "software-origin")
    return module


def payload(a):
    return a.dtype.str, a.shape, a.tobytes()


def digest_payload(parts):
    sha = hashlib.sha256()
    for dtype, shape, raw in parts:
        sha.update(json.dumps([dtype, shape, len(raw)], separators=(",", ":")).encode("ascii"))
        sha.update(raw)
    return sha.hexdigest()


def bind_and_capture(module, args):
    solve = module.original.solve
    attempts = []

    def tap(*solver_args):
        fitted = solve(*solver_args)
        attempts.append(payload(fitted))
        return fitted

    module.original.solve = tap
    try:
        fit = module.bind(*args)
    finally:
        module.original.solve = solve
    outputs = tuple(payload(x) for name in ("weights", "fine", "pred", "alt")
                    for _, x in sorted(getattr(fit, name).items()))
    return fit, tuple(attempts), outputs


def enclosure(pair):
    return [max(0.0, math.nextafter(float(pair[0]), -math.inf)),
            math.nextafter(float(pair[1]), math.inf)]


def compare_fold(old, new, args, expected):
    before, old_attempted, old_outputs = bind_and_capture(old, args)
    after, new_attempted, new_outputs = bind_and_capture(new, args)
    require(len(old_attempted) == len(new_attempted) == expected["solver_calls_per_fold"],
            "solver-attempt-coverage")
    require(old_attempted == new_attempted, "attempted-weight-bytes")
    require(old_outputs == new_outputs, "weight-or-prediction-bytes")
    require(before.student is after.student is args[5], "same-student")
    rows = []
    for k in expected["partitions"]:
        require(set(before.audit[k]) == set(after.audit[k]) == set(expected["arms"]),
                "training-coverage")
        for arm in expected["arms"]:
            a = before.audit[k][arm]
            b = after.audit[k][arm]
            require(a.upper == b.upper and a.initial_bounds == b.initial_bounds
                    and a.gap_bounds == b.prior_gap, "old-and-candidate-before")
            require(b.gap_bounds[1] <= a.gap_bounds[1], "upper-gap-regressed")
            if a.within:
                require(b.within and a.gap_bounds == b.gap_bounds, "prior-pass-changed")
            rows.append({"partition": k, "arm": arm, "old_within": bool(a.within),
                         "candidate_within": bool(b.within), "before_mm": enclosure(a.gap_bounds),
                         "after_mm": enclosure(b.gap_bounds),
                         "kind": "improvable" if getattr(b, "better_proved", False)
                         else "unproved" if not b.within else "certified"})
    for name, fit in (("old_within", before), ("candidate_within", after)):
        require({(x["partition"], x["arm"]) for x in rows if not x[name]} == set(fit.unresolved),
                "actual-unresolved")
    return rows, digest_payload(old_attempted), digest_payload(old_outputs)


def write(stream, row):
    json.dump(row, stream, sort_keys=True, separators=(",", ":"), allow_nan=False)
    stream.write("\n")
    stream.flush()
    os.fsync(stream.fileno())


def run(expected, receipt):
    sys.path[:0] = [str(COMMON / "next"), str(COMMON / "next/stage_r2"), str(CUSTODY)]
    import numpy as np
    import scipy.optimize
    import autobot_next_r2 as ab

    pins = expected["software"]
    for module, name in ((ab, "autobot_next_r2"), (ab.m, "measured_next"),
                         (ab.m.w, "worlds_i"), (ab.weights_i, "weights_i")):
        origin = Path(module.__file__).resolve()
        require(origin.is_relative_to(STAGE) and digest(origin) == pins[name], "training-dependency")
    sha = pins["old"]
    before = bound_module("ji_training_original", ROOT / "original.py", sha)
    after = bound_module("ji_training_candidate", ROOT / "candidate.py", pins["candidate"])
    require(before.original is after.original is ab.weights_i
            and before.plane is after.plane and digest(Path(before.plane.__file__)) == pins["plane_29d"]
            and before.plane.LIMIT == after.plane.LIMIT
            and float(before.plane.LIMIT) == expected["gap_limit_mm"], "training-code-binding")

    outer = bound_module("ji_worker_29k", ROOT / "worker_ab_29k.py", pins["worker"])
    release = outer.release_record(outer.fixed(ROOT / "AB_29K_RELEASE.json", pins["release"]),
                                  pins["release"])
    outer.SITE = ROOT
    outer.ATTEMPT = expected["attempt"]
    original_worker = outer.import_bound(STAGE / outer.BASE_REL, outer.BASE_SHA)
    require(Path(sys.executable).resolve() == original_worker.PYTHON.resolve(strict=True), "runtime")
    original_worker.check_stage(outer.fixed(ROOT / "AB_STAGE.tsv", outer.STAGE_SHA), STAGE)
    owner_module = original_worker.bind_owner()
    cfg = json.loads(outer.fixed(original_worker.APP / "config.json", outer.CONFIG_SHA))
    registered = cfg["population"]["registered"]["evaluation"]
    require((registered["windows_before_native"], registered["cached"], cfg["cache"]["expected_n"])
            == (expected["pre_screen"], expected["cached"], expected["cached"]), "registry")
    action, sel, adapter, views = ab.modules()
    selection = sel.bind_selection(ab.m.ROOT)
    draw = ab.stu.bank(36 + 60 + 1)
    world_module = ab.m.w
    name, axis, metres, size_a, push_b = world_module.CONFIG

    # Calibrate only the deterministic synthetic generator on anonymous synthetic keys.
    # No prediction, ledger, fold, or real target contributes to this scaling factor.
    ref = np.stack([world_module.noise(name, f"public-scale-{i}", metres, axis)
                    for i in range(expected["public_scale_synthetic_keys"])])
    scale = (expected["public_top1_mm"] / 1000.) / np.linalg.norm(ref, axis=2).mean()
    world_module.CONFIG = name, axis, metres * scale, size_a, push_b
    write(receipt, {"state": "CHECKS_BOUND", "pid": os.getpid(), "old": sha,
                    "candidate": pins["candidate"], "calibration": "anonymous synthetic keys only",
                    "pre_screen": registered["windows_before_native"], "cached": registered["cached"],
                    "public_target_mm": expected["public_top1_mm"]})

    summary = {}

    def through_training(read_ab):
        data, view, rep = read_ab()
        require(data["columns"] == views["all"] and rep["columns"] == views["replacement"],
                "original-AB-columns")
        src = world_module.basis(data, view, adapter.side_input(data, rep))
        del data, view
        cell = src.cell
        require(len(cell.keys) == expected["cached"], "actual-cache-windows")
        ix = np.asarray(cell.live)
        write(receipt, {"state": "SOURCE_BOUND", "cached": len(cell.keys), "replaceable": len(ix)})
        for world, _ in world_module.ORDER:
            begin = time.monotonic()
            bank = src.bank(world)
            residual = np.stack([bank[i][2] for i in ix]) - src.s0[ix] * 1000.
            actual_scale = float(np.linalg.norm(residual, axis=2).mean())
            del residual
            stream = iter(ab.packets(cell, bank, rep, action, selection))
            old_failed = new_failed = 0
            for j, seed in enumerate(expected["seeds"]):
                for fold in expected["folds"]:
                    p = next(stream)
                    ab.check_packet(cell, bank, p, j, fold)
                    cg, n6, s, d = (p.arms[k].move_mm[ix] for k in ("CG", "N6", "S", "Sdonor"))
                    q, _ = ab.student(p, ix, draw)
                    args = (p.u_mm[ix], cg, n6, s, d, q, p.speed[ix], p.fold[ix] != fold)
                    rows, tried, fitted = compare_fold(before, after, args, expected)
                    old_failed += sum(not r["old_within"] for r in rows)
                    new_failed += sum(not r["candidate_within"] for r in rows)
                    write(receipt, {"state": "FOLD", "world": world, "seed": seed, "fold": fold,
                                    "attempted_weight_bytes_equal": True,
                                    "fitted_weight_and_prediction_bytes_equal": True,
                                    "attempted_sha256": tried, "fit_sha256": fitted, "checks": rows})
            require(next(stream, None) is None, "packet-count")
            summary[world] = {"old_unresolved": old_failed, "candidate_unresolved": new_failed,
                              "synthetic_top1_mm": actual_scale, "elapsed_seconds": time.monotonic()-begin}
            write(receipt, {"state": "WORLD_DONE", "world": world, **summary[world]})
        require(list(summary) == expected["worlds"], "world-count")
        return summary

    outer.custody(original_worker, owner_module, release)(through_training)
    return summary


def main():
    require(socket.gethostname() == "newslab-server-241" and sys.argv[1:] ==
            ["--pinned", digest(Path(__file__)), digest(ROOT / "expect_ji.json")], "entry-or-pins")
    expected = json.loads((ROOT / "expect_ji.json").read_bytes())
    with (ROOT / "training_receipt.jsonl").open("x", encoding="utf-8", newline="\n") as receipt:
        try:
            summary = run(expected, receipt)
        except BaseException as exc:
            write(receipt, {"state": "STOP", "category": type(exc).__name__})
            raise
        passed = all(not v["candidate_unresolved"] for v in summary.values())
        write(receipt, {"state": "DONE", "candidate_accepted": passed, "worlds": summary})
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
