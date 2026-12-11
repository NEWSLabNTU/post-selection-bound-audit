"""Fixed remote program transmitted by the one-shot A4 runner."""
from __future__ import annotations

import base64
import gzip
import io
import json
import lzma
import math
import os
import re
import sys
import time
from pathlib import Path

from a4_action_wire_v3 import (
    FILE_CAP, PACKAGE_CAP, REMOTE_PYTHON, STDERR_CAP, WORK, canonical, digest, instant, new_file,
    now, read_file, require, timeouts, transport_once, GPU_OBSERVATION_CAP, GPU_PHASES,
    GPU_STAGE_STATUS, GPU_STATUS, GPU_SUCCESS_FIELDS, gpu_artifact_name,
    validate_gpu_observation, validate_gpu_sequence,
)

RESULT_SCHEMA = "skillformer_a4_remote_result_v3"
TASK_ARTIFACTS = ("checkpoint.pt", "provenance.json", "completion.json")
ROLE_ARTIFACTS = ("inputs_manifest.json", "targets_manifest.json", "finalization_receipt.json", "summary.json")
BUSY = "GPU_BUSY_DO_NOT_START"
FAILURE = "FAILED_NO_RETRY"
NESTED_WARNING = re.compile(
    rb"[^\x00-\x1f\x7f]+:[0-9]+: UserWarning: The PyTorch API of nested tensors is in "
    rb"prototype stage and will change in the near future\."
    rb"( We recommend specifying layout=torch\.jagged when constructing a nested tensor, as "
    rb"this layout receives active development, has better operator coverage, and works with torch\.compile\.)?"
    rb"( \(Triggered internally at [^()\x00-\x1f\x7f]*/aten/src/ATen/NestedTensorImpl\.cpp:[0-9]+\.\))?"
)
NESTED_SOURCE = re.compile(rb"[ \t]+[^\x00-\x08\x0a-\x1f\x7f]*nested[^\x00-\x08\x0a-\x1f\x7f]*")


def own_root(text):
    path = Path(text)
    require(str(path.parent) == WORK and str(path) == text
            and re.fullmatch(r"a4_[a-z0-9][a-z0-9_]{0,46}", path.name)
            and path.resolve() == path, "remote work root or symlink differs")
    return path


def plain_directory(path):
    require(path.is_dir() and path.resolve() == path, "remote directory or symlink differs: " + path.name)


def package(config):
    packed = base64.b64decode(config["package_b64"], validate=True)
    if config["action"] == "aggregate":
        codec = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=64 << 20)
        raw = codec.decompress(packed, max_length=PACKAGE_CAP + 1)
        require(codec.eof and not codec.unused_data, "role package stream/trailing bytes differ")
    else:
        with gzip.GzipFile(fileobj=io.BytesIO(packed)) as stream:
            raw = stream.read(PACKAGE_CAP + 1)
    require(0 < len(raw) <= PACKAGE_CAP, "remote package exceeds cap")
    value = json.loads(raw)
    require(raw == canonical(value) and set(value) == set(config["files"]), "upload package closure differs")
    files = {}
    for name, data in value.items():
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,91}", name), "remote upload path differs")
        decoded = base64.b64decode(data, validate=True)
        require(0 < len(decoded) <= FILE_CAP and digest(decoded) == config["files"][name],
                "payload file SHA/size differs: " + name)
        files[name] = decoded
    return files


def verify_files(root, files):
    plain_directory(root)
    for name, expected in files.items():
        require(digest(read_file(root / name)) == expected, "remote file SHA differs: " + name)
    return files


def write_files(root, files, expected):
    root.mkdir()
    for name, raw in files.items():
        new_file(root / name, raw)
    return verify_files(root, expected)


def child_environment(root):
    return dict(os.environ, HOME=str(root), TMPDIR=str(root), XDG_CACHE_HOME=str(root / "xdg_cache"),
                TORCH_HOME=str(root / "torch_cache"), PYTHONDONTWRITEBYTECODE="1",
                WANDB_MODE="disabled")


def artifact(path, cap):
    return encode_artifact(read_file(path, cap))


def encode_artifact(raw):
    return {"size_bytes": len(raw), "sha256": digest(raw),
            "b64": base64.b64encode(raw).decode("ascii")}


