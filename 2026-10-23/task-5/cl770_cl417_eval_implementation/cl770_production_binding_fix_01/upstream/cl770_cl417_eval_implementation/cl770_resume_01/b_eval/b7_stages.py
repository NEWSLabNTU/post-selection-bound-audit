"""Bound synthetic-only F3, reconciliation, trigger and P6 stages."""
import argparse
import json
import os
from pathlib import Path
import sys

import numpy as np

from b7_prepare import CACHE, MATCHED, MATCHED_SHA, PINS, SOURCE, WINDOW_LIST, WINDOW_LIST_SHA, rows
import d5
import metrics
from sealed_eval import digest, require, write_once


FORMAL = Path("/home/thsxw/cl131/formal_s20261007")
GATE = Path("/home/thsxw/cl131/cl149_gate")
EXPECT = {"mx": "f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d",
          "my": "c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3"}
PIN_GATE = "3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8"
PIN_FORMAL = {
    FORMAL / "cache_v2/HEADER.json": "b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002",
    FORMAL / "cache_v2/WINDOWS.jsonl": "0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57",
    FORMAL / "ledger/HEADER.json": "26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e",
    FORMAL / "ledger/LEDGER.jsonl": "c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d",
    FORMAL / "ckpt/epoch=100-b32f9d9371c094e85.ckpt": "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645",
    FORMAL.parent / "formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt": "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381",
    SOURCE.parent.parent / "unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/RUN_LINEAGE.jsonl":
        "cc2e129ec9ad6c64a9bdf68257daf576dcb1df8ae13bb9895830c4e1de8ebc0d",
    SOURCE.parent.parent / "unitraj_formal/runtime/task_CL129_formal_s20261008/formal-s20261008-v1/RUN_LINEAGE.jsonl":
        "d63b374ceb764e56be5a14b15376e039fd85a33a460c10870fda35d4dbe47a0c",
}


def metadata(root):
    from cl131 import cache_build

    cache = root / "cache"
    _, index = cache_build.cache_index(cache)
    return {wid: cache_build.load_window(cache, dict(row, npz_file=None))[0] for wid, row in index.items()}


def f3(root, arm, out, edge=False):
    from cl131.scoring import H5Truth
    import cl149_gate

    require(digest(Path(cl149_gate.__file__)) == PIN_GATE, "F3 module bound digest differs")
    scorer, _ = cl149_gate.load_ego_scorer(str(GATE), str(GATE / "eligibility_v1_0_1.py"))
    scene_key = "authority_edge_synthetic.json" if edge else "authority_synthetic.json"
    fixture = json.loads((root / scene_key).read_bytes())
    scene_root = root / ("scenes_edge" if edge else "scenes")
    cache = root / ("cache_edge" if edge else "cache")
    require(all(Path(row["path"]).parent == scene_root and Path(row["path"]).resolve(strict=True).parent == scene_root
                for row in fixture), "F3 received path outside synthetic scene root")
    manifest = {(row["recording_id"], row["actual_anchor_timestamp_us"]): row for row in fixture}
    require(len(manifest) == 2915, "duplicate synthetic F3 authority")
    assembly = cl149_gate.assemble(cl149_gate.read_window_list(str(WINDOW_LIST), WINDOW_LIST_SHA),
                                  cl149_gate.read_matched(str(MATCHED), MATCHED_SHA),
                                  manifest, str(scene_root), str(cache), str(root / arm))
    truth_name = "truth_edge_synthetic.h5" if edge else "truth_synthetic.h5"
    truth = H5Truth("synthetic", str(root / truth_name), str(cache), cl149_gate.PURPOSE)
    try:
        result, n = cl149_gate.run_gate(scorer, assembly, truth)
    finally:
        truth.f.close()
    gate = result["minimum_usability_gate"]
    serial = json.loads(json.dumps(cl149_gate.jsonable(result), default=cl149_gate._json_default))
    write_once(out / "f3.json", serial)
    write_once(out / "control.json", {"passed": gate["passed"], "truth_windows": n})


