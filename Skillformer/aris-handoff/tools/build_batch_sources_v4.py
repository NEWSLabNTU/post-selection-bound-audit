"""Build the reviewed batch-sources v4 identity from fixed v3 bytes.

Only the three remote top-level tools are changed.  All data/report/control
pins are preserved byte-for-byte as parsed values.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

BASE_SHA256 = "e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd"
REMOTE_DIR = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v1"
TOOLS = {
    "worker": ("formal_scaleout_remote_worker_v14.py",
               "37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911"),
    "supervisor": ("proc_io_supervisor_v11.py",
                   "2060496a4f44290dee31cdfc96805a3364cd062336d940c507cf78acd09f44c9"),
    "receipt": ("formal_parent_receipt_v5.py",
                "84c8724fb6707da19e60f6215954fd74aae4866cf76dd13e2c446cb59364b993"),
}


def canonical(value):
    return (json.dumps(value, sort_keys=True, indent=1, ensure_ascii=True) + "\n").encode("ascii")


def build(base_path, output_path):
    base_path, output_path = Path(base_path), Path(output_path)
    raw = base_path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != BASE_SHA256:
        raise ValueError("batch_sources_v3 SHA-256 differs")
    if os.path.lexists(output_path):
        raise ValueError("output already exists")
    value = json.loads(raw)
    for key, (name, sha) in TOOLS.items():
        value["remote_tools"][key] = {"path": REMOTE_DIR + "/" + name, "sha256": sha}
    output_path.write_bytes(canonical(value))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: build_batch_sources_v4.py BASE_V3 OUTPUT_V4")
    build(sys.argv[1], sys.argv[2])
