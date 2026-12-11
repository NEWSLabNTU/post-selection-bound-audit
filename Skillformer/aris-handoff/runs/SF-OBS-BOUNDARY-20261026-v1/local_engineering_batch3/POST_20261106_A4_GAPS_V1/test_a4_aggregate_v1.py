"""Exercise the real role finalizer on synthetic files and the A4 SSH boundary."""
import base64
import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v1 as c
import a4_action_remote_v1 as remote
import a4_action_runner_v1 as runner
from a4_action_wire_v1 import canonical, digest, now
from prepare_a4_aggregate_v1 import pack
from test_a4_action_chain_v1 import ChainCase, plan_for, pinned, work, write

sys.path.insert(0, str(c.TOOLS))
import formal_extraction_finalizer_v2 as finalizer
import formal_extraction_ledger_v2 as ledger_tool
from formal_data_store_v5 import INPUT_SPEC, TARGET_SPEC, manifest_bytes, read_manifest, write_group
from formal_frozen_parents_v1 import HEADER
from formal_parent_receipt_v2 import artifact_identity
from test_formal_parent_pipeline_v3 import arrays


def build_source(root, role, parent, parents_sha):
    role_dir = root / "sources" / role
    for kind in ("inputs", "targets", "exclusions"):
        (role_dir / kind).mkdir(parents=True, exist_ok=True)
    controls = {"policy": "1" * 64, "request": "2" * 64, "freeze": "3" * 64,
                "parents": parents_sha, "contract": "4" * 64}
    provenance = {
        "sampling_rule": "nearest_grid_v3", "store": "per_parent_npy_v5", "numpy_version": "2.0.2",
        "processor_mapping": "SYNTHETIC", "map_scope": "SYNTHETIC",
        "target_validity_source": "SYNTHETIC", "actual_pose_nonoverlap": "SYNTHETIC",
    }
    common = dict(provenance, freeze_sha256=controls["freeze"], control_sha256=controls,
                  code_sha256={"formal_data_extract_v5.py": "5" * 64},
                  future_validity="D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED")
    exclusion = write(role_dir / "exclusions" / (parent + ".json"), {"parent_log": parent, "exclusions": []})
    identities, manifests, all_rows = [], {}, {}
    for kind, specs in (("inputs", INPUT_SPEC), ("targets", TARGET_SPEC)):
        group = role_dir / kind / parent
        hashes = write_group(group, arrays(specs, 2, parent), kind)
        identities.extend(artifact_identity(group / (name + ".npy"), sha) for name, sha in hashes.items())
        row = {"parent_log": parent, "records": 2, "files": hashes}
        if kind == "inputs":
            row["exclusions_sha256"] = exclusion["sha256"]
        data = manifest_bytes(kind, role, common, [row])
        manifests[kind] = pinned(role_dir / (kind + "_manifest.json"), data)
        all_rows[kind] = json.loads(data)["parents"][0]
    stats = Path(exclusion["path"]).stat()
    receipt = {
        "schema": "skillformer_parent_engineering_receipt_v2", "contract_id": c.CONTRACT,
        "status": "ENGINEERING_ACCEPTED", "role": role, "parent_log": parent, "attempt_id": "SYNTHETIC",
        "spec_sha256": "6" * 64, "control_sha256": controls, "code_sha256": common["code_sha256"],
        "records": 2, "role_output_dir": str(role_dir), "provenance": provenance, "manifests": manifests,
        "numeric_artifacts": identities, "arrays_checked": "synthetic",
        "exclusions": dict(exclusion, count=0, device=stats.st_dev, inode=stats.st_ino,
                           mtime_ns=stats.st_mtime_ns, size_bytes=stats.st_size),
        "resource": {name: 0 for name in (
            "rchar", "read_bytes", "rchar_per_record", "read_bytes_per_record", "leader_rchar", "leader_read_bytes",
            "other_process_rchar", "other_process_read_bytes", "rchar_limit_ratio", "read_limit_ratio", "output_limit_ratio")},
    }
    return receipt, common, all_rows


def role_fixture(root, role):
    parent = "2021.01.01.00.00.00_veh-01" if role == "D0" else "2021.01.02.00.00.00_veh-02"
    header = ",".join(HEADER) + "\n"
    parents = pinned(root / "parents.csv", (header +
                     f"{role},{parent},2021.01.01_veh-01,boston,reservoir,train_boston,1,1000,50,40,True\n").encode())
    receipt, common, rows = build_source(root, role, parent, parents["sha256"])
    receipt_pin = write(root / "parent_receipt.json", receipt)
    controls = dict(receipt["control_sha256"])
    scope_data = canonical({"synthetic": True, "role": role})
    controls["request"] = digest(scope_data)
    stamp = "2026-11-06T00:00:00+00:00"
    ledger = {
        "schema": "skillformer_extraction_ledger_v2", "contract_id": c.CONTRACT, "role": role,
        "freeze_sha256": controls["freeze"], "parents_sha256": controls["parents"],
        "plan_sha256": "7" * 64, "revision": 0, "previous_ledger_path": None, "previous_ledger_sha256": None,
        "created_at_utc": stamp, "updated_at_utc": stamp,
        "entries": [{"parent_log": parent, "state": "ENGINEERING_ACCEPTED", "active_attempt": None,
                     "attempt_history": [{"attempt_id": "SYNTHETIC", "started_at_utc": stamp,
                                          "request_sha256": receipt["control_sha256"]["request"],
                                          "policy_sha256": receipt["control_sha256"]["policy"], "retry_approval": None,
                                          "terminal_record": dict(receipt_pin, kind="parent_receipt",
                                                                  recorded_at_utc=stamp)}]}],
    }
    ledger_tool.validate_ledger(ledger)
    ledger_pin = write(root / "ledger_000000.json", ledger)
    request = {
        "schema": "skillformer_extraction_finalizer_request_v2", "contract_id": c.CONTRACT, "role": role,
        "ledger_sha256": ledger_pin["sha256"], "parents_csv": parents, "expected_parents": [parent],
        "aggregation_scope": c.AGGREGATE_SCOPE, "aggregate_control_sha256": controls,
        "link_mode": c.AGGREGATE_LINK_MODE, "created_at_utc": stamp,
    }
    req_pin = write(root / "local_request.json", request)
    output = root / role
    finalizer.run(ledger_pin["path"], ledger_pin["sha256"], req_pin["path"], req_pin["sha256"],
                  str(output), work_root=str(root))
    actual = {name: (output / name).read_bytes() for name in c.ROLE_OUTPUTS}
    actual_manifest = {}
    for kind in ("inputs", "targets"):
        name = kind + "_manifest.json"
        predicted = finalizer.manifest_bytes(kind, role, dict(common, control_sha256=controls), [rows[kind]])
        assert actual[name] == predicted
        read_manifest(predicted, kind, role, controls, [parent], common["code_sha256"])
        actual_manifest[kind] = pinned(root / ("expected_" + name), predicted)
    # Check actual hardlink identity using the operating system, without reading array contents.
    for item in receipt["numeric_artifacts"]:
        file = Path(item["path"])
        linked = output / file.relative_to(receipt["role_output_dir"])
        assert os.path.samefile(linked, file)
    return ledger, request, receipt_pin, actual, actual_manifest, scope_data


