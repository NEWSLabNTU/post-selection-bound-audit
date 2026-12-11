"""Recount the saved acceptance and produce the reviewable code lock and diff."""
import difflib
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
PREVIOUS = ROOT.with_name("cl770_amendment01_fix_01")
CHANGED = {"amendment01/evidence.py", "amendment01/workflow.py"}
Q = ("J", "H", "Hdel")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def check(label, observed, expected):
    print(json.dumps({"label": label, "observed": observed, "expected": expected}, sort_keys=True, ensure_ascii=False), flush=True)
    if observed != expected:
        raise ValueError(label)


def save(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, sort_keys=True, ensure_ascii=False, indent=2, allow_nan=False)
        stream.write("\n")


def check_run(record, state, counts):
    root = ROOT / "records" / record
    result = load(root / "RESULTS.json")
    check(record + ":state", result["status"], state)
    check(record + ":before_after", result["before_after_sources_equal"], True)
    check(record + ":pre_run_pin", sha(root / "pre_run.json"), result["pre_run_sha256"])
    check(record + ":exit", [row["rc"] for row in result["results"]], [0] * len(counts))
    for i, (row, count) in enumerate(zip(result["results"], counts)):
        raw = root / f"{i:02d}.stdout.txt"
        err = root / f"{i:02d}.stderr.txt"
        check(record + f":raw_sha:{i}", [sha(raw), sha(err)], [row["stdout_sha256"], row["stderr_sha256"]])
        check(record + f":stderr_bytes:{i}", err.stat().st_size, 0)
        parsed = [json.loads(line[6:]) for line in raw.read_text(encoding="utf-8").splitlines() if line.startswith("CHECK ")]
        differences = [line["label"] for line in parsed if line["expected"] != line["observed"]]
        check(record + f":checks:{i}", len(parsed), count)
        check(record + f":only_declared_mismatches:{i}", differences,
              ["fail_x:registered_terminal"] if record == "baseline_01" else [])
    return root


def summarize_cases(cases):
    expected = {
        "pass": ["available", ["direction_qualified", "precision_not_met", "precision_not_met"]],
        "wait": ["waiting_start", ["provisional"] * 3],
        "fail_x": ["unavailable", ["repeat_unavailable"] * 3],
        "fail_y": ["unavailable", ["repeat_unavailable"] * 3],
        "no_support": ["unavailable", ["repeat_unavailable"] * 3],
        "mixed": ["integrity_stop", None],
        "first_fail": ["pending", None],
    }
    result = {}
    for name, want in expected.items():
        case = cases / name
        report_path = case / "terminal_report.json"
        cli = load(case / "cli.stdout.txt")
        if report_path.is_file():
            report = load(report_path)
            entries = [report["metrics"][metric]["main_statement"] for metric in Q]
            actual = [report["provenance"]["second_state"], [entry["branch"] for entry in entries]]
        else:
            report, entries = None, None
            actual = [cli["status"], None]
        check(name + ":from_raw_terminal_or_cli", actual, want)
        result[name] = {"cli": cli, "state": actual[0], "branches": dict(zip(Q, actual[1])) if entries else None,
                        "reason_by_Q": dict(zip(Q, [entry["reason"] for entry in entries])) if entries else None,
                        "report": report_path.relative_to(ROOT).as_posix() if report is not None else None,
                        "first_trigger": (case / "trigger_control/decision.json").relative_to(ROOT).as_posix()
                        if (case / "trigger_control/decision.json").is_file() else None}
    return result


