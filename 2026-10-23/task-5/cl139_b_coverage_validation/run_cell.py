#!/usr/bin/env python3
"""CL139: run one cell. Usage: run_cell.py CELL [--outer N] [--out PATH]"""
from __future__ import annotations

import argparse
import json
import math
import os
import time
from pathlib import Path

import numpy as np

import cl139_common as C


def run(cell: int, outer: int) -> dict:
    dist, rho_date, rho_veh, h = C.CELLS[cell]
    st = C.Structure()
    st.check()
    bundle = C.make_index_bundle(dict(C.CITY_COUNTS), replicates=C.REPLICATES)
    if not bundle.sha256.startswith(C.BUNDLE_PREFIX):
        raise SystemExit("bundle sha mismatch")
    from scipy.stats import t as tdist
    tq = float(tdist.ppf(0.99375, 26))
    mu = C.make_mu(st, h)
    target = math.fsum(mu) / st.n
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([C.BASE_SEED, cell])))

    theta = np.full((outer, C.K), np.nan)
    se = np.full((outer, C.K), np.nan)
    lo = np.full((outer, C.K), np.nan)
    hi = np.full((outer, C.K), np.nan)
    usable = np.zeros((outer, C.K), dtype=bool)
    c_mean = np.full((outer, C.K), np.nan)
    c_v = np.full((outer, C.K), np.nan)
    c_fb = np.zeros((outer, C.K), dtype=bool)
    t0 = time.perf_counter()
    for r in range(outer):
        eps = C.make_eps(st, dist, rho_date, rho_veh, rng)
        y = mu[None, :] + eps
        for k in range(C.K):
            res = C.analyze_effect(C.rows_for(st, y[k]), replicates=C.REPLICATES, bundle=bundle,
                                   expected_cities=C.CITY_COUNTS)
            theta[r, k], se[r, k] = res["theta_hat"], res["se"]
            lo[r, k], hi[r, k], usable[r, k] = res["ci_low"], res["ci_high"], bool(res["usable"])
            ybar, v, fb, _ = C.control_variance(st, y[k])
            c_mean[r, k], c_v[r, k], c_fb[r, k] = ybar, v, fb
    elapsed = time.perf_counter() - t0

    cover = usable & (lo <= target) & (target <= hi)
    fam_miss = ~cover.all(axis=1)
    p = float(fam_miss.mean())
    width = hi - lo
    finite_w = np.isfinite(width)
    c_half = tq * np.sqrt(c_v)
    c_lo, c_hi = c_mean - c_half, c_mean + c_half
    c_cover = (c_lo <= target) & (target <= c_hi)
    c_fam_miss = ~c_cover.all(axis=1)
    reg_w = float(width[finite_w].mean()) if finite_w.any() else None
    ctrl_w = float((2 * c_half).mean())
    sd_theta = theta.std(axis=0, ddof=1)
    se_ratio = (se.mean(axis=0) / sd_theta).tolist()

    return {
        "schema": "cl139-cell-v1", "cell": cell, "e_dist": dist, "rho_date": rho_date, "rho_veh": rho_veh, "h": h,
        "outer": outer, "replicates": C.REPLICATES, "outer_seed": [C.BASE_SEED, cell],
        "bundle_sha256": bundle.sha256, "target_mu_bar": target, "var_mu_realized": float(np.var(mu)),
        "t_26_0.99375": tq, "elapsed_seconds": elapsed, "pid": os.getpid(),
        "registered": {
            "family_noncoverage": p, "family_noncoverage_mcse": math.sqrt(p * (1 - p) / outer),
            "param_noncoverage": (1 - cover.mean(axis=0)).tolist(),
            "mean_width": reg_w, "mean_width_by_param": [float(width[finite_w[:, k], k].mean()) if finite_w[:, k].any()
                                                          else None for k in range(C.K)],
            "n_nonfinite_width": int((~finite_w).sum()),
            "se_mean_over_sd_theta": se_ratio, "sd_theta": sd_theta.tolist(), "se_mean": se.mean(axis=0).tolist(),
            "unusable_count_param": int((~usable).sum()), "unusable_count_family": int((~usable.all(axis=1)).sum()),
        },
        "control": {
            "family_noncoverage": float(c_fam_miss.mean()),
            "family_noncoverage_mcse": math.sqrt(float(c_fam_miss.mean()) * (1 - float(c_fam_miss.mean())) / outer),
            "param_noncoverage": (1 - c_cover.mean(axis=0)).tolist(),
            "mean_width": ctrl_w, "width_ratio_to_registered": (ctrl_w / reg_w) if reg_w else None,
            "v_nonpositive_fallback_count": int(c_fb.sum()),
        },
        "per_rep": {"theta_hat": theta.tolist(), "se": se.tolist(), "ci_low": lo.tolist(), "ci_high": hi.tolist(),
                    "usable": usable.tolist(), "control_mean": c_mean.tolist(), "control_V": c_v.tolist(),
                    "control_fallback": c_fb.tolist()},
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cell", type=int)
    ap.add_argument("--outer", type=int, default=C.OUTER)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    out = a.out or (C.OUT_DIR / "results" / f"cell_{a.cell:02d}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = run(a.cell, a.outer)
    tmp = out.with_suffix(".json.partial")
    tmp.write_text(json.dumps(payload, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(tmp, out)
    sha = C.sha256_file(out)
    with (out.parent / "cell_sha256.log").open("a", encoding="utf-8") as f:
        f.write(f"{sha}  {out.name}  {time.strftime('%Y-%m-%dT%H:%M:%S')}\n")
    print(f"cell {a.cell} done: fam_miss={payload['registered']['family_noncoverage']:.4f} "
          f"elapsed={payload['elapsed_seconds']:.1f}s sha={sha}")


if __name__ == "__main__":
    main()
