#!/bin/sh
set -eu
nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
date -Is
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B -S - <<'PY'
import hashlib
import json
import os
import re
import stat
from pathlib import Path

CODE = Path("/home/thsxw/cl417_exposure/mx_r2/code")
RUN = "cl417-mx-s20261007-v2"
RUNTIME = Path("/home/thsxw/cl417_exposure/mx_r2/runtime") / RUN
CONFIG_SHA = "85251a6c4e5addbcd26f26d7ec65a5b199c6ea3f617300d8a65f30ed696d358e"
PAYLOAD_SHA = "6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8"
EVO = Path("/mnt/evo/thsxw/unitraj_av2_v1/repos")
PACKAGES = {
    "metadrive": (EVO / "MetaDrive/metadrive/__init__.py", "ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524"),
    "scenarionet": (EVO / "ScenarioNet/scenarionet/__init__.py", "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228"),
}
FINDER = ("__editable___metadrive_simulator_0_4_3_finder", "__editable___scenarionet_0_0_1_finder")
SELECT = ("metadrive", "scenarionet", "unitraj", "torch", "pytorch_lightning")


def emit(item, **values):
    print(json.dumps({"item": item, **values}, sort_keys=True), flush=True)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_bound(path, cap=2**20, tail=False):
    try:
        if path != path.resolve(strict=True):
            return None, {"path": str(path), "canonical": str(path.resolve()), "reason": "noncanonical path"}
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as file:
            info = os.fstat(file.fileno())
            details = {"path": str(path), "uid": info.st_uid, "size": info.st_size}
            if not stat.S_ISREG(info.st_mode) or info.st_uid != 1000090:
                return None, {**details, "reason": "not an account-owned regular file"}
            if info.st_size > cap and not tail:
                return None, {**details, "reason": "size exceeds read bound", "bound": cap}
            offset = max(0, info.st_size - cap) if tail else 0
            file.seek(offset)
            raw = file.read(cap + 1)
            if len(raw) != info.st_size - offset or info.st_size != os.fstat(file.fileno()).st_size:
                return None, {**details, "reason": "size changed across read"}
            return raw, {**details, "offset": offset, "bytes_read": len(raw), "sha256": sha(raw)}
    except OSError as exc:
        return None, {"path": str(path), "errno": exc.errno, "reason": exc.strerror}


def current_paths():
    for name, (path, expected) in PACKAGES.items():
        raw, details = read_bound(path)
        emit("current_package_init", module=name, expected_sha=expected,
             byte_match=None if raw is None else sha(raw) == expected, **details)
    disk1 = Path("/mnt/disk1")
    try:
        info = disk1.lstat()
        emit("current_disk1", path=str(disk1), mode=stat.filemode(info.st_mode),
             canonical=str(disk1.resolve()))
    except OSError as exc:
        emit("current_disk1", path=str(disk1), errno=exc.errno, reason=exc.strerror)


def historical_config():
    bound = {
        CODE / "job" / "job_payload.json": PAYLOAD_SHA,
        CODE / "configs" / (RUN + ".json"): CONFIG_SHA,
        CODE / "entry_launcher.py": "efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884",
        CODE / "entry_env.py": "9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9",
        CODE / "train_entry.py": "a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592",
        CODE / "job_formal_local.py": "a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533",
    }
    for path, expected in bound.items():
        raw, details = read_bound(path)
        emit("historical_deployed_file", expected_sha=expected, byte_match=None if raw is None else sha(raw) == expected,
             **details)
        if raw is None or sha(raw) != CONFIG_SHA:
            continue
        fields = json.loads(raw)["fields"]
        names = ("interpreter_path", "required_process_env", "site_pth_bindings", "unitraj_root",
                 "approved_environment_exceptions", "h5_path_map")
        emit("historical_config", values={name: fields[name]["value"] for name in names})


def historical_imports():
    path = CODE / "logs" / (RUN + ".stdout")
    raw, details = read_bound(path, 262144, tail=True)
    emit("historical_stdout_tail", **details)
    if raw is None:
        return
    match = None
    for line in reversed(raw.splitlines()):
        if not line.startswith(b"{"):
            continue
        try:
            row = json.loads(line)
        except (ValueError, TypeError):
            continue
        if isinstance(row, dict) and row.get("status") == "finished" and row.get("root_id") == RUN:
            match = row
            break
    if match is None:
        emit("historical_import_record", state="missing identity-bound final row in existing bounded log tail")
        return
    run_id = match.get("run_id")
    root = match.get("run_dir")
    if not isinstance(run_id, str) or not re.fullmatch(r"[0-9a-f]{32}", run_id):
        emit("historical_import_record", state="final row has unexpected run id")
        return
    expected = RUNTIME / "runs" / run_id
    if str(expected) != root:
        emit("historical_import_record", state="final row has unexpected run directory", observed=root, expected=str(expected))
        return
    emit("historical_finished_row", root_id=RUN, run_id=run_id, run_dir=root, sha256=sha(line))
    raw, details = read_bound(expected / "run_record.json")
    if raw is None:
        emit("historical_import_record", state="unavailable", **details)
        return
    record = json.loads(raw)
    if record.get("config_file_sha256") != CONFIG_SHA or record.get("run_identity") != RUN:
        emit("historical_import_record", state="identity mismatch", **details)
        return
    imports = record["import_report"]
    modules = imports["modules"]
    pth = imports["pth_modules"]
    startup = record["startup"]
    issues = [row for row in imports["issues"] if row.get("module") in PACKAGES]
    emit("historical_import_record", state="bound", config_sha=CONFIG_SHA, **details,
         launch=record["launch_record"],
         startup={key: startup[key] for key in ("orig_argv", "flags", "pth_modules_at_first_line", "env")},
         modules={name: modules.get(name) for name in SELECT},
         finder={name: pth.get(name) for name in FINDER}, issues=issues,
         source_identity={name: record["source_sha256"].get(name) for name in (
             "unitraj/datasets/base_dataset.py", "unitraj/datasets/autobot_dataset.py")},
         environment=imports.get("environment"), sha_problems=imports["sha_problems"])


current_paths()
historical_config()
historical_imports()
PY
