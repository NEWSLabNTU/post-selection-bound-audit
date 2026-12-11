"""Bind #2879, candidate files, and two unexecuted CPU-only requests."""
import ast
import copy
import gzip
import json
from pathlib import Path

from build_launch_patch import sha, launch_bytes
import live_cpu_scope_241_r4c as live

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
SIGNOFF = HERE.parent / "integration_gpu_job_signoff"
LOG = T5 / "cl131_post_seed2_tools/phase_b/ssh_log/2879_10.4.42.241"
REQUEST_SHA = "f2b0f65ec0f794b6fc69f5a95fd49aa3de7f512962bb85511287d2a520a7eca3"
DEPLOY_SHA = "14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8"
PREDECESSOR_SHA = "2862d92236a47a421e56f92c64d25d9174fee3bfc95330e42afaeebfc5f1a62c"
ORIGINAL_ROLES = ("control/start_shadow_r3.py", "control/start_shared.py", "control/shared_common.py",
                  "control/host_evidence.py", "control/shadow_links.py", "control/shadow_proc.py",
                  "control/observe_shared_r2.py", "control/check_shared_r2.py", "control/exit_identity_r2.py",
                  "control/supervise_private_scope.py", "control/shadow_proc_base.py", "control/identity_broker.py")
BUNDLE_ROLES = ("control/verify_deploy.py", "control/code_pins.json", "control/deploy_inputs.json",
                "control/watcher/watch_shared.py", "control/watcher/SCRIPT_SHA256.json",
                "control/watcher/scripts/00000000_04_00.0/" + live.NAME + "/start_241.sh")
HEAD = """#!/bin/bash
set -eu
set -o pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)
printf '%s\\n' "$gpu"
test "$gpu" = '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void
exec python3 -I -B -S - <<'CL417_CPU_LIVE_PY'
"""
NAMES = {"prepare": "CL417_AB_241_CPU_LIVE_PREP_r4c.sh",
         "probe": "CL417_AB_241_CPU_LIVE_READBACK_r4c.sh"}


def validate_static():
    request = (SIGNOFF / "CL417_AB_GPU_CPU_STATIC_STAGE_241_r2.sh").read_bytes()
    meta = json.loads((LOG / "meta.json").read_bytes())
    out = (LOG / "stdout.txt").read_bytes()
    err = (LOG / "stderr.txt").read_bytes()
    archived = (LOG / "request.txt").read_bytes().replace(b"\r\n", b"\n")
    assert meta["host"] == "10.4.42.241" and meta["n"] == 2879 and meta["rc"] == 0
    assert REQUEST_SHA == sha(request) == sha(archived) == meta["request_sha256"]
    assert sha(out) == meta["stdout_sha256"] and sha(err) == meta["stderr_sha256"] and not err
    ident, event = out.splitlines()
    assert ident.decode() == f"1, {live.BUS}, {live.GPU}"
    row = json.loads(event)
    assert row["event"] == "CPU_STATIC_STAGE"
    static = row["value"]
    assert static["state"] == "CPU_STATIC_STAGED" and static["root"] == str(live.ROOT)
    assert static["uid"] == live.UID and static["live_scope"] == "PENDING"
    assert static["readonly_fixture_and_source_mounts"] == static["protected_path_visibility"] == "PENDING_PRIVATE_SCOPE"
    assert static["deploy_inputs_sha256"] == DEPLOY_SHA and static["predecessor_exit_sha256"] == PREDECESSOR_SHA
    assert static["output_free_bytes"] >= 154294967296 and static["receipt_free_bytes"] >= 268435456

    frozen = json.loads((SIGNOFF / "FROZEN_241_CPU_STATIC_STAGE_REQUEST_r2.json").read_bytes())
    assert static["inventory"] == frozen["embedded_regular_roles"]
    assert len(static["inventory"]) == 42 and sum(row["bytes"] for row in static["inventory"].values()) == 13052405
    payload = request.split(b"<<'CL417_CPU_STATIC_PY'\n", 1)[1].rsplit(b"CL417_CPU_STATIC_PY\n", 1)[0]
    _, role_table, staging = ast.literal_eval(ast.parse(payload).body[1].value)
    assert role_table == static["inventory"]
    for expected, observed in zip(staging["input_roots"], static["fileset"]):
        assert observed["h5"] == str(live.ROOT / expected["h5"])
        assert observed["link"] == str(live.ROOT / expected["link"])
        assert observed["size"] == expected["bytes"] and observed["inode"] > 0
        assert expected["mtime_seconds"] is None
        expected["mtime_seconds"] = observed["mtime_ns"] // 10**9
    assert sha(live.encode(staging)) == DEPLOY_SHA
    return {"log": meta, "static": static, "static_receipt_sha256": sha(live.encode(static)),
            "reconstructed_deploy_inputs_sha256": sha(live.encode(staging)),
            "predecessor_digest_from_remote_receipt": PREDECESSOR_SHA}


