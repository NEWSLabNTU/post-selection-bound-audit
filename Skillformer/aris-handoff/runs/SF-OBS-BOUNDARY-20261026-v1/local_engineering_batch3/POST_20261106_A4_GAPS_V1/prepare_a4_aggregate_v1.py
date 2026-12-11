"""Prepare metadata-only D0/V0 finalizer drafts and portable ledger snapshots."""
from __future__ import annotations

import argparse
import base64
import json
import lzma
import sys
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v1 as c
from a4_action_wire_v1 import PACKAGE_CAP, SCRIPT_CAP, WORK, canonical, digest, instant, new_file, require

sys.path.insert(0, str(c.TOOLS))
from formal_extraction_finalizer_v2 import manifest_bytes
from formal_extraction_ledger_v2 import validate_ledger, validate_ledger_chain

BATCH = HERE.parent
READINESS = BATCH / "POST_20261106_A4_CODEC1_READINESS_V1/DRAFT_V1"
SOURCE_INDEX_SHA = "b37c581717557d8a9d8c70514cb23cc5908fd5875aaa42948dbdd520e0b7129e"
OLD_POLICY_SHA = "410f388609a6557993f320acbb0a1ecc6db1908c42f404f2e9e238bc8c72cf7e"


def source(path, expected):
    return c.read_pin({"path": str(path), "sha256": expected})


def save(path, raw):
    new_file(path, raw)
    return {"path": str(path), "sha256": digest(raw)}


def allocate_block(size, block=4096):
    return (size + block - 1) // block * block


def ledger_projection(ledger_path, expected, role, metadata):
    """Keep both original and projected digest chains, and every evidence byte."""
    terminal = validate_ledger_chain(str(ledger_path), expected)
    count = terminal["revision"]
    original, previous = {}, expected
    for rev in range(count, -1, -1):
        name = f"ledger_revision_{rev:06d}.json"
        path = ledger_path.parent / name
        raw = source(path, previous)
        ledger = json.loads(raw)
        require(canonical(ledger) == raw and ledger["revision"] == rev and ledger["role"] == role,
                "ledger revision identity differs")
        if rev:
            require(Path(ledger["previous_ledger_path"]) == ledger_path.parent / f"ledger_revision_{rev - 1:06d}.json",
                    "original predecessor not in the frozen role ledger directory")
        original[rev] = (path, previous, ledger)
        previous = ledger["previous_ledger_sha256"]
    require(all(item["state"] == "ENGINEERING_ACCEPTED" for item in terminal["entries"]),
            "role is not fully engineering-accepted")
    files, trace, evidence_index = {}, [], {}
    prev_name, prev_sha = None, None
    for rev in range(count + 1):
        path, original_sha, ledger = original[rev]
        name = f"ledger_{rev:06d}.json"
        ledger["previous_ledger_path"] = None if prev_name is None else metadata + "/" + prev_name
        ledger["previous_ledger_sha256"] = prev_sha
        for entry in ledger["entries"]:
            attempts = list(entry["attempt_history"])
            if entry["active_attempt"] is not None:
                attempts.append(entry["active_attempt"])
            for attempt in attempts:
                for key in ("terminal_record", "retry_approval"):
                    pin = attempt[key]
                    if pin is None:
                        continue
                    local = Path(pin["path"])
                    require(local.is_absolute() and local.is_relative_to(BATCH) and local.suffix == ".json",
                            "ledger evidence path is outside the project metadata")
                    name_for_pin = "evidence_" + pin["sha256"] + ".json"
                    if name_for_pin not in files:
                        files[name_for_pin] = source(local, pin["sha256"])
                    evidence_index[pin["path"]] = {"projected_name": name_for_pin, "sha256": pin["sha256"]}
                    pin["path"] = metadata + "/" + name_for_pin
        data = canonical(ledger)
        files[name] = data
        trace.append({"original_path": str(path), "original_sha256": original_sha,
                      "projected_name": name, "projected_sha256": digest(data)})
        prev_name, prev_sha = name, trace[-1]["projected_sha256"]
    return terminal, files, trace, evidence_index