def run_case(root, fixture, policy, role):
    ledger, request, receipt_pin, actual, manifests, scope = role_fixture(fixture, role)
    name = "a4_test_aggregate_" + role.lower()
    rr = work(name + "_20261106_local_test")
    md = rr + "/metadata"
    evidence_name = "evidence_" + receipt_pin["sha256"] + ".json"
    ledger["entries"][0]["attempt_history"][0]["terminal_record"]["path"] = md + "/" + evidence_name
    ledger_data = canonical(ledger)
    request.update(ledger_sha256=digest(ledger_data), parents_csv=dict(request["parents_csv"], path=md + "/parents.csv"))
    final_req = write(root / "request_for_linux.json", request)
    files = {name: (c.TOOLS / name).read_bytes() for name in c.FINALIZER_FILES}
    files.update({"ledger_000000.json": ledger_data, "aggregate_scope.json": scope,
                  evidence_name: Path(receipt_pin["path"]).read_bytes(),
                  "parents.csv": (fixture / "parents.csv").read_bytes(),
                  "finalizer_request.json": canonical(request)})
    payload = {"role": role, "metadata_package": pinned(root / "role_metadata.json.xz", pack(files)),
               "files": {name: digest(raw) for name, raw in files.items()}, "ledger_name": "ledger_000000.json",
               "finalizer_request": final_req, "expected_manifests": manifests, "records": 2}
    plan = plan_for("aggregate", name, payload)
    case = ChainCase(root, policy, plan)
    case.open()
    # Only the wire rendering is projected to Linux. The manifests themselves
    # were written by the existing finalizer above and transferred verbatim.
    receipt = json.loads(actual["finalization_receipt.json"])
    receipt.update(output=rr + "/" + role, parents_csv=request["parents_csv"],
                   ledger_sha256=request["ledger_sha256"], request_sha256=final_req["sha256"])
    actual["finalization_receipt.json"] = canonical(receipt)
    result = json.loads(case.envelope(
        "ROLE_FINALIZED", code=0, child=True, verified=payload["files"],
        details={"role": role, "output": rr + "/" + role, "aggregation_scope": c.AGGREGATE_SCOPE,
                 "summary_sha256": digest(actual["summary.json"])}))
    result["artifacts"] = {name: {"size_bytes": len(raw), "sha256": digest(raw),
                                  "b64": base64.b64encode(raw).decode("ascii")} for name, raw in actual.items()}
    assert case.execute(canonical(result), 0) == 0
    entry, summary, config = case.close()
    assert entry["status"] == "PASS" and summary["status"] == "PASS"
    assert entry["role_store"] == {"root": rr + "/" + role, "manifests": c.file_shas(manifests)}
    assert remote.package(config) == files
    altered = copy.deepcopy(result)
    altered["artifacts"]["inputs_manifest.json"]["sha256"] = "f" * 64
    try:
        runner.validate_result(canonical(altered), plan, case.plan_pin["sha256"], 0)
    except ValueError as exc:
        assert "returned artifact SHA/size differs" in str(exc), exc
    else:
        raise AssertionError("changed role manifest accepted")
    return {"role": role, "hardlinks": 17, "returned_and_verified_manifests": entry["role_store"]["manifests"],
            "synthetic_ssh_popen_calls": len(case.calls), "tampered_manifest_refused": True}


def main():
    import tempfile
    evidence = HERE / "test-evidence"
    evidence.mkdir(exist_ok=True)
    policy = c.LIVE_POLICY.read_bytes()
    with tempfile.TemporaryDirectory(prefix="role_test_", dir=evidence) as td, \
            tempfile.TemporaryDirectory(prefix="a4ln_") as short:
        base = Path(td)
        cases = []
        for role in ("D0", "V0"):
            root = base / role
            root.mkdir()
            fixture = Path(short) / role
            fixture.mkdir()
            cases.append(run_case(root, fixture, policy, role))
    assert c.LIVE_POLICY.read_bytes() == policy
    print(json.dumps({"status": "SYNTHETIC_AGGREGATE_PASS", "cases": cases,
                      "live_policy_sha256": digest(policy)}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
