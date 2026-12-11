"""Shared local validation for the one-shot K metadata execution chain."""
import hashlib
import importlib.util
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
READERS = HERE.parent / "POST_20261102_K_READ_TOOLS_V1"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
DB_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted"
REMOTE_PYTHON = WORK + "/env/sf_server_cu128/bin/python"
READER_SHA = "4b322da992e6f45cc8558a5c227660decdf030f9ff841258d837773f8096c7dd"
T8 = HERE.parent / "POST_20261102_T8_COEXISTENCE" / "T8_COEXISTENCE_DECISION_V1.json"
T8_SHA = "7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67"
REPORT_CAP = 128 << 20
WIRE_CAP = 180 << 20
STDERR_CAP = 1 << 20
SCRIPT_CAP = 2 << 20
RECORDS = HERE.parent / "KR1"
AUTH = {"runner_action_execution_authorized", "server_connection_authorized",
        "server_write_authorized", "real_data_read_authorized"}
FILES = ("k_read1_common_v4.py", "k_read1_gate_v4.py", "k_read1_runner_v4.py",
         "k_read1_remote_v1.py", "verify_read1_d2_certificate_v2.py")


class Refused(ValueError):
    pass


def require(test, message):
    if not test:
        raise Refused(message)


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sha(path):
    return digest(Path(path).read_bytes())


def utc():
    return datetime.now(timezone.utc).isoformat()


def instant(text):
    value = datetime.fromisoformat(text)
    require(value.tzinfo is not None, "timestamp lacks timezone")
    return value


def read_pin(pin, cap=2 << 20):
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"}, "pin fields differ")
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(), "pin path differs")
    require(path.stat().st_size <= cap, "pin exceeds size cap")
    raw = path.read_bytes()
    require(digest(raw) == pin["sha256"], "pin SHA differs: " + path.name)
    return raw


def load_exact(path, expected, name):
    read_pin({"path": str(path), "sha256": expected})
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def evidence():
    return load_exact(TOOLS / "generic_coexistence_evidence_v1.py",
                      "c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75", "kr1_evidence")


def validate_approval(a, plan_sha, request_sha):
    require(a["schema"] == "skillformer_k_read1_approval_v1"
            and a["attempt_number"] == 1 and a["plan_sha256"] == plan_sha
            and a["request_document_sha256"] == request_sha
            and a["review_status"] == "PASS"
            and re.fullmatch(r"[0-9a-f]{64}", a["review_response_sha256"]), "approval binding/review differs")
    require(a["user_approval_verbatim"].strip() and a["occupancy_window_id"].strip()
            and a["occupancy_hold_user_guaranteed"] is True
            and a["occupancy_released_user_confirmed"] is False
            and a["vpn_connected_user_confirmed"] is True
            and a["local_awake_user_confirmed"] is True, "approval hold/VPN/awake facts differ")
    require(type(a["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]) is int
            and a["other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] >= 60,
            "quiet window shorter than 60 minutes")
    evidence().validate_approval_fields(a)
    if a["other_mainline_server_action_running_user_confirmed"] is True:
        require(Path(a["coexistence_decision_path"]).resolve() == T8.resolve()
                and a["coexistence_decision_sha256"] == T8_SHA, "fixed T8 decision differs")
    require(instant(a["expires_at"]) > datetime.now(timezone.utc), "approval expired")
    clock = json.loads(read_pin(a["clock_measurement"]))
    require(clock["schema"] == "skillformer_server_clock_offset_measurement_v1"
            and clock["contract_id"] == "SF-OBS-BOUNDARY-20261026-v1"
            and type(clock["round_trip_seconds"]) in (int, float)
            and 0 <= clock["round_trip_seconds"] <= 10, "clock schema/roundtrip differs")
    offset = clock["server_clock_offset_seconds"]
    require(type(offset) in (int, float) and abs(offset) <= 3600,
            "clock offset differs")
    measured = instant(clock["local_before_utc"])
    require(0 <= (datetime.now(timezone.utc)-measured).total_seconds() <= 86400,
            "clock measurement is future or older than 24 hours")
    require(abs(instant(a["server_expires_at"]).timestamp()
                - instant(a["expires_at"]).timestamp() - offset) <= 1,
            "server/local expiry conversion differs")


def load_plan(pin, concrete=True):
    p = json.loads(read_pin(pin))
    require(p["schema"] == "skillformer_k_read1_plan_v1"
            and re.fullmatch(r"k_read1_[a-z0-9_]{1,20}", p["entry"])
            and p["action"] in {"upload", "read"}, "plan identity differs")
    root = PurePosixPath(p["remote_root"])
    require(str(root.parent) == WORK
            and re.fullmatch(r"k_read1_[a-z0-9_]{1,50}", root.name), "remote unique root differs")
    require(p["chain_sha256"] == {n: sha(HERE / n) for n in FILES}, "execution chain bytes differ")
    require(p["report_cap_bytes"] == REPORT_CAP and p["wire_cap_bytes"] == WIRE_CAP,
            "transfer caps differ")
    read_pin(p["timeline_certificate"], 8 << 20)
    if concrete:
        require(type(p["reader_seconds"]) is int and 1 <= p["reader_seconds"] <= 21600,
                "reader time limit is not concrete")
    spec_raw = read_pin(p["reader_spec"])
    spec = json.loads(spec_raw)
    require(spec_raw == canon(spec).rstrip(b"\n"), "reader spec must use real canonical no-LF format")
    require(spec["schema"] == "skillformer_k_db_metadata_read_action_v2"
            and spec["production_tools_dir"] == str(root)
            and set(spec["roles"]) <= {"D0", "V0", "A"}
            and set(spec["d2_roles"]) <= {"D0", "V0"}, "reader scope differs")
    reader = load_exact(READERS / "formal_k_db_metadata_read_v2.py", READER_SHA, "kr1_reader")
    if concrete:
        reader.checked_limits(spec["limits"])
        require(spec["limits"]["max_seconds"] == p["reader_seconds"]
                and spec["limits"]["max_output_bytes"] <= REPORT_CAP, "reader budget differs")
    require(spec["production_tool_sha256"] == reader.PINNED_PRODUCTION_SHA256, "production pins differ")
    keys = {(x["role"], x["parent_log"]) for x in spec["parents"]}
    require(len(keys) == len(spec["parents"]) and keys and all(k[0] in {"D0", "V0", "A"} for k in keys),
            "parent scope differs")
    require(all((x["role"], x["parent_log"]) in keys for x in spec["db_files"]), "DB role differs")
    for row in spec["db_files"]:
        path = PurePosixPath(row["path"])
        require(path.is_relative_to(PurePosixPath(DB_ROOT)) and ".." not in path.parts
                and path.suffix == ".db", "DB path outside extracted root")
    expected = {"formal_k_db_metadata_read_v2.py": READER_SHA,
                **reader.PINNED_PRODUCTION_SHA256, "spec.json": p["reader_spec"]["sha256"]}
    require(set(p["uploads"]) == set(expected), "upload allowlist differs")
    for name, item in p["uploads"].items():
        require(item["sha256"] == expected[name], "upload pin differs")
        read_pin(item)
    require(len(p["uploads"]) == 10, "exactly 10 upload files required")
    return p, spec


def new_json(path, value):
    with open(path, "xb") as f:
        f.write(canon(value))


def record_path(plan):
    root = HERE.parent / "test-evidence" / "KR1" if plan["entry"].startswith("k_read1_test_") else RECORDS
    return root / plan["entry"] / "ATTEMPT1"