def reconcile(root, arm, out, score):
    cache, ledger = root / "cache", root / arm
    header = json.loads((ledger / "HEADER.json").read_bytes())
    src = SOURCE / arm / "ledger"
    require(header["split"] == "synthetic" and header["source_header_sha256"] == PINS[arm][0]
            and header["model"]["checkpoint_sha256"] == EXPECT[arm] and header["model"]["epoch_completed"] == 100
            and header["batch_size"] == 128 and digest(src / "HEADER.json") == PINS[arm][0]
            and digest(ledger / "LEDGER.jsonl") == PINS[arm][1], "arm ledger provenance differs")
    index = {row["window_id"]: row for row in rows(cache / "WINDOWS.jsonl")}
    ledger_rows = rows(ledger / "LEDGER.jsonl")
    require(len(ledger_rows) == len(index) == 2915 and
            all(index[row["window_id"]]["npz_sha256"] == row["cache_npz_sha256"] for row in ledger_rows),
            "same-arm cache/action ancestry differs")
    summary = json.loads((score / "SUMMARY.json").read_bytes())
    require(summary["split"] == "synthetic" and summary["windows"] == 2915 and summary["scorable"] > 0,
            "score summary not bound to synthetic")
    datasets = metrics.same_arm_extract(score / "windows.csv", score / "actions.csv", metadata(root))
    require(sum(row["J"] is not None for row in datasets.values()) == summary["scorable"], "slice completeness differs")
    write_once(out / "window_metrics.json", datasets)
    binding = {str(path): digest(path) for path in (ledger / "HEADER.json", ledger / "LEDGER.jsonl", cache / "WINDOWS.jsonl",
                score / "SUMMARY.json", score / "windows.csv", score / "actions.csv", out / "window_metrics.json")}
    write_once(out / "reconciliation.json", {"arm": arm, "checkpoint_sha256": EXPECT[arm], "split": "synthetic",
                                            "basis_sha256": binding, "windows": len(datasets)})


def trigger(root, out, run):
    lst = [json.loads((run / f"{arm}_reconcile/window_metrics.json").read_bytes()) for arm in ("mx", "my")]
    metadata_by_id = metadata(root)
    roster = {}
    for wid, row in metadata_by_id.items():
        number = int(wid.split("|", 1)[0].rsplit("_veh-", 1)[1])
        block = "X" if number in {12, 16, 17, 26, 38} else "Y" if number in {35, 47} else "other"
        roster[row["vehicle_day"]] = block
    require([sum(value == block for value in roster.values()) for block in d5.BLOCKS] == [16, 10, 14],
            "synthetic support roster differs")
    contrasts, coverage = {}, {}
    for metric in ("J", "H", "Hdel"):
        tables, coverage[metric] = d5.daily_tables(*lst, roster, metric)
        contrasts[metric] = {name: d5.band(tables, coefficients) for name, coefficients in d5.CONTRASTS.items()}
    decision = d5.decide((True, True), True, contrasts["J"]["e"])
    write_once(out / "sealed_contrasts.json", {"contrasts": contrasts, "coverage": coverage})
    write_once(out / "receipt.json", {"decision": decision, "numpy": np.__version__, "rng": "PCG64(20261120)",
                                    "variance": "numpy.var(x, axis=-1, dtype=numpy.float64, ddof=1)",
                                    "zero_se": "exact", "inputs": [digest(run / f"{arm}_reconcile/window_metrics.json")
                                                                   for arm in ("mx", "my")],
                                    "implementations": [digest(Path(d5.__file__)), digest(Path(__file__))]})


def p6(out):
    checks = {}
    for path, want in PIN_FORMAL.items():
        require(path.resolve(strict=True) == path and digest(path) == want, "P6 original identity differs")
        checks[str(path)] = {"sha256": want, "bytes": path.stat().st_size}
    for arm, want in PINS.items():
        path = SOURCE / arm / "ledger"
        require((digest(path / "HEADER.json"), digest(path / "LEDGER.jsonl")) == want, "source ledger changed")
    write_once(out / "p6.json", {"paths": checks, "checked": len(checks), "status": "pass"})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("f3", "edge", "reconcile", "trigger", "p6"))
    parser.add_argument("root", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--arm", choices=("mx", "my"))
    parser.add_argument("--source", type=Path)
    a = parser.parse_args()
    if a.stage in ("f3", "edge"):
        f3(a.root, a.arm, a.out, a.stage == "edge")
    elif a.stage == "reconcile":
        reconcile(a.root, a.arm, a.out, a.source)
    elif a.stage == "trigger":
        trigger(a.root, a.out, a.source)
    else:
        p6(a.out)


if __name__ == "__main__":
    main()
