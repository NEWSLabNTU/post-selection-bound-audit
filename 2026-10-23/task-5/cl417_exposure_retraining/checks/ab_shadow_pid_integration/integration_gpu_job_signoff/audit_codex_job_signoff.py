"""Run the preceding Codex command audit against this turn only."""
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
audit_source = HERE.parent / "integration_cpu_repair_1/audit_codex_repair.py"
audit = runpy.run_path(str(audit_source))
audit_main = audit["main"]
audit_main.__globals__.update(
    START_MARKER="REPORT_CPU_REPAIR_1_AND_GPU_DECISION_2874.md",
    SKILL_MARKER="research-core/SKILL.md",
    AUDIT_NAME=Path(__file__).name,
)
audit_main()
