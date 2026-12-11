"""Verify the frozen source set and bind the recovered first target run."""
import argparse
import difflib
import io
import json
from pathlib import Path
import sys
import tarfile

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
sys.path.insert(0, str(ROOT))
from target_transport import file_sha, insist, json_bytes, read_json, sha

BINDING = ROOT / "records/cpu_20261202_r01_binding"
TARGET = BINDING / "raw_target/target_acceptance"
LOG = T5 / "cl131_post_seed2_tools/phase_b/ssh_log"
BASELINE = T5 / "cl770_cl417_eval_implementation/cl770_amendment01_fix_02/amendment01"
DOCS = (
    "DESIGN_CL417_EVAL_REAL_ENTRY_DRAFT.md", "WALK_CL417_EVAL_REAL_ENTRY_DRAFT.md",
    "EVIDENCE_CL417_EVAL_REAL_ENTRY_DRAFT.md", "REPORT_CL770_REAL_ENTRY_INTEGRATION_01.md",
)


def immutable_write(path, data):
    with path.open("xb") as stream:
        stream.write(data)
    return sha(data)


def raw_logging(number, expected_request):
    path = LOG / f"{number}_10.4.42.241"
    meta = read_json(path / "meta.json")
    insist(meta["n"] == number and meta["host"] == "10.4.42.241" and meta["rc"] == 0 and
           meta["request_sha256"] == expected_request and
           sha((path / "request.txt").read_text(encoding="utf-8").encode()) == expected_request and
           file_sha(path / "stdout.txt") == meta["stdout_sha256"] and file_sha(path / "stderr.txt") == meta["stderr_sha256"],
           "original wrapper receipt or streams do not match")
    return dict(meta=meta, path=path.relative_to(T5).as_posix(), meta_sha256=file_sha(path / "meta.json"))


def checked_target(frozen, plan):
    summary = read_json(TARGET / "summary.json")
    cases, observed = plan["cases"], summary["case_results"]
    insist(summary["pass_"] is True and summary["plan_sha256"] == frozen["plan_sha256"]
           and summary["planned"] == summary["completed"] == len(cases) == 23
           and [x["case"] for x in cases] == [x["case"] for x in observed]
           and all(x["result"] == "PASS" for x in observed)
           and sum(len(x["checks"]) for x in observed) == 290, "raw target case receipts differ")
    facts = read_json(TARGET / "first_pair_invariance.json")
    insist(facts["same"] and len(set(facts["first_interval_sha256"].values())) == 1, "first-pair invariance is missing")
    for case, pin in facts["first_interval_sha256"].items():
        insist(file_sha(TARGET / case / "first_pair_intervals.json") == pin, "raw original first interval differs")
    loader = read_json(TARGET / "pass/entry_control/native_load.json")
    opened = read_json(TARGET / "pass/first/M_X/f3/truth_opened.json")
    sparse = read_json(TARGET / "no_support/second/M_Y/f3/f3.json")["minimum_usability_gate"]["comparisons"]
    insist(loader["interpreter_sha256"] == plan["target"]["interpreter"]["sha256"]
           and loader["packages"] == plan["target"]["interpreter"]["packages"]
           and loader["isolated"] == 1 and opened["split"] == "dev" and opened["purpose"] == "minimum_usability_gate"
           and all(x["n_days"] == 1 and x["computable"] is False for x in sparse.values()), "native receipts differ")
    binding = BINDING / "verified_readback.json"
    readback = read_json(binding)
    insist(readback["source"] == frozen["target"] and readback["plan_sha256"] == frozen["plan_sha256"]
           and readback["file_count"] == len(readback["files"]) == 9912
           and readback["receipt"] == "5133_10.4.42.241" and len(readback["aliases"]) == 1, "recovered transfer differs")
    return {"first_target_summary_sha256": file_sha(TARGET / "summary.json"),
            "first_pair_invariance_sha256": file_sha(TARGET / "first_pair_invariance.json"),
            "native_load_receipt_sha256": file_sha(TARGET / "pass/entry_control/native_load.json"),
            "verified_readback_sha256": file_sha(binding), "readback_files": 9912, "case_checks": 290}


def checked_sources(frozen, plan):
    archive = BINDING / "package.tar.gz"
    insist(file_sha(archive) == frozen["package_sha256"], "outbound archive bytes differ")
    expected = {**plan["code"], "records/acceptance_plan.json": frozen["plan_sha256"]}
    observed = {}
    with tarfile.open(fileobj=io.BytesIO(archive.read_bytes()), mode="r:gz") as members:
        for item in members:
            insist(item.isfile() and item.name in expected and item.name not in observed, "outbound member differs")
            blob = members.extractfile(item).read()
            local = BINDING / "acceptance_plan.json" if item.name == "records/acceptance_plan.json" else ROOT / item.name
            insist(sha(blob) == file_sha(local) == expected[item.name], "target and local source SHA differ")
            observed[item.name] = sha(blob)
    insist(observed == expected and len(observed) == 62, "outbound member set differs")
    baseline = read_json(ROOT / "records/input_bindings.json")
    for name, digest in baseline["copied_fix02"].items():
        insist(file_sha(BASELINE / name) == digest, "original FIX02 bytes differ")
    staged = {name: row["sha256"] for name, row in baseline["dependency_copies"].items()}
    insist(all(observed["upstream/" + path] == pin for path, pin in staged.items()) and len(staged) == 37,
           "upstream code must be the unmodified pinned bytes")
    revised = [name for name, pin in baseline["copied_fix02"].items() if observed["amendment01/" + name] != pin]
    insist(set(revised) == {"coordinator.py", "same_arm.py", "workflow.py"}, "unexpected FIX02 changes")
    changes = {}
    diff = []
    for name in sorted(observed):
        if not name.endswith(".py") or name.startswith("upstream/"):
            continue
        has_base = name.startswith("amendment01/") and Path(name).name in baseline["copied_fix02"]
        previous = (BASELINE / Path(name).name) if has_base else None
        if previous is not None and Path(name).name not in revised:
            continue
        new = ROOT / name
        changes[name] = {"before": file_sha(previous) if previous else None, "after": observed[name]}
        diff.extend(difflib.unified_diff(
            previous.read_text(encoding="utf-8").splitlines(keepends=True) if previous else [],
            new.read_text(encoding="utf-8").splitlines(keepends=True),
            fromfile=("FIX02/" + name) if previous else "/dev/null", tofile="real_entry_01/" + name))
    return observed, staged, changes, "".join(diff).encode("utf-8")


