#!/usr/bin/env python3
"""CL139 preflight: input SHA, structure 243/27/86, bundle SHA prefix, t quantile."""
from __future__ import annotations

import json

import cl139_common as C


def main() -> None:
    shas = C.verify_inputs()
    st = C.Structure()
    st.check()
    bundle = C.make_index_bundle(dict(C.CITY_COUNTS), replicates=C.REPLICATES)
    if not bundle.sha256.startswith(C.BUNDLE_PREFIX):
        raise SystemExit(f"bundle sha mismatch: {bundle.sha256}")
    from scipy.stats import t as tdist
    tq = float(tdist.ppf(0.99375, 26))
    out = {
        "input_sha256": shas, "n_days": st.n, "n_vehicles": len(st.vehicles), "n_dates": len(st.dates),
        "city_counts": {c: int((st.city_idx == i).sum()) for i, c in enumerate(st.cities)},
        "bundle_sha256": bundle.sha256, "bundle_seed": bundle.seed, "bundle_replicates": bundle.replicates,
        "t_26_0.99375": tq, "threshold": C.THRESHOLD,
    }
    (C.OUT_DIR / "results").mkdir(exist_ok=True)
    (C.OUT_DIR / "results" / "preflight.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n",
                                                          encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
