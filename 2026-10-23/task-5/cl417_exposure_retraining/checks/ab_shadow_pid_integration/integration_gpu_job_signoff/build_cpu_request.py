"""Build one exact CPU-only staging transport and its review inventory locally."""

import base64
import copy
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
REPAIR = HERE.parent / "integration_cpu_repair_1"
PRIOR = HERE.parent / "integration_cpu_stage_r3"
REQUEST = "CL417_AB_GPU_CPU_STATIC_STAGE_241.sh"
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
exec /usr/bin/timeout 90s python3 -I -B -S - <<'CL417_CPU_STATIC_PY'
"""


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bound(path, want):
    data = path.read_bytes()
    if sha(data) != want:
        raise ValueError(f"input digest differs: {path.name}")
    return data


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode()


def assemble():
    inventory = json.loads(bound(PRIOR / "DRAFT_DEPLOYMENT_INVENTORY.json",
                                "34a115c755bf65a50d548e974adaf707708fa580eea6466015ff1bd7e5131cfd"))
    draft = json.loads(bound(REPAIR / "DRAFT_GPU_DYNAMIC_BINDINGS.json",
                            "97d9bc58d26b3aadf21d0b55a41746c3727660b164a358217c7f06d945d32260"))
    root = inventory["proposed_root_for_future_gpu_only"]
    if root != draft["gpu_root"]:
        raise ValueError("reviewed stage and job roots differ")
    files = {}
    for name, row in inventory["reviewed_regular_files"].items():
        raw = bound(T5 / row["local"], row["sha256"])
        if len(raw) != row["bytes"]:
            raise ValueError(f"unexpected length: {name}")
        files[name] = raw
    hashes = {}
    for name in inventory["exact_dynamic_staged_paths"]:
        raw = (HERE / "review_bytes" / name).read_bytes()
        files["staged/deploy/" + name] = raw
        hashes[name] = sha(raw)
    files["inputs/frozen/frozen_h_manifest.jsonl"] = files["staged/deploy/frozen/frozen_h_manifest.jsonl"]
    if hashes["frozen/frozen_h_manifest.jsonl"] != draft["deterministic_member_file"]["sha256"]:
        raise ValueError("wrong synthetic members")
    scope_roles = (
        "control/supervise_private_scope.py", "control/identity_broker.py", "control/shadow_proc.py",
        "control/shadow_proc_base.py", "control/shared_common.py", "control/shadow_links.py",
        "control/exit_identity_r2.py",
    )
    scope = {"schema": "cl417-scope-prepare-v1", "action": "PREPARE_CPU_SCOPE",
             "attempt_id": root.rpartition("/")[2], "root": root, "prepare_seconds": 810,
             "role_sha256": {name: sha(files[name]) for name in scope_roles}}
    deploy = copy.deepcopy(draft["draft_expected_deploy_inputs_fields"])
    deploy.update(schema=deploy.pop("schema_after_approval"), scope=deploy.pop("scope_after_approval"))
    deploy["files"].update(hashes)
    files = dict(sorted(files.items()))
    role_table = {name: {"sha256": sha(value), "bytes": len(value)} for name, value in files.items()}
    flat = b"".join(files.values())
    encoded = base64.b64encode(gzip.compress(flat, mtime=0)).decode("ascii")
    body = (HERE / "cpu_static_stage_241.py").read_text(encoding="utf-8")
    segments = tuple(encoded[i:i+100] for i in range(0, len(encoded), 100))
    package = ("(\n" + "".join("    " + repr(chunk) + "\n" for chunk in segments) + ")")
    assignment = "BOUND = (" + package + ",\n    " + repr(role_table) + ",\n    " + repr(deploy) + ")\n"
    request = (HEAD + body + "\n" + "CL417_CPU_STATIC_PY\n").replace(
        '"""241 CPU staging only. Input bytes are embedded by build_cpu_request.py."""\n',
        '"""241 CPU staging only. Input bytes are embedded by build_cpu_request.py."""\n\n' + assignment, 1,
    ).encode()
    receipt = {"status": "REVIEW_ONLY_NOT_SENT",
               "host": "10.4.42.241", "root": root, "stage_filename": REQUEST,
               "request_sha256": sha(request), "request_bytes": len(request),
               "embedded_regular_bytes": len(flat), "embedded_regular_roles": role_table,
               "remote_timeout_s": 90, "transport_timeout_s": 115, "cpu_live_scope_reserved_s": 810,
               "dynamic_site_fields": ["actual H5 mtime, live private readonly mounts and protected-path visibility",
                                       "controller-ready, live host/boot/UID/namespace/cgroup and private gate binding"]}
    return request, receipt, scope


def main():
    request, receipt, scope = assemble()
    for name, data in (
        (REQUEST, request),
        ("FROZEN_241_CPU_STATIC_STAGE_REQUEST.json", encode(receipt)),
        ("PREPARE_SCOPE_LIVE_TEMPLATE.json", encode(scope)),
    ):
        with (HERE / name).open("xb") as stream:
            stream.write(data)
    print(json.dumps({key: receipt[key] for key in ("request_sha256", "request_bytes",
                                                    "embedded_regular_bytes", "remote_timeout_s")}, sort_keys=True))


if __name__ == "__main__":
    main()
