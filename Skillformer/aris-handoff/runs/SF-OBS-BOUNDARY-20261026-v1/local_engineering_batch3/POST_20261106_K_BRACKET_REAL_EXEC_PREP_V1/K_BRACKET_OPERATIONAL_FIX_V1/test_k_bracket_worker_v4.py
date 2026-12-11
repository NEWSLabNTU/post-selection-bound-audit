"""Run worker v4 through authentic synthetic stores and the real K policy shape."""
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
OLD = HERE.parents[1] / "POST_20261103_K_SELECT_EXEC_PREP_V1"
TOOLS = ROOT / "aris-handoff" / "tools"


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       allow_nan=False, separators=(",", ":")) + "\n").encode()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run_cli(script, args, expected, stdout_path, stderr_path, timeout=240):
    result = subprocess.run(
        [sys.executable, "-I", "-B", str(script), *map(str, args)],
        env=dict(os.environ, CUDA_VISIBLE_DEVICES="", OMP_NUM_THREADS="1",
                 MKL_NUM_THREADS="1"),
        capture_output=True,
        timeout=timeout,
    )
    stdout_path.write_bytes(result.stdout)
    stderr_path.write_bytes(result.stderr)
    assert result.returncode == expected, (result.returncode, result.stderr)
    return result


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": sha(path)}


def small_d0_catalog(evidence, uploaded, request, spec, row_counts, label):
    """Build authentic per-parent stores with an exact small D0 row count."""
    sys.path[:0] = [str(uploaded), str(TOOLS)]
    from formal_data_store_v5 import (MANIFEST_KEYS, STORE, manifest_bytes,
                                      pack_inputs, write_group)
    from test_k_fixtures_v2 import nested_rows

    catalog = []
    short_root = ROOT / "test-evidence" / (
        "KBS_" + label + "_" + uuid.uuid4().hex[:8])
    short_root.mkdir()
    parents = request["data_artifacts"]["D0"]["inputs"]["parent_logs"]
    assert len(parents) == len(row_counts)
    for index, (parent, row_count) in enumerate(zip(parents, row_counts)):
        source_rows = nested_rows(parent, 5)
        start = index * 20
        rows = source_rows[start:start + row_count]
        store = (short_root / ("batch" + str(index)) / parent
                 / "formal_output" / "D0")
        group = store / "inputs" / parent
        group.parent.mkdir(parents=True)
        files = write_group(group, pack_inputs(rows), "inputs")
        common = {key: None for key in MANIFEST_KEYS - {
            "schema", "kind", "role", "parents", "record_count"
        }}
        common.update(
            freeze_sha256=spec["controls"]["freeze"]["sha256"],
            control_sha256={
                key: spec["controls"][key]["sha256"]
                for key in ("freeze", "parents", "contract")
            },
            code_sha256=request["code_sha256"],
            store=STORE,
            sampling_rule="nearest_grid_v3",
            future_validity="D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
        )
        manifest = store / "inputs_manifest.json"
        manifest.write_bytes(manifest_bytes(
            "inputs", "D0", common,
            [{"parent_log": parent, "records": len(rows), "files": files,
              "exclusions_sha256": "0" * 64}],
        ))
        numeric = [{
            "path": str(group / (name + ".npy")),
            "size_bytes": (group / (name + ".npy")).stat().st_size,
            "content_sha256_from_manifest": digest,
        } for name, digest in files.items()]
        receipt_path = short_root / ("stop_D0_" + str(index) + "_receipt.json")
        receipt_path.write_bytes(canon({
            "schema": "skillformer_parent_engineering_receipt_v2",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "status": "ENGINEERING_ACCEPTED",
            "role": "D0",
            "parent_log": parent,
            "numeric_arrays_read_by_receipt": False,
            "role_output_dir": str(store),
            "records": len(rows),
            "exclusion_count": 0,
            "manifests": {"inputs": pin(manifest)},
            "numeric_artifacts": numeric,
        }))
        catalog.append({"parent_log": parent,
                        "accepted_receipt": pin(receipt_path)})
    catalog_path = short_root / "stop_D0_catalog.json"
    catalog_path.write_bytes(canon({
        "schema": "skillformer_k_role_catalog_v1",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "role": "D0",
        "parents": catalog,
    }))
    return pin(catalog_path)


