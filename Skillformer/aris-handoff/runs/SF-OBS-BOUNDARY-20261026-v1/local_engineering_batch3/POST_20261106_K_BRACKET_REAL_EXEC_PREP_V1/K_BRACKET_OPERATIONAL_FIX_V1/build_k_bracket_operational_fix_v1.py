"""Build the versioned K operational-fix upload/read bundle locally."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath


HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
V1 = PARENT / "FINALIZED_REAL_BUNDLE_V1"
OUT = HERE / "FINALIZED_OPERATIONAL_FIX_V3"
AUTH_TEXT = PARENT / "K_BRACKET_READER_FAILURE_READBACK_V1" / \
    "USER_CONTINUOUS_AUTHORIZATION_VERBATIM_V1.txt"
OLD_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106"
NEW_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v2_20261106"
UPLOAD_ENTRY = "k_bracket_real_v2_upload"
READ_ENTRY = "k_bracket_real_v2_read"
REPORT_CAP = 128 << 20
WIRE_CAP = 180 << 20
PACKAGE_CAP = 32 << 20
CHAIN = (
    "k_select_common_v4.py", "k_select_gate_v4.py", "k_select_runner_v4.py",
    "k_select_remote_v4.py", "k_select_worker_v4.py",
    "k_select_input_stream_v2.py", "formal_k_bracket_v1.py",
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def raw(path, cap=256 << 20):
    path = Path(path)
    require(path.is_absolute() and path.is_file() and not path.is_symlink(),
            "missing/non-absolute/symlink: " + str(path))
    require(path.stat().st_size <= cap, "file cap exceeded: " + str(path))
    value = path.read_bytes()
    require(len(value) <= cap, "read cap exceeded: " + str(path))
    return value


def sha(path):
    return hashlib.sha256(raw(Path(path).resolve())).hexdigest()


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode()


def write_new(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as stream:
        stream.write(value)


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path)}


def remote_pin(name, file_sha):
    return {"path": str(PurePosixPath(NEW_ROOT) / name), "sha256": file_sha}


def replace_root(value):
    if isinstance(value, str):
        return value.replace(OLD_ROOT, NEW_ROOT)
    if isinstance(value, list):
        return [replace_root(item) for item in value]
    if isinstance(value, dict):
        return {key: replace_root(item) for key, item in value.items()}
    return value


def main():
    require(not OUT.exists(), "operational-fix output already exists")
    v1_upload = json.loads(raw((V1 / "upload_plan.json").resolve(), 2 << 20))
    old_uploads = v1_upload["uploads"]
    request_v1_path = Path(old_uploads["K_control_request_v1.json"]["path"])
    policy_v1_path = Path(old_uploads["K_control_policy_authorized.json"]["path"])
    request = replace_root(json.loads(raw(request_v1_path, 1 << 20)))
    policy = json.loads(raw(policy_v1_path, 1 << 20))

    boundary_v7 = HERE / "formal_k_boundary_v7.py"
    worker_v4 = HERE / "k_select_worker_v4.py"
    boundary_v7_sha = sha(boundary_v7)
    worker_v4_sha = sha(worker_v4)
    k_files = {
        "formal_k_boundary_v7.py": boundary_v7_sha,
        "formal_k_boundary_v6.py": request["K_code_sha256"]["formal_k_boundary_v6.py"],
        "formal_k_filter_bridge_v4.py": request["K_code_sha256"]["formal_k_filter_bridge_v4.py"],
        "formal_k_run_v6.py": request["K_code_sha256"]["formal_k_run_v6.py"],
    }
    request["K_code_sha256"] = k_files
    request["attempt_id"] = "k_bracket_real_v2_20261106_attempt1"
    request["output_dir"] = NEW_ROOT + "/candidate"

    OUT.mkdir(parents=True)
    request_path = OUT / "K_control_request_v2.json"
    write_new(request_path, canon(request))
    auth = policy["input_only_K"]
    auth["request_sha256"] = sha(request_path)
    auth["K_tool_sha256"] = k_files
    auth["operational_fix_authorization_sha256"] = sha(AUTH_TEXT)
    policy["status"] = "USER_AUTHORIZED_FOR_VERSIONED_OPERATIONAL_FIX_NOT_K_FREEZE"
    policy["user_approval_verbatim_sha256"] = sha(AUTH_TEXT)
    policy_path = OUT / "K_control_policy_authorized_v2.json"
    write_new(policy_path, canon(policy))

    excluded = {
        "K_control_policy_authorized.json", "K_control_request_v1.json",
        "spec.json", "k_select_worker_v3.py", "k_select_input_stream_v1.py",
    }
    uploads = {
        name: {"path": str(Path(item["path"]).resolve()),
               "sha256": item["sha256"]}
        for name, item in old_uploads.items() if name not in excluded
    }
    uploads.update({
        "formal_k_boundary_v7.py": pin(boundary_v7),
        "k_select_worker_v4.py": pin(worker_v4),
        "k_select_input_stream_v2.py": pin(HERE / "k_select_input_stream_v2.py"),
        "K_control_request_v2.json": pin(request_path),
        "K_control_policy_authorized_v2.json": pin(policy_path),
    })
    controls = replace_root(json.loads(raw((V1 / "spec.json").resolve()))["controls"])
    controls["request"] = remote_pin("K_control_request_v2.json", sha(request_path))
    controls["policy"] = remote_pin("K_control_policy_authorized_v2.json", sha(policy_path))
    old_spec = json.loads(raw((V1 / "spec.json").resolve()))
    spec = replace_root(old_spec)
    spec["controls"] = controls
    spec["output_dir"] = NEW_ROOT + "/candidate"
    spec["module_sha256"] = {
        name: item["sha256"] for name, item in uploads.items()
        if name.endswith(".py")
    }
    spec_path = OUT / "spec.json"
    write_new(spec_path, canon(spec))
    uploads["spec.json"] = pin(spec_path)

    lock = {name: item["sha256"] for name, item in uploads.items()
            if name != "spec.json"}
    lock_path = OUT / "dependency_lock.json"
    write_new(lock_path, canon(lock))
    chain_sha = {name: sha(HERE / name) for name in CHAIN}
    require(chain_sha["k_select_worker_v4.py"] == worker_v4_sha,
            "worker chain/upload differs")

    def make_plan(entry, action):
        value = {
            "schema": "skillformer_k_bracket_plan_v1",
            "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "entry": entry,
            "action": action,
            "remote_root": NEW_ROOT,
            "chain_sha256": chain_sha,
            "reader_seconds": v1_upload["reader_seconds"],
            "report_cap_bytes": REPORT_CAP,
            "wire_cap_bytes": WIRE_CAP,
            "reader_spec": pin(spec_path),
            "dependency_lock": pin(lock_path),
            "uploads": uploads,
        }
        if action == "read":
            value["upload_entry"] = UPLOAD_ENTRY
        return value

    upload_plan = OUT / "upload_plan.json"
    read_plan = OUT / "read_plan.json"
    write_new(upload_plan, canon(make_plan(UPLOAD_ENTRY, "upload")))
    write_new(read_plan, canon(make_plan(READ_ENTRY, "read")))
    total = sum(Path(item["path"]).stat().st_size for item in uploads.values())
    require(total <= PACKAGE_CAP, "upload package exceeds 32 MiB")
    require(all(Path(item["path"]).stat().st_size <= 8 << 20
                for item in uploads.values()), "upload item exceeds 8 MiB")

    request_doc = OUT / "K_BRACKET_OPERATIONAL_FIX_EXECUTION_REQUEST_V1.md"
    text = f"""# K bounded-bracket operational-fix execution request (UNAPPROVED)\n\nStatus: LOCAL VERSIONED FIX; FRESH CLAUDE OPUS 5.5 PASS REQUIRED BEFORE EACH SERVER ACTION.\n\n- Root cause: the shared extraction-era role validator expects `role_freeze.sha256`, while the authorized input-only K policy binds the identical SHA at `input_only_K.control_sha256.freeze`.\n- Fix: `formal_k_boundary_v7.py` creates a validation-only projection from that authenticated K field and runs the unchanged shared role validator. `k_select_worker_v4.py` reuses the roles returned by the corrected K gate.\n- No role, K rule, threshold, data scope, contract, or preregistration field changes.\n- Remote root: `{NEW_ROOT}` (must not already exist).\n- Roles remain D0/A inputs only; no B, targets, DB, map, exclusions, GPU, A4, or training.\n- Upload and read are separate one-shot actions; no retry, cleanup, reconnect, or threshold relaxation.\n- Upload plan SHA-256: `{sha(upload_plan)}`\n- Read plan SHA-256: `{sha(read_plan)}`\n- Spec SHA-256: `{sha(spec_path)}`\n- Control policy v2 SHA-256: `{sha(policy_path)}`\n- Control request v2 SHA-256: `{sha(request_path)}`\n- Standing authorization SHA-256: `{sha(AUTH_TEXT)}`\n\nExact runner commands use `k_select_runner_v4.py` and are authorized only after fresh Opus PASS is bound in the approval JSON.\n"""
    write_new(request_doc, text.encode("utf-8"))
    common = {
        "schema": "skillformer_k_bracket_approval_v1",
        "attempt_number": 1,
        "request_document_sha256": sha(request_doc),
        "review_status": "PASS_REQUIRED",
        "review_response_sha256": "BIND_AFTER_FRESH_OPUS_PASS",
        "clock_measurement": json.loads(raw(V1 / "read_approval_template.json"))["clock_measurement"],
        "expires_at": "BIND_AT_EXECUTION",
        "server_expires_at": "DERIVE_FROM_CLOCK",
        "other_mainline_server_action_running_user_confirmed": False,
        "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 410,
        "occupancy_window_id": "read2-final-20261105-hold",
        "user_approval_verbatim": raw(AUTH_TEXT, 1 << 20).decode("utf-8"),
    }
    for action, plan_path in (("upload", upload_plan), ("read", read_plan)):
        approval = dict(common, action=action, plan_sha256=sha(plan_path))
        write_new(OUT / f"{action}_approval_template.json", canon(approval))
    summary = {
        "schema": "skillformer_k_bracket_operational_fix_summary_v1",
        "status": "LOCAL_FIX_READY_PENDING_FRESH_OPUS_REVIEW",
        "root_cause": "K_POLICY_SCHEMA_NOT_ADAPTED_TO_SHARED_ROLE_VALIDATOR",
        "remote_root": NEW_ROOT,
        "upload_plan": pin(upload_plan),
        "read_plan": pin(read_plan),
        "request_document": pin(request_doc),
        "spec": pin(spec_path),
        "authorized_policy_v2": pin(policy_path),
        "control_request_v2": pin(request_path),
        "upload_file_count": len(uploads),
        "upload_bytes": total,
        "K_computed": False,
        "K_frozen": False,
        "server_connected": False,
        "real_policy_modified": False,
    }
    write_new(OUT / "SUMMARY.json", canon(summary))
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()

