#!/usr/bin/env python3
"""CL139 unit check: with B == 1.0 the registered ratio reduces to the stratified
(day equal-weight) mean and its stratified SE. Tolerance 1e-12 absolute."""
from __future__ import annotations

import json
import math
import sys

import numpy as np

import cl139_common as C

TOL = 1e-12


def main() -> int:
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([C.BASE_SEED, 0])))
    results = []
    ok = True
    for case in range(5):
        n_cities = int(rng.integers(2, 6))
        sizes = {f"c{j}": int(rng.integers(2, 60)) for j in range(n_cities)}
        scale = float(rng.uniform(0.1, 10))
        rows, by_city = [], {}
        for c, m in sizes.items():
            d = rng.normal(float(rng.normal()), scale, m)
            by_city[c] = d
            rows += [{"city": c, "vehicle_day": f"{c}-{i:03d}", "B": 1.0, "D": float(d[i])} for i in range(m)]
        res = C.analyze_effect(rows)  # registered defaults (10,000 replicates, default seed)
        all_d = np.concatenate(list(by_city.values()))
        n = len(all_d)
        mean_ref = math.fsum(all_d) / n
        se_ref = math.sqrt(sum((len(d) / n) ** 2 * float(np.var(d, ddof=1)) / len(d) for d in by_city.values()))
        dt, ds = abs(res["theta_hat"] - mean_ref), abs(res["se"] - se_ref)
        passed = dt <= TOL and ds <= TOL and res["usable"]
        ok &= passed
        results.append({"case": case, "city_sizes": sizes, "theta_hat": res["theta_hat"], "mean_ref": mean_ref,
                        "abs_diff_theta": dt, "se": res["se"], "se_ref": se_ref, "abs_diff_se": ds,
                        "usable": res["usable"], "passed": passed})
    out = {"tolerance": TOL, "all_passed": ok, "cases": results}
    (C.OUT_DIR / "results").mkdir(exist_ok=True)
    (C.OUT_DIR / "results" / "unit_check.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
