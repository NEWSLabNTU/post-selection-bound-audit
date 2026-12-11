# -*- coding: utf-8 -*-
"""Read-only server check v2 (test only, 2026-11-12; review API_REVIEW_ATTEMPT10 non-blocking 1, 6, 7).

Run on 241 with the server env's python; imports the uploaded bundle's unchanged modules. For the given (evo-form)
request: each of the 4 manifest SHAs equals the request pin; then for D0 and V0, over EVERY parent of the inputs
manifest, the trainer's own formal_data_load_v5._input_group(root, entry, mmap=True) (per-file SHA, record count,
exclusion file SHA), and over every parent of the targets manifest load_group(..., "targets") with the record count;
input/target parent lists must match. /proc/self/maps is read while both roles' last groups are still referenced.
Writes nothing; no GPU.
usage: <server python> -I -B evo_load_check_v2.py <bundle dir> <request json>
"""
import hashlib
import json
import sys
from pathlib import Path

bundle, req_path = sys.argv[1], sys.argv[2]
sys.path.insert(0, bundle)
import formal_data_load_v5 as loader  # noqa: E402
from formal_data_store_v5 import load_group  # noqa: E402

raw = Path(req_path).read_bytes()
request = json.loads(raw)
out = {"bundle": bundle, "request_file": req_path, "request_sha256": hashlib.sha256(raw).hexdigest(), "manifests": {}}
for role, parts in request["data_artifacts"].items():
    for kind, item in parts.items():
        path = Path(item["path"])
        out["manifests"]["%s_%s" % (role, kind)] = {
            "path": str(path), "sha_ok": hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"]}
keep = []
for role in ("D0", "V0"):
    ipath = Path(request["data_artifacts"][role]["inputs"]["path"])
    tpath = Path(request["data_artifacts"][role]["targets"]["path"])
    imani, tmani = json.loads(ipath.read_bytes()), json.loads(tpath.read_bytes())
    iparents = [e["parent_log"] for e in imani["parents"]]
    tparents = [e["parent_log"] for e in tmani["parents"]]
    records = 0
    for entry in imani["parents"]:
        arrays, _ = loader._input_group(ipath.parent, entry, True)
        records += int(len(arrays["record_id"]))
        last = arrays
    trecords = 0
    for entry in tmani["parents"]:
        tarr, _ = load_group(tpath.parent / entry["directory"], entry["files"], "targets")
        assert len(tarr["record_id"]) == entry["records"], "stored targets differ from the manifest"
        trecords += int(len(tarr["record_id"]))
    keep.append(last)
    out[role] = {"inputs_root": str(ipath.parent), "parents": len(iparents), "input_records": records,
                 "target_parents_match": iparents == tparents, "target_records": trecords}
maps = Path("/proc/self/maps").read_text().splitlines()
out["mapped_npy_evo_D0"] = sum(1 for m in maps if "/mnt/evo/" in m and "/a4_roles_d0_" in m and m.endswith(".npy"))
out["mapped_npy_evo_V0"] = sum(1 for m in maps if "/mnt/evo/" in m and "/a4_roles_v0_" in m and m.endswith(".npy"))
out["mapped_home_role_files"] = sum(1 for m in maps if "/home/thsxw/" in m and "a4_roles" in m)
print(json.dumps(out, indent=1))
