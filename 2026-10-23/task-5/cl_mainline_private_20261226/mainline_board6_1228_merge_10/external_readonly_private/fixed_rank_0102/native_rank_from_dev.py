"""Select each native outgoing slot from the locked MTR development score files.
Only the three slot numbers are printed. No held-out data or labels are inputs.
"""
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

SEEDS = (20261006, 20261007, 20261008)
SLOTS = range(1, 32)


def scores(entry, filename):
    path = Path(entry["path"])
    if path.name != filename:
        raise ValueError("Expected the locked development " + filename)
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for line in stream:
            digest.update(line)
            yield json.loads(line)
    if digest.hexdigest() != entry["sha256"]:
        raise ValueError("Development score digest differs: " + filename)


def mean(values):
    return math.fsum(values) / len(values)


def select(entry):
    calendar = {w["window_id"]: (w["vehicle_day"], w["recording_id"])
                for w in scores(entry["windows"], "WINDOWS.jsonl") if w["scorable"]}
    # The original score stream is grouped by window. Keep the scalar sums
    # grouped by window even if a storage backend changes the line ordering.
    menus = {}
    for row in scores(entry["actions"], "ACTIONS.jsonl"):
        a = row["action"]
        if a["kind"] == "R":
            wid = row["window_id"]
            if wid not in menus:
                menus[wid] = {k: [] for k in SLOTS}
            menus[wid][a["slot"]].append(row["gains"]["top1_ade_mm"])
    if not menus:
        raise ValueError("No scorable replacement menus")
    means = {}
    for k in SLOTS:
        days = defaultdict(lambda: defaultdict(list))
        for wid, slots in menus.items():
            day, recording = calendar[wid]
            days[day][recording].append(mean(slots[k]))
        means[k] = mean([mean([mean(wins) for wins in recs.values()]) for recs in days.values()])
    return min(SLOTS, key=lambda k: (-means[k], k))


if __name__ == "__main__":
    lock = json.loads(Path(sys.argv[1]).read_bytes())
    chosen = {str(s): select(lock["seeds"][str(s)]) for s in SEEDS}
    print(json.dumps(chosen, sort_keys=True))
