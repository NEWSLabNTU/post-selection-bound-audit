"""STAND-IN for the CL968 s05 local rehearsal only (the real adapter needs nuplan): same load_anchor_rows contract,
build_converted_anchor checks the db member like the real one and returns a deterministic dict with numpy arrays.
Env CL968_STANDIN_ESCAPE=<path>: try to write that path (exercises the driver's write guard)."""
import hashlib, json, os
from pathlib import Path
REQUIRED_FIELDS = {"recording_id", "actual_anchor_timestamp_us", "actual_anchor_token", "start_token",
                   "start_timestamp_us", "end_timestamp_us", "member_path", "map_version",
                   "expected_timestamps_sha256", "expected_tokens_sha256"}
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
    esc = os.environ.get("CL968_STANDIN_ESCAPE")
    if esc:
        open(esc, "w").write("x")
    seed = int(hashlib.sha256(str(row["start_token"]).encode()).hexdigest()[:8], 16)
    rng = np.random.default_rng(seed)
    tok = str(row["start_token"])
    d = {"id": tok, "length": 81, "version": "v1.1",
         "metadata": {"dataset": "nuplan", "sdc_id": "ego", "ts": rng.random(81).astype(np.float32)},
         "tracks": {"ego": {"state": {"position": rng.random((81, 3)), "valid": np.ones(81, bool)}},
                    "a1b2c3d4e5": {"state": {"position": rng.random((81, 3)), "heading": rng.random(81)}}}}
    return "sd_nuplan_v1.1_%s.pkl" % tok, d
