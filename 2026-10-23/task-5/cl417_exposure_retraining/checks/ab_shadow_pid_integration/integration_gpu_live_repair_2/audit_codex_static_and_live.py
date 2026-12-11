"""Audit exact current-turn Codex inputs and attach the raw file list."""
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
reader = runpy.run_path(str(HERE.parent / "integration_cpu_repair_1/audit_codex_repair.py"))
audit = reader["main"]
emit = reader["emit"]

def tagged_emit(**row):
    if "scope" in row:
        row["scope"] = "CL417 #2879 CPU static stage and local repair 2/2"
    emit(**row)

audit.__globals__.update(
    START_MARKER="GATE_CL417_JOB_AND_CPU_STATIC_STAGE_R2.md",
    SKILL_MARKER="research-core/SKILL.md",
    AUDIT_NAME=Path(__file__).name,
    emit=tagged_emit,
)
audit()
