"""Verify final saved evidence, immutable inputs and actual operation projection."""
import difflib
import hashlib
import json
import platform
from pathlib import Path
import re
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
OLD = ROOT.with_name("cl770_amendment01_impl")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(label, observed, expected):
    print(json.dumps(dict(label=label, observed=observed, expected=expected), ensure_ascii=False, sort_keys=True), flush=True)
    assert observed == expected, label


def save(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, sort_keys=True, ensure_ascii=False, indent=2, allow_nan=False)
        handle.write("\n")


def main():
    latest = ROOT / "records/parent_acceptance_03"
    results = json.loads((latest / "RESULTS.json").read_bytes())
    check("parent_status", results["status"], "PASS")
    check("all_five_subprocesses", [r["rc"] for r in results["results"]], [0] * 5)
    check("sources_equal_before_after", results["before_after_sources_equal"], True)
    frozen = json.loads((latest / "pre_run.json").read_bytes())["files"]
    check("current_matches_pre_run", all(sha(ROOT / p) == expected for p, expected in frozen.items()), True)
    for i, marker in ((0, "STATISTICS_TERMINAL_PASS"), (1, "EVIDENCE_FIX_PASS"), (2, "REPORTING_FIX_PASS"),
                      (3, "P7_P8_PASS"), (4, "NORMAL_WORKFLOW_PASS 393")):
        check("raw_pass_" + str(i), marker in (latest / f"{i:02d}.stdout.txt").read_text(encoding="utf-8"), True)
        check("empty_stderr_" + str(i), (latest / f"{i:02d}.stderr.txt").stat().st_size, 0)
    old_lock = json.loads((OLD / "IMPLEMENTATION_LOCK_r2.json").read_bytes())
    original = []
    for source in old_lock["original_sources"]:
        observed = sha(T5 / source["path"])
        check("original:" + source["path"], observed, source["sha256"])
        original.append(dict(source, status="MATCH"))
    legacy_manifest = {}
    for line in (OLD / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        legacy_manifest[relative] = expected
    check("old_delivery_unchanged", sum(sha(OLD / path) == expected for path, expected in legacy_manifest.items()), len(legacy_manifest))
    module_files = {path.name: sha(path) for path in sorted((ROOT / "amendment01").glob("*.py"))}
    changed, inherited = [], []
    for name, value in module_files.items():
        (inherited if old_lock["implementation_files"].get(name) == value else changed).append(name)
    lock = dict(implementation_files=module_files, implementation_sha256=hashlib.sha256(
        json.dumps(module_files, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        entry=dict(path="entry.py", sha256=sha(ROOT / "entry.py")),
        synthetic_providers={path.relative_to(ROOT).as_posix(): sha(path) for path in sorted((ROOT / "synthetic").glob("*.py"))},
        tests={path.relative_to(ROOT).as_posix(): sha(path) for path in sorted((ROOT / "tests").glob("*.py"))},
        original_sources=original, inherited_modules=inherited, changed_modules=changed,
        input_bindings_sha256=sha(ROOT / "records/input_bindings.json"),
        final_acceptance_sha256=sha(latest / "RESULTS.json"), pre_run_sha256=sha(latest / "pre_run.json"),
        environment=dict(python=sys.version, executable=sys.executable, numpy=np.__version__, platform=platform.platform()))
    save(ROOT / "IMPLEMENTATION_LOCK_FIX01.json", lock)
    differences = []
    for name in sorted(set(old_lock["implementation_files"]) | set(module_files)):
        prior = (OLD / "amendment01" / name).read_text(encoding="utf-8") if name in old_lock["implementation_files"] else ""
        current = (ROOT / "amendment01" / name).read_text(encoding="utf-8")
        differences.extend(difflib.unified_diff(prior.splitlines(True), current.splitlines(True),
                           fromfile="a/amendment01/" + name if prior else "/dev/null", tofile="b/amendment01/" + name))
    for path in [ROOT / "entry.py", *sorted((ROOT / "synthetic").glob("*.py")), ROOT / "tests/test_fix_workflow.py", ROOT / "tests/fixture_workflow.py"]:
        differences.extend(difflib.unified_diff([], path.read_text(encoding="utf-8").splitlines(True), fromfile="/dev/null",
                                               tofile="b/" + path.relative_to(ROOT).as_posix()))
    with (ROOT / "IMPLEMENTATION_FIX01.diff").open("x", encoding="utf-8", newline="\n") as out:
        out.write("".join(differences))
    scope = []
    commands, changes, remote_delete_hits, outside = [], [], [], []
    for role in ("parent", "evidence", "reporting", "provider"):
        path = ROOT / "records" / ("scope_" + role + ".json")
        projection = json.loads(path.read_bytes())
        scope.append(dict(role=role, path=path.relative_to(ROOT).as_posix(), sha256=sha(path), turn_id=projection["turn_id"]))
        for operation in projection["operations"]:
            if operation["type"] == "commandExecution":
                commands.append(dict(role=role, **operation))
                if re.search(r"(?i)\b(?:Remove-Item|Start-Process|Invoke-Command|Enter-PSSession|ssh|scp|sftp|plink|nvidia-smi)\b", operation["command"]):
                    remote_delete_hits.append(dict(role=role, id=operation["id"], command=operation["command"]))
            elif operation["type"] == "fileChange":
                for item in operation["changes"]:
                    changes.append(dict(role=role, **item))
                    if not Path(item["path"]).resolve().is_relative_to(ROOT):
                        outside.append(dict(role=role, **item))
    check("projected_remote_delete_matches", remote_delete_hits, [])
    check("projected_outside_file_changes", outside, [])
    audit = dict(scope="complete current-turn desktop operation projections through each saved snapshot; later local audit/assets/docs/gates excluded",
                 projections=scope, commands=len(commands), explicit_changes=len(changes), remote_delete_matches=remote_delete_hits,
                 outside_changes=outside, commands_detail=commands, changes_detail=changes,
                 indirect_writes="Bound scripts and saved invocations restrict generated fixtures, processes, receipts and archives to this repair root. This is not whole-host telemetry.")
    save(ROOT / "records/SCOPE_AUDIT.json", audit)
    evidence = dict(status="PASS", stats_checks=142, evidence_checks=28, reporting_checks=452, normal_workflow_checks=393,
                    same_arm=dict(arms=2, windows_per_arm=5, metrics=["J", "H", "Hdel"]),
                    final_record="records/parent_acceptance_03", final_results_sha256=sha(latest / "RESULTS.json"),
                    pre_run_sha256=sha(latest / "pre_run.json"), first_failures=[
                        dict(record="parent_acceptance_01", cause="missing check_time import before first F3/scoring", archive="records/parent_acceptance_01/exact_sources"),
                        dict(record="parent_acceptance_02", cause="JSON known-city list requires set interface at report adapter", archive="records/parent_acceptance_02/exact_sources")],
                    numeric_thresholds_changed=False, tests_or_expected_values_changed=False,
                    baseline_reproduction="records/baseline_reproduction_01.stdout.txt",
                    modules=len(module_files), changed_modules=changed, inherited_modules=inherited, original_sources=len(original),
                    old_delivery_files_checked=len(legacy_manifest), source_identity_limit="Before/after bytes, self-check and loaded operation bytecode witnesses; no claim of continuous host-wide immutability.")
    save(ROOT / "records/DELIVERY_EVIDENCE.json", evidence)
    for path in (ROOT / "IMPLEMENTATION_LOCK_FIX01.json", ROOT / "IMPLEMENTATION_FIX01.diff", ROOT / "records/SCOPE_AUDIT.json",
                 ROOT / "records/DELIVERY_EVIDENCE.json", latest / "RESULTS.json", latest / "pre_run.json"):
        print("ASSET", path.relative_to(ROOT).as_posix(), sha(path), flush=True)
    print("FINAL_ASSETS_PASS", len(module_files), len(original), len(commands), len(changes), flush=True)


if __name__ == "__main__":
    main()
