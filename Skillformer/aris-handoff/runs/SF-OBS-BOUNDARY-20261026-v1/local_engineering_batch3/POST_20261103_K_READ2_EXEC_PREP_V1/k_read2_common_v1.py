"""Shared validation for one-shot read2 identity/exclusion actions."""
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
RECORDS = HERE.parent / "KR2"
AUTH = {"runner_action_execution_authorized", "server_connection_authorized",
        "server_write_authorized", "real_data_read_authorized", "numeric_array_read_authorized", "exclusion_file_read_authorized"}
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
FILES = ("k_read2_common_v1.py", "k_read2_gate_v1.py", "k_read2_runner_v1.py",
         "k_read2_remote_v1.py", "formal_read2_worker_v1.py", "formal_exclusion_reason_counts_v3.py",
         "formal_d1_identity_exclusion_adapter_v2.py", "read2_local_pipeline_v1.py")
PACKAGE_CAP = 32 << 20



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
    require(a["schema"] == "skillformer_k_read2_approval_v1"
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
    require(a["all_D0_including_historical_first_and_all_V0_accepted_and_all_currently_accepted_A_enumerated_user_confirmed"] is True
            and a["K_mainline_mutex_released_user_confirmed"] is True, "read2 completion/mutex facts missing")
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




def new_json(path, value):
    with open(path, "xb") as f:
        f.write(canon(value))


def record_path(plan):
    root = HERE.parent / "test-evidence" / "KR2" if plan["entry"].startswith("k_read2_test_") else RECORDS
    return root / plan["entry"] / "ATTEMPT1"


def load_plan(pin, concrete=True):
    p=json.loads(read_pin(pin));require(p["schema"]=="skillformer_k_read2_plan_v1"
        and re.fullmatch(r"k_read2_[a-z0-9_]{1,20}",p["entry"]) and p["action"] in {"upload","read"},"read2 plan identity differs")
    root=PurePosixPath(p["remote_root"])
    require(str(root.parent)==WORK and re.fullmatch(r"k_read2_[a-z0-9_]{1,50}",root.name),"read2 unique root differs")
    require(p["chain_sha256"]=={n:sha(HERE/n) for n in FILES},"read2 chain bytes differ")
    require(p["report_cap_bytes"]==REPORT_CAP and p["wire_cap_bytes"]==WIRE_CAP
        and type(p["reader_seconds"]) is int and 1<=p["reader_seconds"]<=21600,"read2 budget/caps differ")
    raw=read_pin(p["reader_spec"]);spec=json.loads(raw)
    require(raw==canon(spec).rstrip(b"\n") and spec["max_seconds"]==p["reader_seconds"]
        and spec["schema"]=="skillformer_read2_worker_action_v1" and spec["contract_id"]==CONTRACT,"worker spec differs")
    require(spec["mode"]==("SYNTHETIC_LOCAL_ONLY" if p["entry"].startswith("k_read2_test_") else "PRODUCTION"),"production/test mode differs")
    require(spec["module_sha256"]=={n:sha(HERE/n) for n in ("formal_d1_identity_exclusion_adapter_v2.py","formal_exclusion_reason_counts_v3.py")},"worker module pins differ")
    parents=spec["parents"];keys={(r["role"],r["parent_log"]) for r in parents}
    require(0<len(keys)==len(parents)<=512 and all(r["role"] in {"A","D0","V0"} for r in parents),"read2 parent scope differs")
    snapshot=p["A_acceptance_snapshot"]
    require(isinstance(snapshot,dict) and set(snapshot)=={"schema","parents","as_of_utc","source_description"}
        and snapshot["schema"]=="skillformer_read2_A_acceptance_snapshot_v1"
        and isinstance(snapshot["source_description"],str) and snapshot["source_description"].strip()
        and instant(snapshot["as_of_utc"])<=datetime.now(timezone.utc),"A acceptance snapshot provenance differs")
    states=snapshot["parents"]
    require(isinstance(states,list) and states==sorted(states,key=lambda r:r["parent_log"])
        and len({r["parent_log"] for r in states})==len(states)
        and all(set(r)=={"parent_log","status"} and r["status"] in {"ENGINEERING_ACCEPTED","NOT_YET_ACCEPTED"} for r in states),
        "A acceptance snapshot status differs or unresolved")
    accepted_A={("A",r["parent_log"]) for r in states if r["status"]=="ENGINEERING_ACCEPTED"}
    require({key for key in keys if key[0]=="A"}==accepted_A,"count scope must include all and only currently accepted A")
    if spec["mode"]=="PRODUCTION":
        fp=HERE.parent/"POST_20261102_K_READ1_EXEC_PREP_V1/FULL_V2/full_v2_spec.json"
        require(sha(fp)=="4ac7aea344a386de37d7df8e1b1a51c960b79b4944f94e7daa271e54d58dffe2","frozen scope source differs")
        frozen=json.loads(fp.read_bytes())["parents"]
        require({key for key in keys if key[0] in {"D0","V0"}}=={(r["role"],r["parent_log"]) for r in frozen if r["role"] in {"D0","V0"}},
            "complete D0/V0 frozen scope including historical first required")
        require({r["parent_log"] for r in states}=={r["parent_log"] for r in frozen if r["role"]=="A"},
            "A snapshot must describe all 45 frozen A parents; do not infer missing status")
    expected={"spec.json":p["reader_spec"]["sha256"],**{n:sha(HERE/n) for n in ("formal_read2_worker_v1.py","formal_d1_identity_exclusion_adapter_v2.py","formal_exclusion_reason_counts_v3.py")}}
    receipts=spec["count_action"]["receipts"]
    require({(r["role"],r["parent_log"]) for r in receipts}==keys and len(receipts)==len(keys),"read2 accepted receipt scope incomplete")
    for r in receipts:
        name=PurePosixPath(r["path"]).name
        require(PurePosixPath(r["path"]).parent==root and re.fullmatch(r"receipt_[A-Za-z0-9_.-]+[.]json",name),"uploaded receipt path differs")
        require(name not in expected,"duplicate upload receipt")
        expected[name]=r["sha256"]
    require(set(p["uploads"])==set(expected),"read2 upload allowlist differs")
    total=0
    for name,up in p["uploads"].items():
        require(up["sha256"]==expected[name],"upload file SHA differs")
        data=read_pin(up,4<<20);total+=len(data)
        if name.startswith("receipt_"):
            rec=json.loads(data);require(data==canon(rec) and rec["status"]=="ENGINEERING_ACCEPTED"
                and rec["contract_id"]==CONTRACT and (rec["role"],rec["parent_log"]) in keys,"unaccepted receipt")
    require(total<=PACKAGE_CAP,"unpacked upload package exceeds cap")
    require(spec["d1_action"]["parents"]==[r for r in parents if r["role"] in {"D0","V0"}]
        and spec["count_action"]["parents"]==parents,"D1/count scopes differ")
    deps=json.loads(read_pin(p["pipeline_dependencies"]))
    for item in deps.values():read_pin(item,2<<20)
    for item in p["local_inputs"].values():read_pin(item,REPORT_CAP)
    return p,spec
