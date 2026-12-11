# -*- coding: utf-8 -*-
"""Read-only server check (test only, 2026-11-12): the bundle's real loader reads the evo role copies.

Run on 241 with the server env's python from the uploaded bundle folder a4_dr_bundle2 (its modules are imported from
there, unchanged). For each of the evo request's four manifest paths: the file's SHA-256 equals the request's pin.
Then formal_data_store_v5.load_group (the trainer's loader: verifies every file's SHA-256 before use, maps
agents/matrix) opens the first D0 inputs group and the first V0 inputs group under the evo manifest's own folder,
and /proc/self/maps shows the mapped arrays under /mnt/evo. Writes nothing; no GPU.
usage: <server python> -I -B evo_load_check_v1.py <bundle dir> <request json>   (request: stdin if "-")
"""
import hashlib
import json
import sys
from pathlib import Path

bundle, req_arg = sys.argv[1], sys.argv[2]
sys.path.insert(0, bundle)
import formal_data_store_v5 as store  # noqa: E402

request = json.loads(sys.stdin.read() if req_arg == "-" else Path(req_arg).read_text())
out = {}
for role, parts in request["data_artifacts"].items():
    for kind, item in parts.items():
        path = Path(item["path"])
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        out["%s_%s" % (role, kind)] = {"path": str(path), "sha_ok": digest == item["sha256"],
                                       "under_evo": str(path).startswith("/mnt/evo/")}
for role in ("D0", "V0"):
    path = Path(request["data_artifacts"][role]["inputs"]["path"])
    manifest = json.loads(path.read_bytes())
    groups = next(v for v in manifest.values() if isinstance(v, list) and v and isinstance(v[0], dict)
                  and "directory" in v[0] and "files" in v[0])
    entry = groups[0]
    arrays, _ = store.load_group(path.parent / entry["directory"], entry["files"], "inputs", mmap=True)
    out["load_" + role] = {"directory": str(path.parent / entry["directory"]), "arrays": sorted(arrays)[:6],
                           "records": int(len(arrays["record_id"]))}
maps = Path("/proc/self/maps").read_text()
out["mapped_evo_npy"] = sum(1 for line in maps.splitlines() if "/mnt/evo/" in line and line.endswith(".npy"))
out["mapped_home_role_npy"] = sum(1 for line in maps.splitlines() if "/home/thsxw/" in line and "a4_roles" in line)
print(json.dumps(out, indent=1))
