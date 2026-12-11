"""Check the corrected anchor configuration and comparison logic without opening truth."""
import contextlib
import csv
import io
import json

from cl474_run import anchor
from preflight import DEPLOY, PARAM


def main():
    ref = DEPLOY.parent / "real/out"
    published = json.loads((ref / "SUMMARY.json").read_text())["summary"]["per_seed"]
    for i, seed in enumerate(("20261006", "20261007", "20261008"), 1):
        stats = published[seed]["pt1_spearman"]["window_distribution"]
        assert [round(stats[k], 4) for k in PARAM["anchor_stats"]] == PARAM["spearman"][i-1]
        path = ref / ("PER_WINDOW_s" + seed + ".csv")
        with path.open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        wids = [r["window_id"] for r in rows]
        fixture = {r["window_id"]: tuple(float(r["pt1_" + name]) if r["pt1_" + name] else None
                                         for name in ("pearson", "spearman"))
                   for r in rows if int(r["L_w"]) >= 1}
        with contextlib.redirect_stdout(io.StringIO()):
            anchor(path, wids, fixture, i, False)
        print(seed, "saved-reference comparison fixture passed; no truth access")


if __name__ == "__main__":
    main()