def candidate():
    verified = validate_static()
    static = verified["static"]
    original_inventory = static["inventory"]
    _, _, inner, bridge = launch_bytes()
    files = {"start_shared.py": inner, "start_shadow_r3.py": bridge,
             "live_cpu_scope_241.py": (HERE / "live_cpu_scope_241_r4c.py").read_bytes()}
    for name in live.OVERLAY:
        assert (HERE / name).read_bytes() == files[name]
    hashes = {name: sha(data) for name, data in files.items()}
    bundle = {role: (DEPLOY_SHA if role == "control/deploy_inputs.json" else original_inventory[role]["sha256"])
              for role in BUNDLE_ROLES}
    original_roles = {name: original_inventory[name] for name in (*ORIGINAL_ROLES,
                      *(name for name in BUNDLE_ROLES if name != "control/deploy_inputs.json"),
                      "control/shadow_sequence.sh",
                      "fixtures/cl417-ab-pure-synthetic/train/0.h5",
                      "fixtures/cl417-ab-pure-synthetic/train/file_list.pkl",
                      "inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl")}
    launch_roles = {name: original_inventory[name]["sha256"] for name in ORIGINAL_ROLES}
    for name in live.OVERLAY:
        launch_roles["control/" + name] = hashes[name]
    scope = json.loads((SIGNOFF / "PREPARE_SCOPE_LIVE_TEMPLATE_r2.json").read_bytes())
    assert scope["prepare_seconds"] == 810 and scope["root"] == str(live.ROOT)
    assert all(launch_roles[name] == want for name, want in scope["role_sha256"].items())
    policy = {"static_receipt_sha256": verified["static_receipt_sha256"],
              "deploy_sha": DEPLOY_SHA, "predecessor_sha": PREDECESSOR_SHA,
              "original_roles": original_roles, "launch_roles": launch_roles,
              "sequence": {"path": "control/shadow_sequence.sh",
                           "sha256": original_inventory["control/shadow_sequence.sh"]["sha256"]},
              "launch_bundle": bundle, "prepare_scope": scope, "candidate_files": hashes}
    pack = {name: gzip.compress(data, mtime=0).hex() for name, data in files.items()}
    source = files["live_cpu_scope_241.py"].decode()
    scripts = {}
    for mode, filename in NAMES.items():
        entry = ("on_host_prepare(" + repr(policy) + ", " + repr(pack) + ")") if mode == "prepare" else (
            "on_host_probe(" + repr(policy) + ")")
        body = source.replace('    main()\n', '    ' + entry + '\n')
        assert body != source and "if __name__" in body
        scripts[filename] = (HEAD + body + "\nCL417_CPU_LIVE_PY\n").encode()
    return verified, policy, scripts


def main():
    verified, policy, scripts = candidate()
    prepare_sha = sha(live.encode(policy["prepare_scope"]))
    frozen = {"state": "LOCAL_ONLY_PENDING_SEPARATE_CPU_APPROVAL", "host": "10.4.42.241",
              "root": str(live.ROOT), "candidates": {k: sha(v) for k, v in scripts.items()},
              "prepare_ssh_timeout": 3540, "readback_ssh_timeout": 45,
              "prepare_scope_sha256": prepare_sha, "policy": policy,
              "handoff_after_separate_gpu_approval": [live.PY, "-I", "-B", "-S", str(live.SUP),
              "request-launch", str(live.ROOT), "--preparation-sha256", prepare_sha,
              "--ready-sha256", "<exact-live-ready-sha256>", "--lock-sha256", "<approved-site-lock-sha256>",
              "--approval-sha256", "<separately-approved-LAB_AB_ONE_ATTEMPT-sha256>"]}
    docs = {**scripts, "FROZEN_LIVE_SCOPE_REPAIR_R4C.json": live.encode(frozen),
            "PREPARE_SCOPE_LIVE_R4C.json": live.encode(policy["prepare_scope"]),
            "records/static_2879_readback_r4c.json": live.encode(verified)}
    for name, raw in docs.items():
        with (HERE / name).open("xb") as stream:
            stream.write(raw)
    print(json.dumps({name: sha(raw) for name, raw in docs.items()}, sort_keys=True))


if __name__ == "__main__":
    main()
