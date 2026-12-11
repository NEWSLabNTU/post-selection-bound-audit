"""One-off, local only: test the tail-anchor explanation with the saved frame timestamps behind parents.csv.  Connects to nothing."""
import json
from collections import Counter
from pathlib import Path

RUN = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1")
WANT = {"2021.06.14.13.29.49_veh-16": (44, 1), "2021.09.30.07.54.03_veh-50": (149, 7), "2021.08.25.18.10.09_veh-28": (29, 5)}
items = {}
for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
    for item in json.loads(path.read_bytes())["recordings"]:
        items[item["recording_id"]] = item["timeline"]
print("recordings", len(items))


def grid(t):
    span = t["last_frame_us"] - t["origin_us"]
    n = span // 5000000 + 1
    return n, (span - (n - 1) * 5000000) / 1e6


for parent, (records, exclusions) in WANT.items():
    t = items[parent]
    n, tail = grid(t)
    print("==", parent, "receipt", records, exclusions)
    print("   frames", t["frames"], "segments", t["segments"], "gaps_over", t["gaps_over_limit"], "probe grid", t["grid_points"], "probe valid", t["valid_anchors"], "invalid", t["invalid_anchors"], "k ranges", t["valid_k_ranges"])
    print("   extractor grid", n, "seconds from last desired to last frame", tail, "tail lacks 3 s future", tail < 3)
    print("   records + exclusions == extractor grid:", records + exclusions == n, "; records == probe valid:", records == t["valid_anchors"])
print("extractor grid minus probe grid, all parents", Counter(grid(t)[0] - t["grid_points"] for t in items.values() if t.get("status") == "ok" and t.get("origin_us") is not None))