def lock():
    frozen = read_json(BINDING / "frozen_requests.json")
    plan_path = BINDING / "acceptance_plan.json"
    insist(file_sha(plan_path) == frozen["plan_sha256"], "frozen plan does not match")
    plan = read_json(plan_path)
    target = checked_target(frozen, plan)
    observed, staged, changes, diff = checked_sources(frozen, plan)
    probe = read_json(ROOT / "records/target_supplement.json")
    receipts = {
        "default_python": raw_logging(5129, probe["read_only_probe_sha256"]),
        "original_B7_python": raw_logging(5130, "9cb8479db55db8ea3d992334e2f3ccec2c3b8073bfbb4a6d3d8834fd9dd6d470"),
        "target_run": raw_logging(5132, frozen["run_sha256"]),
        "target_readback": raw_logging(5133, frozen["evidence_readback_sha256"]),
    }
    draft = read_json(ROOT / "DRAFT_CANDIDATES_AND_ACCESS.json")
    reference = (T5 / "cl765_cl417_my_terminal_and_handoff/GATE_CL767_CL765_MY_TERMINAL_ORIGINALS.md").read_text(encoding="utf-8")
    my = draft["first_pair"]["M_Y"]
    insist(all(my[key] in reference for key in ("historical_terminal_metadata_sha256", "historical_run_record_sha256",
                                               "historical_lineage_file_sha256"))
           and all(draft["first_pair"][a]["checkpoint_sha256"] is None for a in ("M_X", "M_Y")),
           "dormant template provenance changed or claims real checkpoint bytes")
    diff_sha = immutable_write(ROOT / "SOURCE_DIFF_REAL_ENTRY_01.patch", diff)
    info = {"scope": "CL770 original CPU functions, generated-only target rehearsal",
            "report_publication_authority": None, "script": "entry.py", "target": plan["target"],
            "dispatch_sha256": plan["dispatch_sha256"], "supplement_sha256": plan["supplement_sha256"],
            "original_input_binding_sha256": file_sha(ROOT / "records/input_bindings.json"),
            "frozen_requests_sha256": file_sha(BINDING / "frozen_requests.json"),
            "transport_source_sha256": file_sha(ROOT / "target_transport.py"), **target,
            "outbound": frozen, "ssh_receipts": receipts, "source_diff_sha256": diff_sha,
            "changed_or_new_entry_sources": changes, "unchanged_original_dependencies": staged,
            "target_payload_files": observed}
    data = immutable_write(ROOT / "IMPLEMENTATION_LOCK_REAL_ENTRY_01.json", json_bytes(info))
    print(json.dumps({"result": "PASS", "lock_sha256": data, "diff_sha256": diff_sha, **target}, sort_keys=True))


def gate_receipt(document):
    wanted = file_sha(document)
    for has_suffix in ("_2", "_3", ""):
        path = document.parent / ("CLAIMS_" + document.stem + has_suffix + ".txt")
        if not path.is_file():
            continue
        rows = path.read_text(encoding="utf-8").splitlines()
        if rows[-1] == "RESULT: PASS" and "draft sha256 after fill: " + wanted in rows:
            return path
    raise ValueError("missing final PASS for " + document.name)


def handoff():
    names = ["IMPLEMENTATION_LOCK_REAL_ENTRY_01.json", "SOURCE_DIFF_REAL_ENTRY_01.patch",
             "DRAFT_CANDIDATES_AND_ACCESS.json", "records/local_scope.jsonl", "records/scope_summary.json",
             "records/verify_delivery.stdout.txt", "records/input_bindings.json", "records/target_supplement.json"]
    names += ["records/cpu_20261202_r01_binding/" + name for name in (
        "acceptance_plan.json", "frozen_requests.json", "verified_readback.json",
        "raw_target/target_acceptance/summary.json", "raw_target/target_acceptance/first_pair_invariance.json")]
    files = {name: file_sha(ROOT / name) for name in names}
    for name in DOCS:
        document = ROOT / name
        receipt = gate_receipt(document)
        files[name] = file_sha(document)
        files[receipt.name] = file_sha(receipt)
    output = ROOT / "DELIVERY_MANIFEST_REAL_ENTRY_01.json"
    digest = immutable_write(output, json_bytes({"scope": "target CPU PASS and formal assessment drafts", "files": files}))
    print(json.dumps({"result": "PASS", "manifest_sha256": digest, "documents": len(DOCS), "file_count": len(files),
                      "report_sha256": files[DOCS[-1]]}, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("lock", "handoff"))
    args = parser.parse_args()
    (lock if args.action == "lock" else handoff)()
