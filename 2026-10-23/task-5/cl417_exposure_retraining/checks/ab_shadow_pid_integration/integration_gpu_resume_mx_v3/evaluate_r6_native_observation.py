"""Apply the exact frozen R6 checker to the independent progress receipt."""
import argparse
import ast
import gzip
import json
from pathlib import Path
import sys
import types

from build_shadow_ordinal_r5 import HERE, require, sha, encode
from build_shadow_observation_r6 import MANIFEST, LIVE_WIRE, LIVE
from build_nss_r4_requests_v1 import LIVE_MARK, END


def frozen_roles():
    variant = json.loads((HERE / MANIFEST).read_bytes())["variants"]["live"]
    wire = (HERE / LIVE_WIRE).read_bytes()
    require(sha(wire) == variant["requests"][LIVE_WIRE]["sha256"], "live wire bytes differ")
    body = wire.split(LIVE_MARK, 1)[1].rsplit(END, 1)[0]
    syntax = ast.parse(body)
    policy, compressed = (ast.literal_eval(node.value) for node in syntax.body[:2])
    table = policy["static_inventory"]
    require(table == variant["role_inventory"], "R6 role table differs")
    packed = gzip.decompress(bytes.fromhex(compressed))
    roles, offset = {}, 0
    for role, descriptor in table.items():
        end = offset + descriptor["bytes"]
        raw = packed[offset:end]
        require(sha(raw) == descriptor["sha256"], f"role {role} differs")
        roles[role] = raw
        offset = end
    require(offset == len(packed), "unexpected R6 role payload trailer")
    return roles


def check_observation(capture):
    roles = frozen_roles()
    helper = "control/shared_common.py"
    checker = "control/check_shared_r2.py"
    common = types.ModuleType("shared_common")
    sys.modules[common.__name__] = common
    exec(compile(roles[helper], helper, "exec"), vars(common))
    check = {"__name__": "_cl417_frozen_r6_checker"}
    exec(compile(roles[checker], checker, "exec"), check)
    return check["check"](capture)


def main():
    args = argparse.ArgumentParser()
    args.add_argument("progress_log", type=int)
    ns = args.parse_args()
    logs = HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log"
    path = logs / f"{ns.progress_log:04d}_10.4.42.241"
    raw = (path / "stdout.txt").read_bytes()
    meta = json.loads((path / "meta.json").read_bytes())
    require(meta["rc"] == 0 and meta["host"] == "10.4.42.241" and meta["stdout_sha256"] == sha(raw),
            "unbound progress receipt")
    rows = [json.loads(line) for line in raw.decode().splitlines()[1:]]
    event = next(row for row in rows if row.get("event") == "R6_READ_ONLY_PROGRESS")
    require(event["attempt_id"] == LIVE, "another shadow scope")
    records = {row["file"]: row for row in rows if "file" in row}
    proof = records["records/r2_observer.stdout"]
    if proof["state"] != "PRESENT" or not proof["content"].strip():
        print(json.dumps({"status": "PENDING_AUTOMATIC_OBSERVATION", "progress_log": ns.progress_log}))
        return
    content = proof["content"].encode()
    require(sha(content) == proof["available_sha256"] and proof["offset"] == 0, "truncated observer record")
    capture = json.loads(content)
    if capture.get("status") != "UNKNOWN":
        require(capture["attempt_id"] == LIVE and capture["lock_sha256"] ==
                "00c948904c9b3215591bb37a0ff04c91e01eb1f5e5cf3033ea314747eb83ff82", "observation belongs to another scope")
    result = check_observation(capture)
    destination = HERE / f"R6_AUTOMATIC_OBSERVATION_EVALUATION_{ns.progress_log:04d}.json"
    report = {"automatic_observation_sha256": sha(content), "raw_progress_sha256": sha(raw),
              "result": result, "progress_log": ns.progress_log}
    with destination.open("xb") as handle:
        handle.write(encode(report))
    print(json.dumps({"status": result["status"], "failed_checks":
                      [key for key, row in result.get("checks", {}).items() if not row["ok"]],
                      "missing": result.get("missing", []), "reason": result.get("reason"),
                      "report": str(destination), "report_sha256": sha(encode(report))}, ensure_ascii=False))


if __name__ == "__main__":
    main()
