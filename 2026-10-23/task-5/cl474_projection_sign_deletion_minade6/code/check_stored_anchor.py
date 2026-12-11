"""Check the CL474 regression reference from saved CL240 window statistics."""
import csv
import json
from pathlib import Path

import numpy as np
from cl131 import ledger


def main():
    deploy = Path("/home/thsxw/cl131/cl240_placebo/v1")
    config = json.loads((deploy / "config_real.json").read_text())
    seed = config["seeds"][0]
    index = ledger._ledger_rows(seed["ledger"])
    arrays, _ = ledger.load_shard(seed["ledger"], index[min(index)])
    shape = arrays["traj"].shape
    print("First dev shard traj:", shape)
    if len(shape) != 4 or shape[1] != 6:
        raise SystemExit("STOP: expected six modes")
    result_dir = deploy.parent / "real/out"
    path = result_dir / ("PER_WINDOW_s%d.csv" % seed["system"])
    values = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            # Each occupied slot has one deletion and L_w replacements, plus a single S0 per window.
            n_actions = int(index[row["window_id"]]["n_actions"])
            candidates = int(row["L_w"])
            slots, remainder = divmod(n_actions - 1, 1 + candidates)
            if remainder:
                raise ValueError("ledger action count disagrees with CL240 action layout")
            if candidates * slots >= 3 and row["pt1_spearman"]:
                value = float(row["pt1_spearman"])
                if np.isfinite(value):
                    values.append(value)
    mean = float(np.mean(values))
    print("Seed %d, eligible windows %d, stored PT-1 mean %.16f" % (seed["system"], len(values), mean))
    print("Direct three-decimal rounding: %.3f. Required by CL474: 0.956." % mean)
    if format(mean, ".3f") != "0.956":
        raise SystemExit("STOP: stored reference and specified regression anchor disagree")


if __name__ == "__main__":
    main()
