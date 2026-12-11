"""Bind CL417 #3022 and emit three exclusive, reproducible handover requests."""

import base64
import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[3]
BASE = HERE.parent
ORIGINAL = WORKSPACE / "cl417_exposure_retraining/checks/20261123_cl612"
WRAPPER = WORKSPACE / "cl131_post_seed2_tools/phase_b/ssh_log.py"
DISPATCH = WORKSPACE / "DISPATCH_CL417_S1_SERVER_HANDOVER_r2.md"
SOURCE = BASE / "records/invocation_0003"
SERVER = "/home/thsxw/cl417_exposure"
ROOT = SERVER + "/s1_v3v2_live_20261125_3022"
HOST = "10.4.42.241"
GPU = "00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
DISPATCH_SHA = "8a0befe6954daaca438f8b4b4ce43500e53522e88284d23914c2f8436dc0e958"
C05 = "b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393"
C06 = "f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196"
C07 = "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def create(name, data):
    with (HERE / name).open("xb") as handle:
        handle.write(data)


def assert_equal(label, observed, expected):
    print(f"{label} observed={observed} expected={expected}", flush=True)
    if observed != expected:
        raise ValueError(label)


def seed_data():
    latest = json.loads((SOURCE / "meta.json").read_bytes())
    coverage = json.loads((SOURCE / "coverage.json").read_bytes())
    with (WRAPPER.parent / "ssh_log/index.jsonl").open(encoding="utf-8") as handle:
        index = [json.loads(row) for row in handle]
    s1_index = [row for row in index if row["host"] == HOST and row["request_sha256"] == C05]
    assert_equal("completed desktop sends", [row["n"] for row in s1_index], [3020, 3021, 3022])
    assert_equal("all desktop wrappers have completed raw receipts",
                 [row["rc"] for row in s1_index if row.get("end")], [0, 0, 0])
    assert_equal("last desktop wrapper", s1_index[-1], latest)
    assert_equal("accepted desktop cursor", coverage["verified_through_epoch"], 23)
    assert_equal("accepted desktop covered epochs", coverage["compared_epochs"], list(range(1, 24)))
    assert_equal("desktop judgment", coverage["status"], "ALL_HOLD")
    assert_equal("desktop matrix admission", coverage["allowed_binding_precondition"]["admitted"], True)
    raw = (SOURCE / "stdout.txt").read_bytes()
    assert_equal("desktop stdout", sha(raw), latest["stdout_sha256"])
    judge = (SOURCE / "judge_stdout.txt").read_bytes()
    assert_equal("desktop judge verdict", judge.decode().splitlines()[-1], "JUDGE ALL_HOLD")
    quiescent = {
        "from_log": 3022, "verified_epoch": 23, "desktop_sends": s1_index,
        "desktop_sender": "QUIESCENT", "unresolved_sends": [],
        "exited_local_sessions": [99456, 88071, 77776],
        "owner_transition": "Desktop sends stay paused through independent server receipt or safe fallback.",
        "dispatch_sha256": DISPATCH_SHA,
    }
    seed = {
        "local_wrapper_log": 3022, "status": "ALL_HOLD", "verified_epoch": 23,
        "compared_epochs": coverage["compared_epochs"],
        "configuration_precondition": coverage["allowed_binding_precondition"],
        "desktop_meta_sha256": sha((SOURCE / "meta.json").read_bytes()),
        "desktop_coverage_sha256": sha((SOURCE / "coverage.json").read_bytes()),
        "desktop_stdout_sha256": sha(raw), "desktop_judge_stdout_sha256": sha(judge),
        "desktop_quiescent_sha256": sha(dump(quiescent)),
    }
    run_ids = {"v3": "a93dde243a8a4fddbdc3ff9f5bb9387b",
               "v2": "419f3d89d8a64662975b40c5c7da31c9"}
    runs = {}
    for side, run_id in run_ids.items():
        root = SERVER + f"/mx_r{side[-1]}/runtime/cl417-mx-s20261007-{side}"
        parts = next(line.split("|") for line in raw.decode().splitlines()
                     if line.startswith(f"A_CKPT|{side}|") and "|epoch 23|" in line)
        assert_equal(f"{side} native run and epoch 23 file", parts[5],
                     root + f"/checkpoints/epoch=023-b{run_id[:16]}.ckpt")
        runs[side] = {"id": run_id, "root": root, "epoch_23_sha256": parts[6].split(" ")[1]}
    return quiescent, seed, runs


def request_prefix():
    return f"""nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
set -eu
gpu="$(nvidia-smi --query-gpu=pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null)"
test "$gpu" = '{GPU}'
test "$(id -un)" = thsxw
umask 077
"""