def verify_sources(role, ledger, files, source_role):
    names = [item["parent_log"] for item in ledger["entries"]]
    require(names == [item["parent_log"] for item in source_role["sources"]], "receipt parent coverage differs")
    records = 0
    numeric_bytes = 0
    for entry, stored in zip(ledger["entries"], source_role["sources"]):
        term = entry["attempt_history"][-1]["terminal_record"]
        require(term["kind"] == "parent_receipt" and term["sha256"] == stored["receipt"]["sha256"],
                "terminal receipt does not match the reviewed source index")
        receipt = json.loads(files["evidence_" + term["sha256"] + ".json"])
        require(receipt["role"] == role and receipt["parent_log"] == stored["parent_log"]
                and receipt["records"] == stored["records"] and receipt["manifests"] == stored["source_manifests"],
                "terminal receipt role/parent/manifests differ")
        path = PurePosixPath(receipt["role_output_dir"])
        require(str(path) == receipt["role_output_dir"] and path.is_relative_to(WORK + "/runs")
                and ".." not in path.parts and path.name == role, "accepted source is outside own D0/V0 runs")
        records += receipt["records"]
        numeric_bytes += sum(item["size_bytes"] for item in receipt["numeric_artifacts"])
    require(records == source_role["records"]
            and numeric_bytes == sum(source_role["array_bytes_from_receipts"].values()), "role totals differ")
    return names, records, numeric_bytes


def pack(files):
    raw = canonical({name: base64.b64encode(data).decode("ascii") for name, data in files.items()})
    require(len(raw) <= PACKAGE_CAP, "unpacked metadata package exceeds cap")
    packed = lzma.compress(raw, format=lzma.FORMAT_XZ, preset=6)
    require(len(packed) <= c.ROLE_PACKAGE_CAP, "compressed metadata package exceeds cap")
    return packed


def approval_template(plan):
    return {
        "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "attempt_number": 1,
        "action": plan["action"], "entry": plan["entry"], "plan_sha256": None,
        "request_document_sha256": None, "review_status": "PENDING", "review_response": None,
        "user_approval_verbatim": None, "occupancy_window_id": None,
        "occupancy_hold_user_guaranteed": False, "occupancy_released_user_confirmed": False,
        "vpn_connected_user_confirmed": False, "vpn_evidence": None, "local_awake_user_confirmed": False,
        "K_mainline_mutex_released_user_confirmed": False, "expires_at": None, "server_expires_at": None,
        "clock_measurement": None, c.QUIET: None, c.RUNNING: None, **{name: None for name in c.COEXISTENCE},
    }


