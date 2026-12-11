"""Verify that retry2 changes only the reviewed read2 action identity/root and derived pins."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BASE = ROOT / "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3"
OLD = BASE / "POST_20261105_READ2_CATALOG_FINAL_V3/READ2_FULL_BUNDLE_CANDIDATE_V3_ATTEMPT2"
NEW = Path(__file__).resolve().parent / "READ2_FULL_BUNDLE_RETRY2"
COMMON = BASE / "POST_20261103_K_READ2_EXEC_PREP_V1"
POLICY = ROOT / "aris-handoff/config/execution_policy.json"
OLD_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read2_20261105_full_v2"
NEW_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read2_20261105_full_v2_retry2"
PINS = {
    OLD / "upload_plan.json": "aa317124077f87ca9d4ac9d1277ba557ee0783170e8b067ea50dd945c7729ecb",
    OLD / "read_plan.json": "1e5830debb4c22eeecaaf8de37d3851b2ffa362ea3d8df0923808ae99e3f5082",
    OLD / "worker_spec.json": "d81c97e311d600d194ac31627a0c621e7168c6e177d43ac92a0f6e9ec2007620",
    NEW / "upload_plan.json": "420585afe839d31d891f7cc8dc9bb7a9caa74a77a68c45d23ae45e90c337ef68",
    NEW / "read_plan.json": "87287a8177431394988ec85d727d2169b6fe966b879be214f36d8e0cc68bd68b",
    NEW / "worker_spec.json": "6537e2f9fbc38e0b48541328f968ff0db42a18de9d0bba3fe48dbda8eacedcb0",
    POLICY: "55e6644a4fe5bda18a18478b3fb87f7739ec38189ca0335c24500b36e8f52058",
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def need(test, message):
    if not test:
        raise ValueError(message)


def replace_strings(value, substitutions):
    if isinstance(value, dict):
        return {key: replace_strings(item, substitutions) for key, item in value.items()}
    if isinstance(value, list):
        return [replace_strings(item, substitutions) for item in value]
    if isinstance(value, str):
        for before, after in substitutions:
            value = value.replace(before, after)
    return value


def main():
    for path, expected in PINS.items():
        need(path.is_file() and not path.is_symlink(), "missing or symlinked input: " + str(path))
        need(sha(path) == expected, "SHA differs: " + str(path))
    old_spec = json.loads((OLD / "worker_spec.json").read_bytes())
    new_spec = json.loads((NEW / "worker_spec.json").read_bytes())
    need(new_spec == replace_strings(old_spec, [(OLD_ROOT, NEW_ROOT)]), "worker spec differs beyond remote root")
    old_spec_path = str((OLD / "worker_spec.json").resolve())
    new_spec_path = str((NEW / "worker_spec.json").resolve())
    substitutions = [
        (OLD_ROOT, NEW_ROOT),
        (old_spec_path, new_spec_path),
        (PINS[OLD / "worker_spec.json"], PINS[NEW / "worker_spec.json"]),
        ("k_read2_fv2u", "k_read2_fv2bu"),
        ("k_read2_fv2r", "k_read2_fv2br"),
    ]
    for name in ("upload_plan.json", "read_plan.json"):
        old = json.loads((OLD / name).read_bytes())
        new = json.loads((NEW / name).read_bytes())
        need(new == replace_strings(old, substitutions), name + " differs beyond identity/root/derived worker pin")
    sys.path.insert(0, str(COMMON))
    import k_read2_common_v1 as common
    for name in ("upload_plan.json", "read_plan.json"):
        path = NEW / name
        common.load_plan({"path": str(path), "sha256": sha(path)})
    policy = json.loads(POLICY.read_bytes())
    old_entry = policy.get("k_read2_fv2u")
    need(old_entry and old_entry.get("status") == "FAILED_NO_RETRY" and old_entry.get("attempts_started") == 1,
         "old failed attempt is not preserved")
    need(old_entry.get("execution_forbidden") is True, "old entry is not locked")
    need("k_read2_fv2bu" not in policy and "k_read2_fv2br" not in policy, "retry entries already exist")
    bounds = json.loads((NEW / "PAYLOAD_BOUNDS.json").read_bytes())
    need(bounds["payload_upper_bytes"] <= bounds["payload_cap_bytes"], "payload exceeds fixed cap")
    result = {
        "schema": "skillformer_read2_retry_bundle_verification_v1",
        "status": "PASS_LOCAL_ONLY_NOT_AUTHORIZED",
        "old_attempt_preserved": True,
        "old_status": "FAILED_NO_RETRY",
        "new_entries_absent_from_policy": True,
        "new_upload_entry": "k_read2_fv2bu",
        "new_read_entry": "k_read2_fv2br",
        "new_remote_root": NEW_ROOT,
        "worker_spec_change": "remote_root_only",
        "plan_changes": ["entry", "upload_entry", "remote_root", "worker_spec_local_path", "worker_spec_sha256", "receipt_remote_paths"],
        "payload_upper_bytes": bounds["payload_upper_bytes"],
        "payload_cap_bytes": bounds["payload_cap_bytes"],
        "server_connection_performed": False,
        "policy_modified": False,
    }
    out = Path(__file__).resolve().parent / "RETRY_BUNDLE_VERIFICATION_V1.json"
    out.write_bytes((json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8"))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
