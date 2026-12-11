"""Local v4 validation for the versioned bounded-K operational fix."""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[4] / "tools"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
REMOTE_PYTHON = WORK + "/env/sf_server_cu128/bin/python"
REPORT_CAP = 128 << 20
WIRE_CAP = 180 << 20
STDERR_CAP = 1 << 20
SCRIPT_CAP = 2 << 20
PACKAGE_CAP = 32 << 20
AUTH = {
    "runner_action_execution_authorized", "server_connection_authorized",
    "server_write_authorized", "real_data_read_authorized",
    "numeric_array_read_authorized",
}
FILES = (
    "k_select_common_v4.py", "k_select_gate_v4.py", "k_select_runner_v4.py",
    "k_select_remote_v4.py", "k_select_worker_v4.py",
    "k_select_input_stream_v2.py",
    "formal_k_bracket_v1.py",
)


class Refused(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise Refused(message)


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sha(path):
    return digest(Path(path).read_bytes())


def utc():
    return datetime.now(timezone.utc).isoformat()


def instant(value):
    result = datetime.fromisoformat(value)
    require(result.tzinfo is not None, "timezone absent")
    return result


def read_pin(pin, cap=2 << 20):
    require(set(pin) == {"path", "sha256"}, "pin fields differ")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink()
            and path.stat().st_size <= cap, "pin path/size differs")
    raw = path.read_bytes()
    require(len(raw) <= cap and digest(raw) == pin["sha256"],
            "pin SHA differs: " + path.name)
    return raw


def load_exact(path, expected, name):
    raw = read_pin({"path": str(path), "sha256": expected})
    import types
    module = types.ModuleType(name)
    module.__file__ = str(path)
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


def new_json(path, value):
    with open(path, "xb") as stream:
        stream.write(canon(value))


def record_path(plan):
    base = (HERE.parent / "test-evidence" / "KBS1"
            if plan["entry"].startswith("k_bracket_test_")
            else HERE.parent / "KBS1")
    return base / plan["entry"] / "ATTEMPT1"


def validate_approval(approval, plan_sha, request_sha):
    require(approval["schema"] == "skillformer_k_bracket_approval_v1"
            and approval["attempt_number"] == 1
            and approval["plan_sha256"] == plan_sha
            and approval["request_document_sha256"] == request_sha
            and approval["review_status"] == "PASS"
            and re.fullmatch("[0-9a-f]{64}",
                             approval["review_response_sha256"]),
            "approval bindings/review differ")
    require(approval["user_approval_verbatim"].strip()
            and approval["occupancy_window_id"].strip()
            and approval["occupancy_hold_user_guaranteed"] is True
            and approval["occupancy_released_user_confirmed"] is False
            and approval["vpn_connected_user_confirmed"] is True
            and approval["local_awake_user_confirmed"] is True
            and approval["K_mainline_mutex_released_user_confirmed"] is True
            and type(approval[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"])
            is int
            and approval[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]
            >= 60,
            "hold/quiet/mutex facts differ")
    evidence = load_exact(
        TOOLS / "generic_coexistence_evidence_v1.py",
        "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75",
        "kbs_evidence")
    evidence.validate_approval_fields(approval)
    require(instant(approval["expires_at"]) > datetime.now(timezone.utc),
            "approval expired")
    clock = json.loads(read_pin(approval["clock_measurement"]))
    require(clock["schema"] == "skillformer_server_clock_offset_measurement_v1"
            and clock["contract_id"] == "SF-OBS-BOUNDARY-20261026-v1"
            and type(clock["round_trip_seconds"]) in (int, float)
            and 0 <= clock["round_trip_seconds"] <= 10
            and type(clock["server_clock_offset_seconds"]) is int
            and abs(clock["server_clock_offset_seconds"]) <= 3600
            and 0 <= (datetime.now(timezone.utc)
                      - instant(clock["local_before_utc"])).total_seconds()
            <= 86400,
            "clock differs/stale")
    require(abs(instant(approval["server_expires_at"]).timestamp()
                - instant(approval["expires_at"]).timestamp()
                - clock["server_clock_offset_seconds"]) <= 1,
            "clock expiry conversion differs")


def load_plan(pin):
    plan = json.loads(read_pin(pin))
    require(plan["schema"] == "skillformer_k_bracket_plan_v1"
            and plan["status"] == "READY_FOR_SEPARATE_USER_APPROVAL"
            and re.fullmatch("k_bracket_[a-z0-9_]{1,24}", plan["entry"])
            and plan["action"] in {"upload", "read"},
            "plan identity/readiness differs")
    remote = PurePosixPath(plan["remote_root"])
    require(str(remote.parent) == WORK
            and re.fullmatch("k_bracket_[a-z0-9_]{1,40}", remote.name),
            "unique write root differs")
    require(plan["chain_sha256"] == {name: sha(HERE / name)
                                     for name in FILES},
            "chain differs")
    require(type(plan["reader_seconds"]) is int
            and 1 <= plan["reader_seconds"] <= 21600
            and plan["report_cap_bytes"] == REPORT_CAP
            and plan["wire_cap_bytes"] == WIRE_CAP,
            "budget differs")
    spec = json.loads(read_pin(plan["reader_spec"], 8 << 20))
    require(spec["schema"] == "skillformer_k_select_action_v1"
            and spec["job"] == "K_SELECT"
            and spec["mode"] == ("SYNTHETIC_LOCAL_ONLY"
                                 if plan["entry"].startswith("k_bracket_test_")
                                 else "PRODUCTION")
            and spec["max_seconds"] == plan["reader_seconds"]
            and spec["max_output_bytes"] == REPORT_CAP,
            "worker identity/budget differs")
    require(spec["read_roles"] == ["D0", "A"]
            and spec["A_future_read"] is False
            and spec["B_access"] is False,
            "worker roles differ")
    expected = json.loads(read_pin(plan["dependency_lock"]))
    require(plan["uploads"]["spec.json"] == plan["reader_spec"],
            "spec upload binding differs")
    require(set(plan["uploads"]) == set(expected) | {"spec.json"},
            "upload closure differs")
    total = 0
    for name, item in plan["uploads"].items():
        require(re.fullmatch("[A-Za-z0-9_.-]+", name)
                and name not in {".", ".."}, "upload basename differs")
        raw = read_pin(item, 8 << 20)
        total += len(raw)
        if name != "spec.json":
            require(item["sha256"] == expected[name],
                    "upload dependency SHA differs")
    require(total <= PACKAGE_CAP
            and "k_select_worker_v4.py" in expected
            and "formal_k_bracket_v1.py" in expected,
            "upload package cap/worker/bracket differs")
    require(expected["k_select_worker_v4.py"] == sha(HERE / "k_select_worker_v4.py")
            and expected["formal_k_bracket_v1.py"] ==
            sha(HERE / "formal_k_bracket_v1.py")
            and expected["k_select_input_stream_v2.py"] ==
            sha(HERE / "k_select_input_stream_v2.py")
            and spec["module_sha256"] == {
                name: value["sha256"]
                for name, value in plan["uploads"].items()
                if name.endswith(".py")
            },
            "uploaded worker/bracket/module closure differs")
    return plan, spec
