"""Build batch_sources v5 for the receipt-v6 rchar-v5-v2 tool directory.

All extraction controls, stat/map reports, formulas, worker and supervisor
versions remain the same as batch_sources v4.  Only the three remotely loaded
tool pins move to the new immutable directory, and the receipt pin advances to
v6.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path


RECEIPT_V6_SHA256 = "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"
REMOTE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2"


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("ascii")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def build(source, expected_source_sha, output):
    source, output = Path(source), Path(output)
    raw = source.read_bytes()
    if digest(raw) != expected_source_sha:
        raise ValueError("batch_sources v4 SHA differs")
    value = json.loads(raw)
    if output.exists() or output.is_symlink():
        raise ValueError("batch_sources v5 output already exists")
    tools = value["remote_tools"]
    tools["worker"] = {"path": REMOTE + "/formal_scaleout_remote_worker_v14.py",
                       "sha256": "37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911"}
    tools["supervisor"] = {"path": REMOTE + "/proc_io_supervisor_v11.py",
                           "sha256": "2060496a4f44290dee31cdfc96805a3364cd062336d940c507cf78acd09f44c9"}
    tools["receipt"] = {"path": REMOTE + "/formal_parent_receipt_v6.py",
                        "sha256": RECEIPT_V6_SHA256}
    encoded = canonical(value)
    output.parent.mkdir(parents=True, exist_ok=True)
    with open(output, "xb") as handle:
        handle.write(encoded)
        handle.flush()
        os.fsync(handle.fileno())
    return {"path": str(output.resolve()), "sha256": digest(encoded)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True)
    parser.add_argument("--source-sha256", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        result = build(args.source, args.source_sha256, args.output)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=__import__("sys").stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