def probe(config):
    raw = base64.b64decode(config["probe_source_b64"], validate=True)
    require(digest(raw) == config["probe_source_sha256"], "GPU probe SHA differs")
    approval = json.loads(base64.b64decode(config["probe_approval_b64"], validate=True))
    require(approval["gpu_status_read_authorized"] is True and approval["training_authorized"] is False
            and approval["user_approval_verbatim"].strip() and instant(approval["expires_at"]) > now(),
            "separate GPU status approval absent/expired")
    scope = {"__name__": "_a4_pinned_gpu_probe"}
    exec(compile(raw, "a4_gpu_idle_probe_v1.py", "exec"), scope)
    result = scope["run"]()
    busy = result["status"] == "BUSY_DO_NOT_START"
    return BUSY if busy else "GPU_IDLE", 3 if busy else 0, result


def gpu_artifacts(root, result, cap):
    checks, evidence = {}, {}
    for phase in GPU_PHASES:
        name = gpu_artifact_name(phase)
        path = root / name
        if not path.exists():
            continue
        item = artifact(path, GPU_OBSERVATION_CAP)
        raw = base64.b64decode(item["b64"], validate=True)
        obs = validate_gpu_observation(json.loads(raw), phase, cap)
        require(raw == canonical(obs), "GPU observation must use canonical bytes")
        checks[phase] = obs
        evidence[name] = item
    validate_gpu_sequence(checks, result["child_started_at"], result["child_finished_at"])
    return checks, evidence


def run_task(config, root, result, origin):
    bundle = own_root(config["bundle_root"])
    result["verified_files"] = verify_files(bundle, config["bundle_files"])
    files = package(config)
    require(set(files) == {"task_policy.json", "task_spec.json", "training_request.json"}, "task input package differs")
    for text in config["role_roots"]:
        path = Path(text)
        own_root(str(path.parent))
        require(path.name in {"D0", "V0"}, "task role root differs")
        for subdir in ("inputs", "targets", "exclusions"):
            plain_directory(path / subdir)
    for text in config["codec_roots"]:
        plain_directory(own_root(text))
    write_files(root, files, config["files"])
    cmd = [REMOTE_PYTHON, "-I", "-B", str(bundle / "a4_remote_stage_v6.py"), config["stage"],
           "--spec", str(root / "task_spec.json"), "--spec-sha256", config["files"]["task_spec.json"],
           "--supervised-deadline", str(origin + config["timeouts"]["inner"])]
    require(time.monotonic() < origin + config["timeouts"]["inner"], "A4 inner time budget exhausted before launch")
    result["child_started_at"] = now().isoformat()
    result["child_exit"], errors = transport_once(
        cmd, payload=None, timeout=origin + config["timeouts"]["child_hard"] - time.monotonic(),
        record=root, stdout_cap=1 << 20, stderr_cap=STDERR_CAP, cwd=str(root),
        env=child_environment(root), process_group=True)
    result["child_finished_at"] = now().isoformat()
    checks, gpu_files = gpu_artifacts(root, result, config["gpu_memory_cap_mib"])
    result["artifacts"] = gpu_files
    result["details"] = {"gpu_checks_sha256": {phase: gpu_files[gpu_artifact_name(phase)]["sha256"]
                                             for phase in checks}}
    stderr = check_task_child(root, result["child_exit"], errors)
    value = json.loads(read_file(root / "stdout.bin", 1 << 20))
    if result["child_exit"] == 3:
        phase = list(checks)[-1] if checks else None
        require(phase is not None and checks[phase]["decision"] in {"INSUFFICIENT", "UNKNOWN"}
                and value == {"status": GPU_STAGE_STATUS, "phase": phase, "retry": False,
                              "observation": checks[phase]}
                and value["retry"] is False and not (root / "training").exists(), "GPU refusal or task output differs")
        result.update(status=GPU_STATUS, details=value)
        return
    require(result["child_exit"] == 0 and set(value) == GPU_SUCCESS_FIELDS and value["status"] == "COMPLETE"
            and list(checks) == list(GPU_PHASES) and all(obs["decision"] == "PASS" for obs in checks.values())
            and value["gpu_checks_sha256"] == result["details"]["gpu_checks_sha256"], "A4 task result differs")
    training_artifacts = {}
    remaining = config["limits"]["output_bytes"]
    for name in TASK_ARTIFACTS:
        item = artifact(root / "training" / name, remaining)
        training_artifacts[name] = item
        remaining -= item["size_bytes"]
    for name, field in (("checkpoint.pt", "checkpoint_sha256"), ("provenance.json", "provenance_sha256"),
                        ("completion.json", "completion_sha256")):
        require(training_artifacts[name]["sha256"] == value[field], "training artifact readback SHA differs: " + name)
    provenance = json.loads(read_file(root / "training/provenance.json", config["limits"]["output_bytes"]))
    require(provenance["gpu_checks"] == checks
            and provenance["gpu_memory_cap_mib"] == config["gpu_memory_cap_mib"],
            "training provenance GPU observations differ")
    result.update(status="TASK_COMPLETE", details=value, artifacts=training_artifacts,
                  task_stderr=encode_artifact(stderr) if stderr else None)


