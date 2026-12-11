"""STAND-IN for the CL968 s06 local rehearsal only (the real adapter needs nuplan). Same contract as the s05 stand-in,
with two changes that let the s06 job be exercised:
 - the first call opens <map_root>/us-x/1/map.gpkg read-only and keeps it open for 3 s (so the converter process lives
   long enough for the /proc capture, and the fd poll can see a map file open);
 - the 'tracks' dict gets its object keys in the iteration order of a Python set of strings, so its key insertion order
   (and the pickle bytes, not the field values) depends on the string hash seed, as the real conversion appears to.
Env CL968_STANDIN_ESCAPE=<path>: try to write that path (exercises the driver's write guard)."""
import hashlib, json, os, time
from pathlib import Path
REQUIRED_FIELDS = {"recording_id", "actual_anchor_timestamp_us", "actual_anchor_token", "start_token",
                   "start_timestamp_us", "end_timestamp_us", "member_path", "map_version",
                   "expected_timestamps_sha256", "expected_tokens_sha256"}
_HELD = []


def load_anchor_rows(path, expected_sha256):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_sha256:
        raise ValueError("list SHA-256 mismatch")
    rows = json.loads(data)["rows"]
    for r in rows:
        if REQUIRED_FIELDS - set(r):
            raise ValueError("missing fields")
    return [dict(r) for r in rows]


def build_converted_anchor(row, dbroot, map_root):
    import numpy as np
    dbroot = dbroot.resolve()
    database = (dbroot / str(row["member_path"])).resolve()
    if dbroot not in database.parents or not database.is_file():
        raise ValueError("DB member escapes root or is missing")
    if not (Path(map_root) / "nuplan-maps-v1.0.json").is_file():
        raise ValueError("map json missing")
    if not _HELD:
        _HELD.append(open(Path(map_root) / "us-x" / "1" / "map.gpkg", "rb"))
        time.sleep(3)
    esc = os.environ.get("CL968_STANDIN_ESCAPE")
    if esc:
        open(esc, "w").write("x")
    seed = int(hashlib.sha256(str(row["start_token"]).encode()).hexdigest()[:8], 16)
    rng = np.random.default_rng(seed)
    tok = str(row["start_token"])
    ids = sorted("%s-obj-%d" % (tok[:6], k) for k in range(12))
    vals = {i: {"state": {"position": rng.random((81, 3)), "heading": rng.random(81)}} for i in ids}
    tracks = {"ego": {"state": {"position": rng.random((81, 3)), "valid": np.ones(81, bool)}}}
    for i in set(ids):
        tracks[i] = vals[i]
    d = {"id": tok, "length": 81, "version": "v1.1",
         "metadata": {"dataset": "nuplan", "sdc_id": "ego", "ts": rng.random(81).astype(np.float32)},
         "tracks": tracks}
    return "sd_nuplan_v1.1_%s.pkl" % tok, d
