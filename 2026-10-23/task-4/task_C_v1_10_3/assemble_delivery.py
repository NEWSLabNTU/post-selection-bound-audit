"""Generate derived local release evidence; does not deploy or access any server."""
import ast
import difflib
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREVIOUS = ROOT.with_name("task_C_v1_10_2")
DEST = Path(r"D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_C_v1_10_3")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def write(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)+"\n", encoding="utf-8")


def main():
    results = ROOT/"results"
    results.mkdir(exist_ok=False)
    codes = sorted((ROOT/"code").glob("*.py"))
    for p in codes+list((ROOT/"tests").glob("*.py")):
        ast.parse(p.read_bytes(), filename=str(p))
    code_hashes = {p.name:sha(p) for p in codes}
    write(ROOT/"CODE_SHA256.json", code_hashes)
    changes = []
    for folder in ("code", "tests"):
        for p in sorted((ROOT/folder).glob("*.py")):
            old = PREVIOUS/folder/p.name
            before = old.read_text(encoding="utf-8").splitlines(keepends=True) if old.exists() else []
            after = p.read_text(encoding="utf-8").splitlines(keepends=True)
            changes.extend(difflib.unified_diff(before, after,
                fromfile="v1.10.2/"+folder+"/"+p.name if old.exists() else "/dev/null",
                tofile="v1.10.3/"+folder+"/"+p.name))
    (ROOT/"code.patch").write_text("".join(changes), encoding="utf-8")
    tests = [
        ("readonly_maps", "test_results/maps03/RESULT.json", 15,
         "python -B tests/test_readonly_maps.py --root test_results/maps03 --evidence-root <delivery-root>"),
        ("runtime_lifecycle", "test_results/lifecycle02/RESULT.json", 7,
         "python -B tests/test_runtime_lifecycle.py test_results/lifecycle02"),
        ("sync_font", "test_results/font01/RESULT.json", 9,
         "python -B tests/test_sync_font_contract.py --root test_results/font01 --actual-source <D42>/source/font_manager.py"),
        ("process_fence", "test_results/process_fence.json", 8,
         "python -B tests/test_process_fence.py"),
    ]
    runs = []
    for name, rel, count, command in tests:
        src = ROOT/rel
        data = json.loads(src.read_text(encoding="utf-8"))
        assert data["status"] == "PASS" and len(data["cases"]) == count
        assert all(c["status"] == "PASS" for c in data["cases"])
        target = results/(name+".json"); target.write_bytes(src.read_bytes())
        runs.append({"suite":name, "status":"PASS", "cases":count, "command":command,
                     "result":str(target.relative_to(ROOT)), "sha256":sha(target)})
    unchanged = {name:sha(ROOT/"code"/name) for name in code_hashes
                 if (PREVIOUS/"code"/name).exists() and sha(PREVIOUS/"code"/name)==code_hashes[name]}
    assert len(codes)==18 and len(unchanged)==14
    report = {"status":"PASS", "cases_passed":39, "runs":runs, "all_code_and_test_AST_parse":"PASS",
        "runtime_RPC":"REAL_LOCAL_LOOPBACK", "worker_processes":"REAL_LOCAL_SERIAL",
        "SDK_maps_and_Linux_identity":"SYNTHETIC_TEST_ONLY",
        "SDK_source_constructor":"EXACT_D44_AST", "server_connected":False,
        "prior_attempts":[
            {"path":"test_results/maps01", "status":"FIXTURE_SETUP_FAILED", "reason":"AST fixture omitted LocalStore future annotations import; corrected fixture only; rerun passed"},
            {"path":"test_results/maps02", "status":"PASS_13_CASES_BEFORE_TWO_ADDITIONAL_CASES"},
            {"path":"test_results/lifecycle01", "status":"SANDBOX_LOOPBACK_DENIED_WINERROR_10013", "reservations_after_readonly_check":0,
             "resolution":"Fresh lifecycle02 after reviewed local-loopback permission; PASS; no server/prod access"}],
        "real_D_acceptance":"NOT_RUN_BY_C_REQUIRED", "production_authorized":False,
        "production_ledger_accessed":False, "old_HELD_closed":False}
    write(ROOT/"TEST_REPORT.json", report)
    handoff = {"task":"C", "version":"1.10.3",
        "ready_state":"LOCAL_39_TESTS_PASSED_READY_FOR_D_CURRENT_BASELINE_AND_ONE_FULL_ISOLATED_ROUND",
        "delivery_root":str(DEST), "code_directory":str(DEST/"code"), "contract":str(DEST/"CONTRACT.txt"),
        "configuration":str(DEST/"config_contract.json"), "code_files":len(codes),
        "code_hash_manifest":str(DEST/"CODE_SHA256.json"), "code_hash_manifest_sha256":sha(ROOT/"CODE_SHA256.json"),
        "patch":str(DEST/"code.patch"), "patch_sha256":sha(ROOT/"code.patch"),
        "new_module":{"path":str(DEST/"code/readonly_maps.py"), "sha256":code_hashes["readonly_maps.py"]},
        "test_report":{"path":str(DEST/"TEST_REPORT.json"), "sha256":sha(ROOT/"TEST_REPORT.json"), "passed":39},
        "required_D_field":"readonly_maps: {path: absolute current-baseline JSON, sha256: full SHA256}",
        "font_policy":{"path":str(DEST/"font_discovery_policy.json"),"sha256":sha(ROOT/"font_discovery_policy.json")},
        "baseline_capture_command":"NUPLAN_DATA_STORE=local NUPLAN_CACHE_FROM_S3=false <same-python> -B <code>/readonly_maps.py --map-root <existing-real-root> --capture-current-baseline <new-isolated-leaf>/maps.current.json",
        "baseline_scope":"NEW_CURRENT_FULL_SHA_AND_FILE_IDENTITY_NOT_HISTORICAL_MAP_SHA_PROOF",
        "actual_data_baseline_provided_by_C":False,
        "source_evidence":{"D45_handoff_sha256":"e7b948ad33dade5263965b0ba03952d766581e26a96634e9a74512e371e92f6d",
            "D44_gpkg_source_sha256":"f8e200475596b4a4c7ba7a5ada9bf8a26d99024bf1817bb5a86d3d07d82f70e1"},
        "changed_code":[name for name in code_hashes if name not in unchanged],
        "unchanged_code_sha256":unchanged,
        "production_authorized":False,"continuation_authorized":False,"close_old_production_held_authorized":False,
        "source_writes_allowed":False,"SDK_files_modified":False,"ledger_upgraded":False,
        "remaining":["D reads current four-GPKG full SHA/identities with capture CLI; rebind sidecar/plan/all code hashes",
            "D reruns new Linux controls, real 151+1 and index-only plus all six acceptance categories",
            "Any unmet gate stops and preserves evidence tonight; no automatic extra patch/retry or production release"],
        "sample_scope":"151-scene output match proves that sample only; not historical equality of all map sources"}
    write(ROOT/"HANDOFF.json", handoff)
    selected = codes + sorted((ROOT/"tests").glob("*.py")) + sorted(results.glob("*.json"))
    selected += [ROOT/name for name in ("assemble_delivery.py", "CONTRACT.txt", "config_contract.json", "font_discovery_policy.json",
                                       "CODE_SHA256.json", "code.patch", "TEST_REPORT.json", "HANDOFF.json")]
    manifest = "".join(sha(p)+"  "+p.relative_to(ROOT).as_posix()+"\n" for p in sorted(selected))
    (ROOT/"SHA256SUMS.txt").write_text(manifest, encoding="utf-8")
    print(json.dumps({"files":len(selected), "code_files":len(codes), "unchanged_code":len(unchanged),
        "HANDOFF_sha256":sha(ROOT/"HANDOFF.json"), "manifest_sha256":sha(ROOT/"SHA256SUMS.txt"),
        "code_manifest_sha256":sha(ROOT/"CODE_SHA256.json"), "new_module_sha256":code_hashes["readonly_maps.py"],
        "patch_sha256":sha(ROOT/"code.patch")}, sort_keys=True))


if __name__=="__main__":
    main()
