"""Build unsigned, local readiness materials from exact already-bound sources."""
import base64
import hashlib
import io
import json
import pickle
import re
from pathlib import Path, PurePosixPath


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CHECKS = HERE.parent
SHARED = CHECKS / "ab_shared_gpu_bindings"
ENG = CHECKS / "ab_engineering_closeout"
DECISION = CHECKS / "ab_241_gpu_decision"
CPU = CHECKS / "ab_exit_probe_disconnect_r2"
FIXTURE = DECISION / "unsigned_model_fixture"
OUT = HERE / "prepared_non_authority"
CANDIDATE = ROOT / ("cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/"
                    "00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh")
JOB = CHECKS.parent / "launch/job_formal_local.py"
ATTEMPT = "cl417-ab-rehearsal-20261125-exit-r1"
LAB = PurePosixPath("/home/thsxw/cl417_exposure/ab_shadow") / ATTEMPT
DATASET = "cl417-ab-pure-synthetic"
BUS = "00000000:04:00.0"
BOARD_UUID = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"

PINS = {
    ROOT / "DISPATCH_CL417_GPU_AB_RELEASE_READINESS_AFTER_CPU_EXIT.md": "fcf385ceab927c8b597c48bc38de83addfb67c26cebfac3e3da7797563e45876",
    ROOT / "CLAIMS_DISPATCH_CL417_GPU_AB_RELEASE_READINESS_AFTER_CPU_EXIT.txt": "81d8bb62d7677284b5714026d29ecc1d84e7bcc8bc6d51cc5d761295be3c65f",
    ROOT / "GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md": "2dadccf739c43868cf9c17eeb8921d8b3f4caa9f9688161ea02cb4b6145e6662",
    CPU / "REPORT_CL417_CPU_EXIT_ONCE.md": "6d6c756ec9a7c68b4b86aace1f4c4b82a89873de937f078ed83f40f84a9f69f0",
    CPU / "execution_records/disposition.json": "ab080c6ae770dba31c407f74f77b183b7a4a1c190dff26154e35dc56ac01762b",
    CPU / "execution_records/second_stdout.txt": "a51214077f0e6d6dfdda29265e1b48d412c9868198404e875fae8e6186b12caa",
    CPU / "execution_records/first_connection.json": "920b664701e7ed3f97261566f1e2c0cb45575fd8c6678f79ec6c850c1342c41c",
    CPU / "execution_records/second_connection.json": "8102d83c4ab114448af9a326895d5d2c9abbbad11118482945671e7440ff825b",
    CPU / "FROZEN_REQUESTS.json": "c28fe060d9bb4072846794605e92bfaf931f3df146dfb812c6d0b8b52e81546f",
    DECISION / "DECISION_CL417_241_GPU_AB_REVIEW.md": "aa4222c69562c83384d11796328902979dd2e7b925a2bd26267c0a079337c42a",
    DECISION / "DECISION_INVENTORY.json": "521d422b40d3ecdb1adbee36738ccf484c2d3e856a6ded44d931c65585f96e30",
    ENG / "REPORT_CL417_SHADOW_ENGINEERING_CLOSEOUT.md": "b0d8b86036fb834837e72c4e3bb20a1fce1365ca9c03261a4e4d6621d4cc66f1",
    ENG / "AUTHORIZATION_MATRIX_AND_UNSIGNED_DRAFT_R2.md": "e9451dbc6aba64fde1212195f27c2cf2f09101d1b00887979c6df5d7053976e0",
    ENG / "observe_shared_r2.py": "e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34",
    ENG / "check_shared_r2.py": "0b476876699e1de9424d1721873bac9b0e9f5298c1c0cb6c1ba809efcddf3a32",
    ENG / "records/device_tests.jsonl": "127a2475f2d11a2dd6bd6102bd9ca6dc5c9aa50cdece1da3f0472a42d24416a9",
    SHARED / "shadow/start_shared.py": "ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310",
    SHARED / "staged/shadow_sequence.sh": "b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec",
    SHARED / "shadow/watch_shared.py": "5991ba697ffa5a960342a86b620c74f52d980ed65db962bafba8f23a9726cfc9",
    SHARED / "shadow/start_241.sh": "e758393f7b08f44d5b9d8a94007033e2a7c0719c84c1da303b34de1a526a7365",
    SHARED / "shadow/shared_common.py": "bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a",
    SHARED / "shadow/code_pins.json": "1c6c70dc9007af25cbb14e64c94c885f08f22fa9e45166db84c5877a26b1f742",
    SHARED / "staged/verify_deploy.py": "901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c",
    SHARED / "staged/site_lock.shared.pending.json": "0284ec4e529bf735bb2d6d059f3b97ae03915ebc9d66c636e88efcdac358c0f4",
    FIXTURE / "fixture_manifest.json": "755582faa9b88d1893e7b297bdb27e3873ad7aaa0ba75951d99efefa160f9bc8",
    CANDIDATE: "06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b",
    JOB: "a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533",
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(item, got, want):
    print(json.dumps({"item": item, "observed": got, "expected": want}, sort_keys=True), flush=True)
    if got != want:
        raise ValueError(item)


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def store(name, raw):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("xb") as stream:
        stream.write(raw)
    return {"local": p.relative_to(ROOT).as_posix(), "sha256": sha(raw), "bytes": len(raw)}


def closed_cpu(result):
    roles = {"init", "job", "leaf", "controller", "timeout", "first_observer"}
    return (result["result"] == "PASS" and result["native_disconnect"]["transport"] == "ssh_stdout_epipe"
            and result["first_connection"] != result["independent_connection"]
            and set(result["host_disposition"]) == roles
            and all(row["state"] == "gone" for row in result["host_disposition"].values())
            and result["namespace_exit"]["disposition"] == "requested"
            and result["namespace_exit"]["own_job_still_live"] is True
            and result["namespace_wrapper"]["rc"] == 0)


class PlainIndex(pickle.Unpickler):
    def find_class(self, module, name):
        raise ValueError("generated cache indexes must contain only plain data")


def index_ok(raw, h5, keys):
    handle = io.BytesIO(raw)
    rows = PlainIndex(handle).load()
    return handle.read() == b"" and list(rows) == keys and all(row == {"h5_path": str(h5)} for row in rows.values())


def member_rows(raw, keys, h5_sha):
    return [json.loads(line) for line in raw.splitlines()] == [
        {"root_id": DATASET, "artifact_sha256": h5_sha, "h5_name": "0.h5", "record_key": key} for key in keys
    ]


def read_inputs():
    for path, expected in PINNED.items():
        check(path.relative_to(ROOT).as_posix() + " SHA", sha(path.read_bytes()), expected)
    original = json.loads((CPU / "execution_records/disposition.json").read_bytes())
    result = next(json.loads(row) for row in (CPU / "execution_records/second_stdout.txt").read_bytes().splitlines()
                  if row.startswith(b"{"))
    check("raw CPU second readback matches durable disposition", result == original["evidence"], True)
    check("CPU disposition closes its own test", closed_cpu(result), True)
    first = json.loads((CPU / "execution_records/first_connection.json").read_bytes())
    second = json.loads((CPU / "execution_records/second_connection.json").read_bytes())
    loss = result["native_disconnect"]
    client_times = [first["ready_received_at"]["monotonic_ns"], first["client_disconnected_at"]["monotonic_ns"],
                    second["started_at"]["monotonic_ns"], second["finished_at"]["monotonic_ns"]]
    server_times = [first["ready"]["monotonic_ns"], loss["disconnect_at"]["monotonic_ns"],
                    loss["live_after"]["monotonic_ns"], result["namespace_exit"]["monotonic_ns"],
                    result["namespace_wrapper"]["monotonic_ns"], result["monotonic_ns"]]
    check("CPU local and server monotonic order and rc",
          [client_times == sorted(client_times), server_times == sorted(server_times),
           first["alive_before_close"], first["ssh_rc"] != 0, second["ssh_rc"]], [True, True, True, True, 0])
    variant = {**result, "host_disposition": {**result["host_disposition"],
                                            "job": {**result["host_disposition"]["job"], "state": "UNKNOWN"}}}
    check("CPU job UNKNOWN must not close", closed_cpu(variant), False)
    live = result["native_disconnect"]["tree"]
    check("CPU in-namespace init and disjoint GPU-relevant numeric views",
          [live["init"]["nspid"][-1], live["job"]["nspid"][0] != live["job"]["nspid"][-1]], [1, True])
    report = json.loads((FIXTURE / "fixture_manifest.json").read_bytes())
    for name, pinned in report["artifacts"].items():
        raw = (FIXTURE / name).read_bytes()
        check("model fixture " + name, {"sha256": sha(raw), "bytes": len(raw)}, pinned)
    keys = json.loads((FIXTURE / "record_keys.json").read_bytes())
    check("512 distinct ordered keys", [len(keys), len(set(keys)), sorted(keys) == keys], [512, 512, True])
    check("local unsigned membership", member_rows((FIXTURE / "unsigned_membership.jsonl").read_bytes(),
                                                     keys, report["artifacts"]["0.h5"]["sha256"]), True)
    return result, keys, report


def static_chain(result):
    start = (SHARED / "shadow/start_shared.py").read_text(encoding="utf-8")
    sequence = (SHARED / "staged/shadow_sequence.sh").read_text(encoding="utf-8")
    watcher = (SHARED / "shadow/watch_shared.py").read_text(encoding="utf-8")
    job = JOB.read_text(encoding="utf-8")
    observations = {
        "frozen old host entry writes attempt and runs sequence": all(x in start for x in (
            "records/attempt_started.json", "control/shadow_sequence.sh", "subprocess.run")),
        "old sequence only calls watcher": "watch_shared.py" in sequence and "observe_shared" not in sequence,
        "no r2 observer or checker calls in existing startup chain": all(
            all(x not in part for x in ("observe_shared_r2", "check_shared_r2"))
            for part in (start, sequence, watcher, job)),
        "CPU supervisor is not called in old startup chain": all("cpu_exit_probe_r2" not in part
                                                                  for part in (start, sequence, watcher, job)),
        "watcher owner lookup is local proc": "os.stat('/proc/%d' % pid)" in watcher,
        "native job matches NVML PID directly": "f[1] == str(pid)" in job,
        "native job owns PID coming from subprocess": "sampler.sample(proc.pid)" in job,
        "old 120s watcher liveness window remains": "time.sleep(120)" in watcher,
    }
    for label, value in observations.items():
        check(label, value, True)
    observed = result["native_disconnect"]["tree"]["job"]["nspid"]
    host_pid, inner_pid = map(str, (observed[0], observed[-1]))
    check("offline same-numeric native join", [row for row in [host_pid] if row == host_pid], [host_pid])
    check("offline split PID view must not join by equality", [row for row in [host_pid] if row == inner_pid], [])
    return observations


def programs():
    source = CANDIDATE.read_bytes()
    pins = json.loads((SHARED / "shadow/code_pins.json").read_bytes())
    check("14 pinned native code members", len(pins), 14)
    entries = []
    for name, want in sorted(pins.items()):
        encoded = re.search(rb"(?ms)^base64 -d > \"\$DDIR/" + re.escape(name.encode())
                            + rb"\" <<'B64_EOF'\n(.*?)^B64_EOF$", source)[1]
        raw = base64.b64decode(b"".join(encoded.split()), validate=True)
        check("unchanged native " + name, sha(raw), want)
        entries.append({**store("native_reference/" + name, raw), "prospective": "staged/deploy/" + name})
    sample = next(iter(pins.values()))
    altered = ("0" if sample[0] != "0" else "1") + sample[1:]
    check("single program SHA field mismatch rejected", sample == altered, False)
    return entries


def write_assets(result, keys, fixture, observations):
    OUT.mkdir()
    outputs = programs()
    posix_fixture = LAB / "fixtures" / DATASET / "train" / "0.h5"
    posix_arm = LAB / "inputs/cache" / DATASET / "train" / "0.h5"
    paths = {}
    for label, path in (("source", posix_fixture), ("arm", posix_arm)):
        payload = {key: {"h5_path": str(path)} for key in keys}
        encoded = pickle.dumps(payload, protocol=4)
        check(label + " plain ordered POSIX index", index_ok(encoded, path, keys), True)
        bad = dict(payload)
        bad[keys[0]] = {"h5_path": "/outside-this-shadow/0.h5"}
        check(label + " one path changed", index_ok(pickle.dumps(bad, protocol=4), path, keys), False)
        index = str(path.with_name("file_list.pkl").relative_to(LAB))
        relative = "indexes/" + label + "/file_list.pkl"
        outputs.append({**store(relative, encoded), "prospective": index})
        paths[label] = {"planned_h5": str(path), "planned_index": index, "index_bytes": relative}
    start_name = "00000000_04_00.0/" + ATTEMPT + "/start_241.sh"
    output = json_bytes({start_name: PINS[SHARED / "shadow/start_241.sh"]})
    outputs.append({**store("watcher/SCRIPT_SHA256.json", output), "prospective": "control/watcher/SCRIPT_SHA256.json"})
    assets = {
        "proposed_shadow_id": ATTEMPT, "prospective_root": str(LAB), "gpu_index": 1, "gpu_bdf": BUS, "gpu_uuid": BOARD_UUID,
        "state": "local_unsigned_needs_owner_confirmation_and_site_binding",
        "fixture_source": str((FIXTURE / "0.h5").relative_to(ROOT)), "fixture": fixture["artifacts"],
        "indexes": paths, "cache_path": str(LAB / "inputs/cache"),
        "train_data_path": str(LAB / "inputs/nominal/train" / DATASET),
        "source_pin_manifest": {path.relative_to(ROOT).as_posix(): pin for path, pin in PINS.items()},
        "generated": outputs, "static_chain_observations": observations,
        "cpu_precedent": {"case": result["case"], "source": "execution_records/disposition.json",
                          "first_transport_lost": True, "same_tree_live_afterward": True, "second_readback_gone": 6},
        "pending_real_bytes": ["bound GPU supervision and independent exit/readback entry",
                              "actual isolated site/mount/PID mapping and exact observer call integration",
                              "on-site root, link, mode and mtime",
                              "accepted fixture basis, formal-shaped shadow application, job/payload/config and deployment manifest",
                              "approved site lock, separate decision and one shadow-only release after watcher start",
                              "actual settled predecessor identity"],
    }
    final = store("PROPOSED_ASSET_INDEX.json", json_bytes(assets))
    print(json.dumps({"output": final, "local_files": len(outputs)}, sort_keys=True), flush=True)
    print("SCOPE_FROM_CODEX: exact named reads and local unsigned artifacts only; no SSH, CPU rerun, live entry or GPU attempt")


def main():
    result, keys, fixture = read_inputs()
    write_assets(result, keys, fixture, static_chain(result))


if __name__ == "__main__":
    main()
