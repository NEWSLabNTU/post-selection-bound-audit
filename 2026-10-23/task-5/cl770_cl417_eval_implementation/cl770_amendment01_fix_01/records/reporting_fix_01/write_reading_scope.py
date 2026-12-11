"""Record R4 source roles, exact diffs and the child's scoped tool summary."""

from difflib import unified_diff
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
T5 = ROOT.parents[1]
RECORD = ROOT / "records/reporting_fix_01"
OLD = T5 / "cl770_cl417_eval_implementation/cl770_amendment01_impl/amendment01/reporting.py"
GATE = T5 / "cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_impl"
READ = [
    (Path("C:/Users/12254/.codex/skills/research-core/SKILL.md"), "premise", "full text", "research procedure"),
    (GATE / "SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md", "premise", "full text", "R4 required report columns and scope"),
    (GATE / "GATE_CL770_IMPLEMENTATION_r2.md", "premise", "full text", "R4 original omissions and producer/consumer evidence"),
    (T5 / "cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md",
     "premise", "lines 21-108", "M1/M2 descriptive rules and current final report semantics"),
    (T5 / "cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md",
     "premise", "lines 126-208", "D5 support, reporting table, sensitivity rows and explicit first-minus-second"),
    (T5 / "cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md",
     "premise", "lines 1-65", "confirmed version and interpretive limits"),
    (OLD, "premise", "full source", "old report fields preserved by acceptance"),
    (ROOT / "amendment01/statistics.py", "premise", "full source", "unchanged four-support points, bands and jackknife"),
    (ROOT / "amendment01/common.py", "tool", "full source", "IntegrityError and serialization helpers"),
    (T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5_reports.py",
     "premise", "full source", "original sensitivity, placebo and first-minus-second columns"),
    (T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py",
     "premise", "test import pinned path", "unchanged daily arithmetic and registered intervals"),
]
EVIDENCE = [
    "ACCEPTANCE_REPORTING.md", "tests/test_fix_reporting.py",
    "amendment01/reporting.py", "amendment01/reporting_helpers.py",
    "records/reporting_fix_01/pre_run.json", "records/reporting_fix_01/test.stdout.txt",
    "records/reporting_fix_01/test.stderr.txt", "records/reporting_fix_01/REPORT.json",
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, text):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def main():
    previous = OLD.read_text(encoding="utf-8")
    current = (ROOT / "amendment01/reporting.py").read_text(encoding="utf-8")
    diff = "\n".join(unified_diff(previous.splitlines(), current.splitlines(), str(OLD),
                                  "amendment01/reporting.py", lineterm="")) + "\n"
    write(RECORD / "reporting.diff", diff)
    helper = (ROOT / "amendment01/reporting_helpers.py").read_text(encoding="utf-8")
    diff_helper = "\n".join(unified_diff([], helper.splitlines(), "/dev/null",
                                        "amendment01/reporting_helpers.py", lineterm="")) + "\n"
    write(RECORD / "reporting_helpers.diff", diff_helper)
    reading = [dict(path=str(path), sha256=digest(path), role=role, scope=scope, supports=why)
               for path, role, scope, why in READ]
    output = dict(
        source="child's saved exact-source inventory and command-output summary",
        reading=reading,
        acceptance_evidence={name: digest(ROOT / name) for name in EVIDENCE},
        write_root=str(ROOT),
        expected_missing=[
            "The initial parent message omitted the gate directory's gate_cl844 component. Two exact Test-Path probes under the shorter gate_cl770_impl path returned absent before parent supplied the exact path.",
            "A code-only config.py probe within the new authorized root returned absent; no dependency was inferred from it.",
        ],
        tool_events=[
            "Read-only exact file retrieval, source listing by named path, hashing and regex inspection inside the listed source scopes.",
            "One apply_patch formatting attempt with multiple operations on reporting.py was rejected before a write; split helper addition and reporting update then succeeded.",
            "Saved the test and plan, read their digests in tool output, saved pre_run.json, then ran the one synthetic acceptance invocation.",
            "Verified both governing exact-file SHA-256 values and adjacent final PASS receipts.",
            "Generated the complete synthetic report, original stdout/stderr, and these new-root diffs and records.",
        ],
        synthetic_acceptance=dict(checks=452, process_rc=0, first_run_pass=True),
        child_remote_calls=0,
        real_data_opened=0,
        explicit_delete_commands=0,
        source_changes=["amendment01/reporting.py", "amendment01/reporting_helpers.py"],
        untouched_components=["statistics.py", "terminal.py", "original D5", "old implementation root", "coordinator scripts"],
    )
    write(RECORD / "SOURCE_READING_AND_SCOPE.json", json.dumps(output, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    print("REPORTING_READING_SCOPE_PASS", digest(RECORD / "SOURCE_READING_AND_SCOPE.json"))
    print("REPORTING_DIFF", digest(RECORD / "reporting.diff"))
    print("HELPERS_DIFF", digest(RECORD / "reporting_helpers.diff"))


if __name__ == "__main__":
    main()