def main():
    red = check_run("baseline_01", "BASELINE_REPRODUCED", [32])
    green = check_run("acceptance_01", "PASS", [210, 28])
    check("baseline_check_count", load(red / "cases/RESULTS.json")["checks"], 31)
    check("accepted_normal_entry_check_count", load(green / "cases/RESULTS.json")["checks"], 210)
    check("accepted_evidence_check_count", load(green / "evidence_cases/RESULTS.json")["checks"], 28)
    old = load(red / "pre_run.json")["files"]
    new = load(green / "pre_run.json")["files"]
    check("only_expected_executable_bytes_changed", sorted(path for path in old if old[path] != new.get(path)), sorted(CHANGED))
    check("current_matches_final_pre_run", {path: sha(ROOT / path) for path in new}, new)
    binding = load(ROOT / "records/input_bindings.json")
    for path in sorted(CHANGED):
        check("retained_baseline:" + path, sha(ROOT / "records/baseline_sources" / Path(path).name), old[path])
    check("prior_delivery_source_matches", sum(sha(PREVIOUS / name) == value for name, value in binding["baseline_sources"].items()),
          len(binding["baseline_sources"]))
    for row in binding["upstream_sources"]:
        check("upstream:" + row["path"], sha(T5 / row["path"]), row["sha256"])
    cases = summarize_cases(green / "cases")
    save(ROOT / "records/EXECUTION_EVIDENCE.json", {
        "baseline": {"outcome": "registered terminal mismatch reproduced", "raw": (red / "00.stdout.txt").relative_to(ROOT).as_posix(),
                     "pre_run_sha256": sha(red / "pre_run.json"), "results_sha256": sha(red / "RESULTS.json")},
        "final": {"normal_cases": cases, "normal_checks": 210, "evidence_regression_checks": 28,
                  "pre_run_sha256": sha(green / "pre_run.json"), "results_sha256": sha(green / "RESULTS.json")},
        "scope": "local synthetic normal CLI; result evidence and whole-file before/after checks are distinct",
    })
    modules = {Path(path).name: value for path, value in new.items() if path.startswith("amendment01/")}
    impl_sha = hashlib.sha256(json.dumps(modules, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    save(ROOT / "IMPLEMENTATION_LOCK_FIX02.json", {
        "implementation_files": modules, "implementation_sha256": impl_sha,
        "entry": {"path": "entry.py", "sha256": new["entry.py"]},
        "synthetic_providers": {path: value for path, value in new.items() if path.startswith("synthetic/")},
        "tests": {path: value for path, value in new.items() if path.startswith("tests/")},
        "changed_production_paths": sorted(CHANGED),
        "original_sources": binding["upstream_sources"],
        "previous_lock_sha256": binding["input_claims"]["C06"]["sha256"],
        "input_bindings_sha256": sha(ROOT / "records/input_bindings.json"),
        "pre_run_sha256": sha(green / "pre_run.json"),
        "final_acceptance_sha256": sha(green / "RESULTS.json"),
        "runtime": {"python": sys.version, "executable": sys.executable},
    })
    with (ROOT / "IMPLEMENTATION_FIX02.diff").open("x", encoding="utf-8", newline="\n") as out:
        for path in [*sorted(CHANGED), "synthetic/provider_fix02.py", "tests/test_fix02_f3_terminal.py", "run_acceptance_fix02.py"]:
            before = (PREVIOUS / path).read_text(encoding="utf-8").splitlines(True) if path in CHANGED else []
            after = (ROOT / path).read_text(encoding="utf-8").splitlines(True)
            out.writelines(difflib.unified_diff(before, after, fromfile="a/" + path if before else "/dev/null", tofile="b/" + path))
    for path in ("records/input_bindings.json", "records/step0.stdout.txt", "records/EXECUTION_EVIDENCE.json",
                 "IMPLEMENTATION_LOCK_FIX02.json", "IMPLEMENTATION_FIX02.diff",
                 "records/baseline_01/RESULTS.json", "records/baseline_01/pre_run.json",
                 "records/acceptance_01/RESULTS.json", "records/acceptance_01/pre_run.json"):
        print("ASSET", path, sha(ROOT / path), flush=True)
    print("FIX02_ASSETS_PASS", len(cases), 210, 28, len(modules), len(binding["upstream_sources"]), flush=True)


if __name__ == "__main__":
    main()
