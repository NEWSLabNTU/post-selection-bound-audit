"""Issue the EVO 20 GB capacity rebind after genuine approval of the fresh P12 start."""

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")


def ref(path, raw):
    return {"path": str(path), "sha256": digest(raw)}


def pinned(path, expected):
    path = Path(path)
    require(path.resolve(strict=True) == path and stat.S_ISREG(path.lstat().st_mode), "noncanonical_reference")
    raw = path.read_bytes()
    require(digest(raw) == expected, "reference_digest")
    return raw


def envelope_bytes(envelope, key, expected):
    raw = base64.b64decode(envelope[key], validate=True)
    require(digest(raw) == expected, key + "_digest")
    return raw


def timestamp(raw):
    text = raw.decode("utf-8-sig")
    if text.lstrip().startswith("{"):
        return json.loads(text)
    blocks = re.findall(r"^~~~cl436-timestamp[ \t]*\r?\n([\s\S]*?)^~~~[ \t]*\r?$"
                        .replace("~~~", chr(96) * 3), text, re.MULTILINE)
    if blocks:
        require(len(blocks) == 1, "timestamp_record")
        return json.loads(blocks[0])
    fields = {}
    for key in ("push_commit", "pushed_at", "ruling_sha256"):
        entries = re.findall(r"^" + key + r":[ \t]*([^\r\n]+)", text, re.MULTILINE)
        require(len(entries) == 1, "timestamp_record")
        fields[key] = entries[0].strip()
    return fields


def credential(item, date, evidence, identities):
    return encode({"item": item, "status": "pass", "date": date,
                   "evidence_sha256": sorted(x["sha256"] for x in evidence), "identities": identities})


def write_new(path, raw):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())


def start_once(stage, run_root, launch, release_ref, launch_ref):
    """Use the original detached reader pattern after acquiring this sequence's fresh slot."""
    lock = stage / "control/admission.lock"
    admission = stage / "control/ADMISSION.jsonl"
    stdout = stage / "capture/controller.out"
    stderr = stage / "capture/controller.err"
    exit_path = stage / "audit/reader.exit"
    histories = tuple(Path(path) for path in launch["history"])
    require(not any(os.path.lexists(path) for path in
                    (lock, admission, run_root, stdout, stderr, exit_path, *histories)),
            "launch_slot_occupied")
    now = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
    intent = {"scope": "AutoBot WOMD P12 31F", "at": now, "release": release_ref, "launch_plan": launch_ref}
    write_new(lock, encode(intent))
    run_root.mkdir(mode=0o700)
    environment = {
        "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "TMPDIR": str(stage / "tmp"),
        "CUDA_VISIBLE_DEVICES": "", "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONPATH": launch["pythonpath"],
        "MPLCONFIGDIR": str(stage / "cache"),
        "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
        "BLIS_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "1", "NUMEXPR_NUM_THREADS": "1",
    }
    shell = """set -Cu
umask 077
ulimit -c 0
receipt=$1
shift
/usr/bin/nice -n 19 /usr/bin/ionice -c 2 -n 7 "$@"
rc=$?
printf '%s\\n' "$rc" > "$receipt"
exit "$rc"
"""
    with stdout.open("xb") as out, stderr.open("xb") as err:
        worker = subprocess.Popen(
            ["/bin/bash", "--noprofile", "--norc", "-c", shell, "_", str(exit_path), *launch["argv"]],
            cwd=launch["cwd"], env=environment, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
            start_new_session=True)
    write_new(admission, encode({**intent, "supervisor_pid": worker.pid}))
    print("P12_AB_31F LAUNCHED supervisor_pid=" + str(worker.pid), flush=True)


