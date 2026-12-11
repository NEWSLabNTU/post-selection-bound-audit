"""CL826 input identities and shared serialization."""

import csv
import hashlib
import json
from pathlib import Path
import sys


TOOLS = "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26"
SCORING = "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
WINDOWS = "6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479"
CACHE_HEADER = "3ff7fc0a8d82b3ee5bed7b241f95db471c82d79ab3746382e89a21d953420581"
CACHE_INDEX = "81365a77d622a9213b0affd6c6b4a749662b2fc1faa3e4abf6833104ef800190"
CACHE_SEMANTIC = "4830a16f48ac2ff44d07dbd26f2d5008fc734ec4617b27ffc1a8eeebb7dc80a7"
TPATH = "/home/thsxw/cl799_train_cache_20261130_01/training_route.h5"
ROUTE_SHA = "2a6ff91a0c8b30670d2d8089704bca66e2e7c4443bc264243f48d943cb46c395"
LEFT, RIGHT = "M_X", "M_Y"
ARMS = {
    LEFT: ("de2eb9143ae3ec4d893e00fbdce6f88374fa25bc416c574be881c7c5082043b1",
           "34b645bcb91af788db9a9579cc57368c03712492daad4eea4201adacff06bc93",
           "f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d"),
    RIGHT: ("18becf5375a630aecf131354ef256589844b127e8a95bc0c672e7d4ffdc65b11",
            "0b999ea1aa27375f794d42830e133abaa0b7bd15d7cc1fe179f6530c6955c9dc",
            "c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3"),
}
COVERAGE = {"X": (19, 57, 6270), "Y": (20, 69, 6670)}
ACTIONS = {"X": 5901922, "Y": 6288255}


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(path):
    with Path(path).open("rb") as stream:
        result = hashlib.sha256()
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def pin(path, expected):
    observed = digest(path)
    need(observed == expected, f"SHA-256: {path}, observed={observed}, expected={expected}")
    return observed


def read_json(path):
    return json.loads(Path(path).read_bytes())


def save_json(path, obj):
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(obj, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")


def log(event, **kw):
    print(event, json.dumps(kw, sort_keys=True, allow_nan=False), flush=True)


def import_cl131(package):
    package = Path(package).resolve(strict=True)
    pin(package / "cl131/scoring.py", SCORING)
    sys.path.insert(0, str(package))
    from cl131 import cache_build, common, ledger, scoring

    need(Path(scoring.__file__).resolve() == package / "cl131/scoring.py", "loaded scoring differs")
    need(common.tools_sha256() == TOOLS, "CL131 package digest differs")
    return cache_build, common, ledger, scoring


def roster_from(path):
    pin(path, WINDOWS)
    with Path(path).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    roster = {}
    for row in rows:
        day, block = row["vehicle_day"], row["block"]
        need(block in COVERAGE and roster.setdefault(day, block) == block, "window block identity differs")
    by_id = {row["window_id"]: row for row in rows}
    need(len(rows) == len(by_id) == 12940, "window coverage differs")
    counts = {}
    for block in COVERAGE:
        group = [r for r in rows if r["block"] == block]
        counts[block] = (len({r["vehicle_day"] for r in group}), len({r["recording_id"] for r in group}), len(group))
    need(counts == COVERAGE, "day and recording coverage differs")
    return by_id, roster


def bind_cache(cache, CB, common, windows):
    pin(cache / "HEADER.json", CACHE_HEADER)
    pin(cache / "WINDOWS.jsonl", CACHE_INDEX)
    header, rows = CB.cache_index(cache)
    need(common.sha256_json(header) == CACHE_SEMANTIC and header["split"] == "train" and
         header["window_list_sha256"] == WINDOWS and (header["h5_path"], header["h5_sha256"]) == (TPATH, ROUTE_SHA),
         "training cache binding differs")
    need(set(rows) == set(windows), "cache index windows differ")
    return header, rows