def allowed_task_stderr(raw):
    """Match one or two complete nested-tensor warning pairs without altering the bytes."""
    if not 0 < len(raw) <= STDERR_CAP:
        return False
    lines = (raw[:-1] if raw.endswith(b"\n") else raw).split(b"\n")
    return len(lines) in (2, 4) and all(
        NESTED_WARNING.fullmatch(lines[index]) and NESTED_SOURCE.fullmatch(lines[index + 1])
        for index in range(0, len(lines), 2)
    )


def check_task_child(root, exit_code, errors):
    path = root / "stderr.bin"
    require(not errors, "remote task stderr or bounded child failure: " + "; ".join(errors))
    if path.stat().st_size == 0:
        return b""
    raw = read_file(path, STDERR_CAP)
    if exit_code == 2:
        stderr = raw.decode("utf-8", errors="replace").strip()
        if stderr in {"training time budget exceeded", "extraction time budget exceeded before start",
                      "extraction time budget exceeded; child terminated"}:
            raise ValueError("A4 inner time budget: " + stderr)
    require(type(exit_code) is int and exit_code == 0 and allowed_task_stderr(raw),
            "remote task stderr or bounded child failure: ")
    return raw


def source_path(text, root):
    path = Path(text)
    require(path.is_absolute() and path.is_relative_to(root) and path.resolve() == path
            and path.is_file(), "finalizer source path outside its accepted role tree")
    return path


def precheck_role_sources(config, root, files):
    """Restrict all paths followed by the existing finalizer before any link."""
    role, metadata = config["role"], root / "metadata"
    ledger = json.loads(files[config["ledger_name"]])
    terminal = ledger
    for rev in range(ledger["revision"], -1, -1):
        require(ledger["revision"] == rev and ledger["role"] == role, "projected role ledger differs")
        if rev:
            name = f"ledger_{rev - 1:06d}.json"
            require(ledger["previous_ledger_path"] == str(metadata / name)
                    and ledger["previous_ledger_sha256"] == config["files"][name],
                    "projected predecessor path/SHA differs")
            ledger = json.loads(files[name])
    parent_device = root.parent.stat().st_dev
    for entry in terminal["entries"]:
        parent = entry["parent_log"]
        term = entry["attempt_history"][-1]["terminal_record"]
        name = "evidence_" + term["sha256"] + ".json"
        require(entry["state"] == "ENGINEERING_ACCEPTED" and term["kind"] == "parent_receipt"
                and term["path"] == str(metadata / name) and config["files"][name] == term["sha256"],
                "projected terminal receipt path/SHA differs")
        receipt = json.loads(files[name])
        require(receipt["role"] == role and receipt["parent_log"] == parent, "role receipt identity differs")
        source = Path(receipt["role_output_dir"])
        require(source.is_absolute() and source.is_relative_to(Path(WORK) / "runs")
                and source.name == role, "source role root is outside our own runs")
        plain_directory(source)
        for kind in ("inputs", "targets"):
            path = source_path(receipt["manifests"][kind]["path"], source)
            require(path == source / (kind + "_manifest.json"), "source manifest name differs")
        exclusion = source_path(receipt["exclusions"]["path"], source)
        require(exclusion == source / "exclusions" / (parent + ".json"), "source exclusion name differs")
        for item in [*receipt["numeric_artifacts"], receipt["exclusions"]]:
            path = source_path(item["path"], source)
            require(path.stat().st_dev == parent_device, "role sources and target are on different filesystems")