def prepare_role(out, role, data, created):
    out.mkdir()
    name = "a4_roles_" + role.lower() + "_20261106_v1"
    remote = c.root_path(WORK + "/" + name)
    ledger_pin = data["ledger"]
    ledger_path = c.TOOLS.parents[1] / ledger_pin["path"]
    ledger, files, chain, receipts = ledger_projection(ledger_path, ledger_pin["sha256"], role, remote + "/metadata")
    parents, records, numeric_bytes = verify_sources(role, ledger, files, data)
    for filename, expected in c.FINALIZER_FILES.items():
        files[filename] = source(c.TOOLS / filename, expected)
    parents_csv = HERE.parents[1] / "roles/role_allocation_run03/parents.csv"
    files["parents.csv"] = source(parents_csv, ledger["parents_sha256"])
    head = chain[-1]
    files["aggregate_scope.json"] = canonical({
        "schema": "skillformer_a4_role_aggregation_scope_v1", "contract_id": c.CONTRACT,
        "status": "DRAFT_METADATA_SCOPE_NOT_AUTHORIZATION", "role": role,
        "original_ledger_sha256": ledger_pin["sha256"], "projected_ledger_sha256": head["projected_sha256"],
        "expected_parents": parents, "records": records, "remote_role_root": remote + "/" + role,
        "link_mode": c.AGGREGATE_LINK_MODE, "readiness_policy_snapshot_sha256": OLD_POLICY_SHA,
    })
    controls = dict(data["role_control_sha256"], policy=OLD_POLICY_SHA,
                    request=digest(files["aggregate_scope.json"]))
    request = {
        "schema": "skillformer_extraction_finalizer_request_v2", "contract_id": c.CONTRACT, "role": role,
        "ledger_sha256": head["projected_sha256"], "parents_csv": {"path": remote + "/metadata/parents.csv",
                                                                 "sha256": ledger["parents_sha256"]},
        "expected_parents": parents, "aggregation_scope": c.AGGREGATE_SCOPE,
        "aggregate_control_sha256": controls, "link_mode": c.AGGREGATE_LINK_MODE, "created_at_utc": created,
    }
    files["finalizer_request.json"] = canonical(request)
    request_pin = save(out / "FINALIZER_REQUEST_V2_DRAFT.json", files["finalizer_request.json"])
    pack_pin = save(out / "PROJECTED_ROLE_METADATA_V1.json.xz", pack(files))
    expected_manifests = {}
    for kind, item in data["manifests"].items():
        prior = json.loads(source(READINESS / item["path"], item["sha256"]))
        rows = prior["parents"]
        common = {key: value for key, value in prior.items()
                  if key not in {"schema", "kind", "role", "parents", "record_count"}}
        common["control_sha256"] = controls
        raw = manifest_bytes(kind, role, common, rows)
        expected_manifests[kind] = save(out / (kind + "_manifest_expected.json"), raw)
    plan = {
        "schema": c.PLAN_SCHEMA, "status": "DRAFT", "contract_id": c.CONTRACT, "entry": name,
        "action": "aggregate", "remote_root": remote, "chain_sha256": c.chain_pins(),
        "limits": {"action_seconds": None, "gate_overhead_seconds": c.GATE_OVERHEAD_SECONDS,
                   "return_bytes": None, "output_bytes": None},
        "payload": {"role": role, "metadata_package": pack_pin, "files": {k: digest(v) for k, v in files.items()},
                    "ledger_name": head["projected_name"], "finalizer_request": request_pin,
                    "expected_manifests": expected_manifests, "records": records},
    }
    c.aggregate_config(plan)
    plan_pin = save(out / "AGGREGATE_PLAN_V1_DRAFT.json", canonical(plan))
    save(out / "AGGREGATE_APPROVAL_TEMPLATE_V1.json", canonical(approval_template(plan)))
    # Each role has input/target parent directories and one exclusion hardlink.
    linked = len(parents) * 17
    dirs = 6 + len(parents) * 2  # action root, metadata, role, inputs, targets, exclusions, two groups per parent
    generated = len(files) + 8  # six finalizer documents plus stdout/stderr files
    model_bytes = (sum(allocate_block(len(raw)) for raw in files.values())
                   + dirs * 4096 + allocate_block(linked * 512)
                   + sum(allocate_block(Path(item["path"]).stat().st_size) for item in expected_manifests.values())
                   + allocate_block(len(parents) * 1500) + 8 * 4096)
    index = {"role": role, "status": "DRAFT_PORTABLE_METADATA_PROJECTION", "source_ledger": ledger_pin,
             "ledger_projection": chain, "evidence_projection": receipts, "aggregate_plan": plan_pin,
             "expected_manifests": expected_manifests, "source_numeric_array_bytes": numeric_bytes,
             "source_numeric_and_exclusion_hardlinks": linked, "new_directory_inodes_estimate": dirs,
             "new_regular_file_inodes_estimate": generated, "new_inode_total_estimate": dirs + generated,
             "metadata_file_count": len(files), "metadata_logical_bytes": sum(map(len, files.values())),
             "metadata_xz_bytes": Path(pack_pin["path"]).stat().st_size,
             "extra_block_bytes_estimate": model_bytes, "numerical_bytes_copied": 0}
    save(out / "PROJECTION_INDEX_AND_STORAGE_V1.json", canonical(index))
    return {key: value for key, value in index.items() if key not in {"ledger_projection", "evidence_projection"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--created-at", required=True)
    args = parser.parse_args()
    instant(args.created_at)
    out = args.output.resolve()
    require(out.is_relative_to(HERE) and not out.exists(), "new output directory required under this delivery")
    require(c.sha(c.LIVE_POLICY, 16 << 20) == OLD_POLICY_SHA, "readiness policy snapshot differs")
    source_index = json.loads(source(READINESS / "D0_V0_MANIFEST_SOURCE_PINS_V1.json", SOURCE_INDEX_SHA))
    out.mkdir()
    result = {role: prepare_role(out / role, role, source_index["roles"][role], args.created_at)
              for role in ("D0", "V0")}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