def main():
    bootstrap = run_cli(
        OLD / "test_k_select_execution_v2.py", [], 0,
        HERE / "test-evidence" / "worker_bootstrap.out",
        HERE / "test-evidence" / "worker_bootstrap.err",
    )
    source = Path(bootstrap.stdout.decode().strip()).resolve()
    evidence = HERE / "test-evidence" / ("WORKER_V4_" + uuid.uuid4().hex[:8])
    evidence.mkdir(parents=True)
    uploaded = evidence / "uploaded"
    shutil.copytree(source / "uploaded", uploaded)
    shutil.copyfile(HERE / "formal_k_bracket_v1.py",
                    uploaded / "formal_k_bracket_v1.py")
    shutil.copyfile(HERE / "formal_k_boundary_v7.py",
                    uploaded / "formal_k_boundary_v7.py")
    shutil.copyfile(HERE / "k_select_worker_v4.py",
                    uploaded / "k_select_worker_v4.py")
    shutil.copyfile(HERE / "k_select_input_stream_v2.py",
                    uploaded / "k_select_input_stream_v2.py")

    old_spec = json.loads((source / "uploaded" / "spec.json").read_bytes())
    old_report = json.loads((source / "worker.out").read_bytes())
    request_path = Path(old_spec["controls"]["request"]["path"])
    policy_path = Path(old_spec["controls"]["policy"]["path"])
    request = json.loads(request_path.read_bytes())
    policy = json.loads(policy_path.read_bytes())
    policy.pop("role_freeze", None)
    output = evidence / "candidate"
    request["output_dir"] = str(output)
    new_request = evidence / "request.json"
    new_request.write_bytes(canon(request))
    request["K_code_sha256"] = {
        "formal_k_boundary_v7.py": sha(uploaded / "formal_k_boundary_v7.py"),
        "formal_k_boundary_v6.py": sha(uploaded / "formal_k_boundary_v6.py"),
        "formal_k_filter_bridge_v4.py": sha(uploaded / "formal_k_filter_bridge_v4.py"),
        "formal_k_run_v6.py": sha(uploaded / "formal_k_run_v6.py"),
    }
    new_request.write_bytes(canon(request))
    policy["input_only_K"]["request_sha256"] = sha(new_request)
    policy["input_only_K"]["K_tool_sha256"] = request["K_code_sha256"]
    new_policy = evidence / "policy.json"
    new_policy.write_bytes(canon(policy))

    spec = copy.deepcopy(old_spec)
    spec["controls"]["request"] = pin(new_request)
    spec["controls"]["policy"] = pin(new_policy)
    spec["output_dir"] = str(output)
    spec["module_sha256"]["formal_k_bracket_v1.py"] = sha(
        uploaded / "formal_k_bracket_v1.py")
    spec["module_sha256"]["formal_k_boundary_v7.py"] = sha(
        uploaded / "formal_k_boundary_v7.py")
    spec["module_sha256"].pop("k_select_worker_v3.py", None)
    spec["module_sha256"]["k_select_worker_v4.py"] = sha(
        uploaded / "k_select_worker_v4.py")
    spec["module_sha256"].pop("k_select_input_stream_v1.py", None)
    spec["module_sha256"]["k_select_input_stream_v2.py"] = sha(
        uploaded / "k_select_input_stream_v2.py")
    spec_path = uploaded / "spec_v4.json"
    spec_path.write_bytes(canon(spec))

    result = run_cli(
        uploaded / "k_select_worker_v4.py",
        ["--spec", spec_path, "--spec-sha256", sha(spec_path)], 0,
        evidence / "worker.out", evidence / "worker.err",
    )
    report = json.loads(result.stdout)
    assert report["schema"] == "skillformer_k_select_worker_report_v2"
    assert report["status"] == "K_BRACKET_SENSITIVITY_GO_REQUIRES_USER"
    assert report["actual_K_frozen"] is False
    assert report["registered_K_rule_unchanged"] is True
    sensitivity = report["selection"]["result"].pop(
        "bounded_bracket_sensitivity")
    assert canon(report["selection"]["result"]) == canon(
        old_report["selection"]["result"])
    assert sensitivity["populations"] == {
        "registered_proxy_rows": 31,
        "complete_A_input_only_rows": 32,
        "proxy_is_subset": True,
    }
    assert sensitivity["all_E_M_N_selected_K_identical"] is True
    assert sensitivity["missing_ego_pose"]["count"] == 0
    assert sensitivity["actual_K_frozen"] is False

    # Fixed-SHA wrapper refuses even a one-byte change to the new module.
    tampered = uploaded / "formal_k_boundary_v7.py"
    original_bracket = tampered.read_bytes()
    tampered.write_bytes(original_bracket + b"\n")
    bad = run_cli(
        uploaded / "k_select_worker_v4.py",
        ["--spec", spec_path, "--spec-sha256", sha(spec_path)], 2,
        evidence / "tampered.out", evidence / "tampered.err",
    )
    assert b"module differs" in bad.stderr
    tampered.write_bytes(original_bracket)

    # Authentic loader/store STOP: two D0 parents with two rows each make the
    # registered minimum K=4 invalid.  The worker must preserve a structured
    # scientific STOP, not collapse it into a transport failure.
    stop_request = copy.deepcopy(request)
    stop_request["data_artifacts"]["D0"]["inputs"].update(
        small_d0_catalog(evidence, uploaded, stop_request, spec,
                         (2, 2), "MIN_INVALID"))
    stop_output = evidence / "stop_candidate"
    stop_request["output_dir"] = str(stop_output)
    stop_request_path = evidence / "stop_request.json"
    stop_request_path.write_bytes(canon(stop_request))
    stop_policy = copy.deepcopy(policy)
    stop_policy["input_only_K"]["request_sha256"] = sha(stop_request_path)
    stop_policy_path = evidence / "stop_policy.json"
    stop_policy_path.write_bytes(canon(stop_policy))
    stop_spec = copy.deepcopy(spec)
    stop_spec["controls"]["request"] = pin(stop_request_path)
    stop_spec["controls"]["policy"] = pin(stop_policy_path)
    stop_spec["output_dir"] = str(stop_output)
    stop_spec_path = uploaded / "stop_spec_v4.json"
    stop_spec_path.write_bytes(canon(stop_spec))
    stopped = run_cli(
        uploaded / "k_select_worker_v4.py",
        ["--spec", stop_spec_path, "--spec-sha256", sha(stop_spec_path)], 0,
        evidence / "worker_stop.out", evidence / "worker_stop.err",
    )
    stop_report = json.loads(stopped.stdout)
    assert stop_report["status"] == \
        "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"
    assert stop_report["registered_selection_status"] == \
        "BLOCKED_MINIMUM_CANDIDATE_INVALID"
    assert stop_report["completion"]["exit_code"] == 2
    assert stop_report["selection"]["result"]["actual_K_frozen"] is False
    assert stop_report["selection"]["result"]["bounded_bracket_sensitivity"][
        "levels"]["E"]["candidate_near_threshold"][0]["near_threshold"][
            "registered_proxy"]["available"] is False

    invalid_larger_request = copy.deepcopy(request)
    invalid_larger_request["data_artifacts"]["D0"]["inputs"].update(
        small_d0_catalog(evidence, uploaded, invalid_larger_request, spec,
                         (3, 2), "LARGER_INVALID"))
    invalid_larger_output = evidence / "invalid_larger_candidate"
    invalid_larger_request["output_dir"] = str(invalid_larger_output)
    invalid_larger_request_path = evidence / "invalid_larger_request.json"
    invalid_larger_request_path.write_bytes(canon(invalid_larger_request))
    invalid_larger_policy = copy.deepcopy(policy)
    invalid_larger_policy["input_only_K"]["request_sha256"] = sha(
        invalid_larger_request_path)
    invalid_larger_policy_path = evidence / "invalid_larger_policy.json"
    invalid_larger_policy_path.write_bytes(canon(invalid_larger_policy))
    invalid_larger_spec = copy.deepcopy(spec)
    invalid_larger_spec["controls"]["request"] = pin(
        invalid_larger_request_path)
    invalid_larger_spec["controls"]["policy"] = pin(
        invalid_larger_policy_path)
    invalid_larger_spec["output_dir"] = str(invalid_larger_output)
    invalid_larger_spec_path = uploaded / "invalid_larger_spec_v4.json"
    invalid_larger_spec_path.write_bytes(canon(invalid_larger_spec))
    invalid_larger = run_cli(
        uploaded / "k_select_worker_v4.py",
        ["--spec", invalid_larger_spec_path,
         "--spec-sha256", sha(invalid_larger_spec_path)], 0,
        evidence / "worker_invalid_larger.out",
        evidence / "worker_invalid_larger.err",
    )
    invalid_larger_report = json.loads(invalid_larger.stdout)
    assert invalid_larger_report["status"] == \
        "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER"
    e_candidates = invalid_larger_report["selection"]["result"][
        "bounded_bracket_sensitivity"]["levels"]["E"][
            "candidate_near_threshold"]
    assert e_candidates[0]["near_threshold"]["registered_proxy"][
        "available"] is True
    assert next(row for row in e_candidates if row["K"] == 6)[
        "near_threshold"]["registered_proxy"]["available"] is False

    summary = {
        "schema": "skillformer_k_bracket_worker_test_v1",
        "status": "PASS_LOCAL_SYNTHETIC_ONLY",
        "registered_result_byte_equivalent_to_worker_v2": True,
        "real_store_loader_and_worker_v4": True,
        "input_only_K_policy_without_legacy_top_level_role_freeze": True,
        "complete_A_rows": 32,
        "proxy_A_rows": 31,
        "tampered_bracket_module_refused": True,
        "minimum_candidate_invalid_worker_stop_preserved": True,
        "valid_minimum_invalid_larger_worker_stop_preserved": True,
        "actual_K_frozen": False,
        "server_connected": False,
        "real_policy_modified": False,
        "evidence_directory": str(evidence),
    }
    (evidence / "TEST_RESULT.json").write_bytes(canon(summary))
    print(evidence)


if __name__ == "__main__":
    (HERE / "test-evidence").mkdir(exist_ok=True)
    main()