def aggregate(config, root, result, origin):
    files = package(config)
    precheck_role_sources(config, root, files)
    root.mkdir()
    metadata = root / "metadata"
    result["verified_files"] = write_files(metadata, files, config["files"])
    # -I drops the script directory. Only the verified metadata directory is
    # restored for the exact existing finalizer CLI and its pinned imports.
    boot = ("import runpy,sys;sys.path.insert(0,sys.argv[1]);"
            "sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name='__main__')")
    output = root / config["role"]
    cmd = [REMOTE_PYTHON, "-I", "-B", "-c", boot, str(metadata),
           str(metadata / "formal_extraction_finalizer_v2.py"),
           str(metadata / config["ledger_name"]), config["files"][config["ledger_name"]],
           str(metadata / "finalizer_request.json"), config["files"]["finalizer_request.json"], str(output)]
    result["child_started_at"] = now().isoformat()
    result["child_exit"], errors = transport_once(
        cmd, payload=None, timeout=min(config["limits"]["action_seconds"] + 5,
                                       origin + config["timeouts"]["child_hard"] - time.monotonic()),
        record=root, stdout_cap=1 << 20, stderr_cap=1 << 20, cwd=str(root),
        env=child_environment(root), process_group=True)
    result["child_finished_at"] = now().isoformat()
    require(not errors and (root / "stderr.bin").stat().st_size == 0 and result["child_exit"] == 0,
            "role finalizer stderr or bounded child failure: " + "; ".join(errors))
    value = json.loads(read_file(root / "stdout.bin", 1 << 20))
    require(value["role"] == config["role"] and value["output"] == str(output)
            and value["aggregation_scope"] == "FULL_ROLE_LOADER_AUTHORIZATION",
            "role finalizer stdout differs")
    for name in ROLE_ARTIFACTS:
        result["artifacts"][name] = artifact(output / name, FILE_CAP)
    for kind in ("inputs", "targets"):
        require(result["artifacts"][kind + "_manifest.json"]["sha256"] == config["expected_manifests"][kind],
                "role manifest readback SHA differs")
    require(result["artifacts"]["summary.json"]["sha256"] == value["summary_sha256"],
            "role summary readback SHA differs")
    result.update(status="ROLE_FINALIZED", details=value)


def run(config):
    result = {
        "schema": RESULT_SCHEMA, "entry": config["entry"], "action": config["action"],
        "plan_sha256": config["plan_sha256"], "remote_root": config["remote_root"],
        "server_started_at": now().isoformat(), "server_finished_at": None,
        "child_started_at": None, "child_finished_at": None, "child_exit": None,
        "status": FAILURE, "error": None, "details": None, "verified_files": {}, "artifacts": {},
        "task_stderr": None,
    }
    try:
        origin = float(os.environ["SF_A4_MONOTONIC_ORIGIN"])
        require(math.isfinite(origin) and origin <= time.monotonic()
                and config["timeouts"] == timeouts(config["limits"]), "remote timeout anchor differs")
        require((instant(config["cutoff"]) - now()).total_seconds() > config["timeouts"]["remote_hard"],
                "server authorization remaining time insufficient")
        root = own_root(config["remote_root"])
        action = config["action"]
        if action == "probe":
            status, code, details = probe(config)
            result.update(status=status, child_exit=code, details=details)
        elif action == "upload":
            result["verified_files"] = write_files(root, package(config), config["files"])
            result["status"] = "UPLOAD_VERIFIED"
        elif action == "aggregate":
            aggregate(config, root, result, origin)
        else:
            require(action == "task", "remote action differs")
            run_task(config, root, result, origin)
        require(now() < instant(config["cutoff"]), "server authorization expired")
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, lzma.LZMAError) as exc:
        evidence = {name: item for name, item in result["artifacts"].items()
                    if name in {gpu_artifact_name(phase) for phase in GPU_PHASES}}
        if result["status"] == "TASK_COMPLETE":
            # Late authorization failure still returns the authenticated observations.
            _, evidence = gpu_artifacts(root, result, config["gpu_memory_cap_mib"])
        pins = {phase: evidence[gpu_artifact_name(phase)]["sha256"] for phase in GPU_PHASES
                if gpu_artifact_name(phase) in evidence}
        result.update(status=FAILURE, error=(str(exc) or type(exc).__name__)[:4096], artifacts=evidence, task_stderr=None,
                      details={"gpu_checks_sha256": pins} if evidence else None)
    result["server_finished_at"] = now().isoformat()
    wire = canonical(result)
    if len(wire) > config["limits"]["return_bytes"]:
        result.update(status=FAILURE, error="remote return exceeds byte cap", artifacts={}, details=None, task_stderr=None,
                      verified_files={})
        wire = canonical(result)
    require(len(wire) <= config["limits"]["return_bytes"], "return envelope itself exceeds cap")
    sys.stdout.buffer.write(wire)
    if result["status"] == FAILURE:
        return 2
    return 3 if result["status"] in {BUSY, GPU_STATUS} else 0
