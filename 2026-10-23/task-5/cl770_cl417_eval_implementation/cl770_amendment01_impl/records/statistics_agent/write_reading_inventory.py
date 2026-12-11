"""Record the statistics child's exact source-reading scope and preserved first evidence."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
T5 = ROOT.parents[1]
ENTRIES = (
    ("cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py", "premise", "full source",
     "P4 unchanged daily hierarchy and bands, P5 threshold and no-band semantics"),
    ("cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5_reports.py", "premise", "full source",
     "P4 original omit-one and appended-support arithmetic, P6 original identity comparison limits"),
    ("cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md", "premise", "lines 21-103",
     "P4 M2, P5 ordered terminal table, P6 common-support and half-weighted pooling constraints"),
    ("cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md", "premise", "lines 1-58",
     "current S3 and r5 confirmation and interpretation"),
)
EVIDENCE = (
    "ACCEPTANCE_STATISTICS.md", "amendment01/statistics.py", "amendment01/terminal.py",
    "tests/test_statistics.py", "records/statistics_agent/pre_run.json",
    "records/statistics_agent/test.stdout.txt", "records/statistics_agent/test.stderr.txt",
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    rows = []
    for name, role, coverage, supports in ENTRIES:
        path = T5 / name
        rows.append(dict(path=str(path), sha256=sha(path), role=role, read_scope=coverage, supports=supports))
    evidence = {name: sha(ROOT / name) for name in EVIDENCE}
    output = dict(
        source="statistics child command outputs and preserved first acceptance run",
        reading=rows,
        evidence=evidence,
        writes_root=str(ROOT),
        fixture_storage="all synthetic fixtures are in-memory dictionaries constructed by tests/test_statistics.py",
        output_storage=str(ROOT / "records/statistics_agent"),
        temporary_directories_created=0,
        deletions=0,
        remote_calls=0,
        protected_data_opened=0,
        parent_closure=["full frozen design", "complete dispatch and adjacent PASS receipt", "end-to-end integration"],
    )
    destination = ROOT / "records/statistics_agent/SOURCE_READING.json"
    with destination.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(output, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print("STATISTICS_READING_INVENTORY", str(destination), sha(destination))
    print("STATISTICS_FIRST_OUTPUT", evidence["records/statistics_agent/test.stdout.txt"])


if __name__ == "__main__":
    main()