def requests(config, manifest, sources):
    manifest_sha = sha(manifest)
    full_bundle = dict(sources, **{"MANIFEST.json": manifest})
    encoded = {name: base64.b64encode(data).decode() for name, data in full_bundle.items()}
    stage = request_prefix() + f"""exec python3 -I -B -S - <<'CL417_S1_STAGE'
import base64
import hashlib
import json
import os
from pathlib import Path

root = Path({ROOT!r})
bundle = {{name: base64.b64decode(data, validate=True) for name, data in {encoded!r}.items()}}
expected = {dict(config["files"], **{"MANIFEST.json": manifest_sha})!r}
if {{name: hashlib.sha256(data).hexdigest() for name, data in bundle.items()}} != expected:
    raise SystemExit("S1_STAGE bundle digest mismatch before write")
program = {{"__name__": "_cl417_s1_stage"}}
exec(compile(bundle["controller.py"], "controller.py", "exec"), program)
config = json.loads(bundle["MANIFEST.json"])
identity = program["site"](config)
if root.parent.resolve() != root.parent or not root.parent.is_dir():
    raise SystemExit("S1_STAGE unexpected parent")
root.mkdir(mode=0o700)
(root / "records").mkdir(mode=0o700)
for name, data in bundle.items():
    path = root / name
    with path.open("xb") as out:
        out.write(data)
        out.flush()
        os.fchmod(out.fileno(), 0o400)
        os.fsync(out.fileno())
program["sync_dir"](root)
program["sync_dir"](root.parent)
_, pins = program["preflight"](root, {manifest_sha!r})
print("S1_STAGE " + json.dumps({{"root": str(root), "pins": pins,
      "site": identity, "manifest_sha256": {manifest_sha!r}, "observed_at": program["now"]()}}, sort_keys=True))
CL417_S1_STAGE
"""
    outputs = {"stage_241.sh": stage.encode()}
    for action in ("activate", "status"):
        outputs[f"{action}_241.sh"] = (request_prefix() +
            f"exec python3 -I -B -S '{ROOT}/controller.py' {action} '{ROOT}' '{manifest_sha}'\n").encode()
    return outputs


def main():
    cmp_path = ORIGINAL / "script/cmp_v3v2_cl612_241.sh"
    judge_path = ORIGINAL / "compare/judge_v3v2_cl612_r2.py"
    for name, path, expected in (("C05", cmp_path, C05), ("C06", judge_path, C06),
                                 ("C07", WRAPPER, C07), ("dispatch", DISPATCH, DISPATCH_SHA)):
        assert_equal(name, sha(path.read_bytes()), expected)
    quiescent, seed, runs = seed_data()
    sources = {"controller.py": (HERE / "controller.py").read_bytes(),
               "cmp_v3v2_cl612_241.sh": cmp_path.read_bytes(),
               "judge_v3v2_cl612_r2.py": judge_path.read_bytes(),
               "SEED_3022.json": dump(seed)}
    config = {
        "root": ROOT, "seed": seed, "runs": runs,
        "files": {name: sha(data) for name, data in sources.items()},
        "host_identity": {"host": "newslab-server-241", "uid": 1000090,
                          "boot_id": "f109deb2-a488-4e80-afaa-480cf6c65d59"},
        "training": {"job": {"pid": 4027908, "birth_ticks": 591541702},
                     "entry": {"pid": 4028019, "birth_ticks": 591541730}},
        "terminal_path": SERVER + "/mx_r3/code/job/terminal.json",
        "gpu_index_1": GPU,
        "last_epoch": 100, "publication_interval_seconds": 45,
        "compare_timeout_seconds": 3000, "judge_timeout_seconds": 45,
        "max_lifetime_seconds": 80 * 3600,
        "per_file_max_bytes": 2 * 1024**2, "max_receipt_bytes": 10 * 1024**2,
        "reserve_free_bytes": 256 * 1024**2, "receipt_budget_bytes": 128 * 1024**2,
        "dispatch_sha256": DISPATCH_SHA, "wrapper_sha256": C07,
    }
    manifest = dump(config)
    payloads = requests(config, manifest, sources)
    # C07 evaluates ASCII text before sending and logs its SHA. These requests
    # are deliberately LF and ASCII so that transport bytes and logged SHA agree.
    for name, payload in payloads.items():
        assert_equal(name + " is LF ASCII", payload.decode("ascii").encode("ascii") == payload
                     and b"\r" not in payload, True)
        assert_equal(name + " initial command", payload.splitlines()[0].split()[0], b"nvidia-smi")
    create("LOCAL_SENDER_QUIESCENT.json", dump(quiescent))
    create("SEED_3022.json", dump(seed))
    create("MANIFEST.json", manifest)
    for name, payload in payloads.items():
        create(name, payload)
    plan = {"manifest_sha256": sha(manifest),
            "transport_argv": {name: ["python", str(WRAPPER.relative_to(WORKSPACE)).replace("\\", "/"),
                                       HOST, "--script", str((HERE / name).relative_to(WORKSPACE)).replace("\\", "/"),
                                       "--timeout", "60"] for name in payloads},
            "request_sha256": {name: sha(payload) for name, payload in payloads.items()},
            "observer_argv": ["<241 python3>", "-I", "-B", "-S", ROOT + "/controller.py", "run",
                              ROOT, sha(manifest)],
            "comparator_argv": ["/bin/bash", "--noprofile", "--norc", "-s"],
            "comparator_stdin_sha256": C05,
            "judge_argv": ["<241 python3>", "-I", "-B", ROOT + "/judge_v3v2_cl612_r2.py",
                           ROOT + "/records/after_<cursor>/stdout.txt"],
            "judge_file_sha256": C06,
            "control_root": ROOT}
    create("REQUESTS.json", dump(plan))
    print("REQUESTS_FROZEN " + json.dumps(plan, sort_keys=True))


if __name__ == "__main__":
    main()