def main():
    request = json.load(sys.stdin)
    require(socket.gethostname() == "newslab-server-241", "host")
    inputs_raw = envelope_bytes(request, "inputs", request["inputs_sha256"])
    inputs = json.loads(inputs_raw)
    deployment_raw = envelope_bytes(request, "deployment", inputs["deployment"]["sha256"])
    deployment = json.loads(deployment_raw)
    paths = {key: Path(value) for key, value in inputs["placement_241"].items()}
    paths["input_inventory"] = paths["release"].with_name("SIGNED_INPUT_INVENTORY.json")
    bindings = Path(deployment["site"]["bindings"])
    run_root = Path(inputs["run_root"])
    stage = Path(deployment["site"]["administrative_root"])
    task = Path(deployment["site"]["task_root"])
    launch = inputs["launch_plan_fixed"]
    require(stage == task == run_root.parent and bindings == stage / "bindings"
            and str(run_root) == deployment["site"]["run_root"] == launch["run_root"]
            and all(p.parent == bindings for p in paths.values()), "site_scope")
    info = bindings.lstat()
    require(bindings.resolve(strict=True) == bindings and info.st_uid == os.getuid()
            and stat.S_ISDIR(info.st_mode) and stat.S_IMODE(info.st_mode) == 0o700, "private_bindings")
    fresh_paths = [run_root, stage / "control/admission.lock", stage / "control/ADMISSION.jsonl",
                   *(Path(p) for p in launch["history"])]
    require(not any(os.path.lexists(p) for p in fresh_paths), "run_occupied")
    require(not any(os.path.lexists(p) for p in paths.values()), "issue_occupied")

    prior = deployment["prior_attempt"]
    prior_root = Path(prior["root"])
    prior_site = Path(prior["site"])
    prior_exit = prior_site / "audit/reader.exit"
    require(prior_exit.read_text(encoding="ascii").strip() == "4"
            and not any(os.path.lexists(prior_root / "run" / f"ACCESS_{seed}.jsonl")
                        for seed in (20261006, 20261007, 20261008)), "prior_attempt_boundary")
    pinned(prior_site / "bindings/RELEASE.json", prior["release_sha256"])

    ruling_sha = inputs["approval"]["sha256"]
    ruling = envelope_bytes(request, "owner_ruling", ruling_sha)
    stamp_raw = envelope_bytes(request, "timestamp", request["timestamp_sha256"])
    stamp = timestamp(stamp_raw)
    commit = request["push_commit"]
    require(re.fullmatch("[0-9a-f]{40}", commit) and stamp["push_commit"] == commit
            and stamp["ruling_sha256"] == ruling_sha, "timestamp_binding")
    issued = datetime.now(timezone(timedelta(hours=8)))
    pushed = datetime.fromisoformat(stamp["pushed_at"])
    require(pushed.tzinfo is not None and pushed <= issued, "pushed_at")
    issued_text = issued.isoformat(timespec="seconds")

    stage_receipt = Path(inputs["site_stage_receipt"])
    require(stage_receipt == stage / "audit/P12_SOFTWARE_STAGE_R5.json", "stage_receipt_scope")
    stage_info = stage_receipt.lstat()
    require(stage_info.st_uid == os.getuid() and stat.S_ISREG(stage_info.st_mode)
            and stat.S_IMODE(stage_info.st_mode) == 0o600, "private_stage_receipt")
    stage_pin = inputs["site_stage_receipt_sha256"]
    require(stage_pin == request["stage_receipt_sha256"], "stage_receipt_digest_binding")
    stage_raw = pinned(stage_receipt, stage_pin)
    staged = json.loads(stage_raw)
    native = Path(deployment["site"]["software_root"]) / deployment["native_library"]["target"]
    native_sha = request["native_sha256"]
    require(staged["result"] == "P12_EVO_SOFTWARE_STAGED" and staged["run_root_absent"] is True
            and staged["prior_receipt_sha256"] == deployment["prior_software"]["receipt_sha256"]
            and staged["manifest_sha256"] == deployment["changes"]["manifest"]["sha256"]
            and staged["native_sha256"] == native_sha == deployment["native_library"]["sha256"],
            "software_stage_binding")

    previous = inputs["original_issuance"]
    original_release = json.loads(pinned(previous["release"]["path"], previous["release"]["sha256"]))
    original_cfg = json.loads(pinned(previous["config"]["path"], previous["config"]["sha256"]))
    cfg_pin = inputs["configuration"]["sha256"]
    cfg_raw = envelope_bytes(request, "configuration", cfg_pin)
    cfg = json.loads(cfg_raw)
    adjusted = {**original_cfg, "task_root": str(task),
                "budget": {**original_cfg["budget"], "disk_bytes": deployment["budget"]["disk_bytes"]}}
    require(cfg == adjusted and cfg_pin == deployment["changes"]["config"]["sha256"],
            "capacity_configuration")
    config_ref = ref(paths["configuration"], cfg_raw)
    require(launch["config"] == config_ref, "launch_configuration")
    manifest_pin = deployment["changes"]["manifest"]["sha256"]
    manifest_raw = envelope_bytes(request, "code_manifest", manifest_pin)
    manifest = json.loads(manifest_raw)
    require(manifest_pin == request["code_manifest_sha256"] and manifest["files"][str(native)] == native_sha,
            "final_code_manifest_binding")
    pythonpath = deployment["repair_software"]["pythonpath"]
    require(launch["pythonpath"] == pythonpath and launch["io_priority"] == "best_effort_7"
            and launch["matplotlib_cache"] == str(stage / "cache"),
            "launch_runtime_binding")
    for path, expected in deployment["repair_software"]["pythonpath_files"].items():
        require(Path(path).parent.parent == Path(pythonpath) and manifest["files"].get(path) == expected,
                "pythonpath_manifest_binding")
        pinned(path, expected)

    # Recheck the same on-site budgets before issuing anything that may consume the single start.
    budget = deployment["budget"]
    require(stage.stat().st_dev == Path("/mnt/evo").stat().st_dev, "evo_capacity_device")
    volume = os.statvfs(stage)
    available_disk = volume.f_bavail * volume.f_frsize
    required_disk = budget["evo_reserve_bytes"] + budget["disk_bytes"]
    with open("/proc/meminfo", encoding="ascii") as memory:
        available_ram = next(int(line.split()[1]) * 1024 for line in memory
                             if line.startswith("MemAvailable:"))
    print(f"P12_EVO_PRELAUNCH_CAPACITY evo_available={available_disk} evo_required={required_disk} "
          f"ram_available={available_ram} ram_required={budget['ram_bytes']}", flush=True)
    require(available_disk >= required_disk and available_ram >= budget["ram_bytes"], "capacity")

    old_s0 = os.path.abspath(cfg["s0_features"]["20261008"][0])
    new_items = {"final_code_freeze", "fresh_run_state", "release_for_this_read"}
    preserved = {key: item for key, item in original_release["items"].items() if key not in new_items}
    require(all(os.path.abspath(e["path"]) != old_s0 for group in preserved.values() for e in group),
            "old_third_s0_in_evidence")

    fresh_raw = encode({"run_root": str(run_root), "checked_at": issued_text, "absent": [str(p) for p in fresh_paths],
                        "software_stage": ref(stage_receipt, stage_raw)})
    owner_ref = ref(paths["owner_ruling"], ruling)
    stamp_ref = ref(paths["timestamp_record"], stamp_raw)
    manifest_ref = ref(paths["code_manifest"], manifest_raw)
    fresh_ref = ref(paths["freshness_evidence"], fresh_raw)
    packet_raw = encode({"mode": "real", "scope": inputs["scope"], "run_root": str(run_root),
                         "config": config_ref, "code_manifest": manifest_ref,
                         "fresh_run_state": fresh_ref, "review": deployment["supporting_review"],
                         "software_stage": ref(stage_receipt, stage_raw), "launch_plan_fixed": launch,
                         "owner_ruling": owner_ref, "timestamp_record": stamp_ref, "push_commit": commit})
    packet_ref = ref(paths["signing_packet"], packet_raw)
    evidence = {"final_code_freeze": [manifest_ref], "fresh_run_state": [fresh_ref],
                "release_for_this_read": [owner_ref, packet_ref]}
    identities = {"final_code_freeze": {**manifest, "manifest_sha256": manifest_ref["sha256"]},
                  "fresh_run_state": {"run_root": str(run_root)},
                  "release_for_this_read": {"run_root": str(run_root)}}
    cred = {key: credential(key, issued_text, evidence[key], identities[key]) for key in evidence}
    release = dict(original_release, run_root=str(run_root), user_release_ruling=owner_ref,
                   timestamp_record=stamp_ref, push_commit=commit,
                   label_free_roots=[*original_release["label_free_roots"], str(bindings)],
                   items={**preserved, **{key: [*evidence[key], ref(paths[key], cred[key])] for key in cred}})
    release.pop("existence_check", None)
    release_raw = encode(release)
    release_ref = ref(paths["release"], release_raw)
    inventory_raw = encode({"config": config_ref, "code_manifest": manifest_ref,
                            "first_read_release": previous["release"], "runtime_inputs": manifest["inputs"]})
    inventory_ref = ref(paths["input_inventory"], inventory_raw)
    issuance_raw = encode({"mode": "real", "run_root": str(run_root), "issued_at": issued_text,
                           "config": config_ref, "code_manifest": manifest_ref,
                           "signing_packet": packet_ref, "user_release_ruling": owner_ref,
                           "timestamp_record": stamp_ref, "push_commit": commit, "release": release_ref,
                           "input_inventory": inventory_ref, "freshness_evidence": fresh_ref})
    issued_launch = {**launch, "release": release_ref, "formal_issuance": ref(paths["issuance"], issuance_raw),
                     "argv": [release_ref["sha256"] if x == "{issued_release_sha256}" else x for x in launch["argv"]]}
    launch_raw = encode(issued_launch)
    output = {**cred, "configuration": cfg_raw, "owner_ruling": ruling, "timestamp_record": stamp_raw,
              "freshness_evidence": fresh_raw,
              "signing_packet": packet_raw, "code_manifest": manifest_raw, "input_inventory": inventory_raw,
              "release": release_raw, "issuance": issuance_raw, "launch_plan": launch_raw}
    for role, raw in output.items():
        write_new(paths[role], raw)
    target_index = encode({"placement": {paths[key].name: ref(paths[key], value) for key, value in output.items()},
                           "launch_plan_digest_for_external_argument": digest(launch_raw)})
    write_new(paths["host_index"], target_index)
    print("P12_AB_31F ISSUED index_sha256=" + digest(target_index) + " release_sha256=" + digest(release_raw)
          + " launch_sha256=" + digest(launch_raw), flush=True)
    if request.get("start_once") is True:
        start_once(stage, run_root, issued_launch, release_ref, ref(paths["launch_plan"], launch_raw))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print("P12_AB_31F ISSUE_HOLD " + (str(exc) if type(exc) is ValueError else type(exc).__name__))
        raise SystemExit(4)
