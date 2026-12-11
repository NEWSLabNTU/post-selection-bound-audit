import base64
import csv
import gzip
import hashlib
import json
from pathlib import Path
import zlib
from datetime import datetime

def decode(s):
    return json.loads(zlib.decompress(base64.b64decode(s)))

b = decode(PACKED_BINDINGS)
keys = set(map(tuple, decode(PACKED_KEYS)))
print("TIME", datetime.now().astimezone().isoformat(), flush=True)
for role, (path, expected) in b["files"].items():
    observed = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    print("FILE", role, path, "expected", expected, "observed", observed, flush=True)
    if observed != expected:
        raise ValueError(role+" identity differs")
print("scene directory", b["scene_root"], "expected True observed", Path(b["scene_root"]).is_dir())
assert Path(b["scene_root"]).is_dir()
with open(b["files"]["matched"][0], encoding="utf-8-sig", newline="") as f:
    matched = {r["recording_id"]: r["vehicle_day"] for r in csv.DictReader(f)}
with gzip.open(b["files"]["windows"][0], "rt", encoding="utf-8-sig", newline="") as f:
    windows = list(csv.DictReader(f))
rows = [r for r in windows if r["recording_id"] in matched]
ids = [[r["recording_id"], int(r["actual_anchor_timestamp_us"]), r["model_timestamps_sha256"]] for r in rows]
missing = [row[:2] for row in ids if tuple(row[:2]) not in keys]
print("MATCHED", len(windows), len(ids), "missing from formal expected [] observed", missing, flush=True)
if missing:
    raise ValueError("matched windows absent from formal ledger")
actual = hashlib.sha256(json.dumps(ids, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
print("IDENTITIES expected", b["a1"], "observed", actual, flush=True)
assert actual == b["a1"]
