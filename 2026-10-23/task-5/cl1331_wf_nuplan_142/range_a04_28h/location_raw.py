"""Self-tool location diagnostic: print raw source lines and the disputed path status."""
from pathlib import Path

here = Path(__file__).resolve().parents[2]
probe = here / "cl958_reviewer_tools_v6/r3/handover_digest.py"
print("probe", probe, "is_file", probe.is_file())
for src in (here / "cl635_skills_release_active/ENVIRONMENT.md",
            here / "cl958_reviewer_tools_v6/r3/gate_all.py"):
    print("source", src, "is_file", src.is_file())
    if src.is_file():
        for n, line in enumerate(src.read_text(encoding="utf-8-sig").splitlines(), 1):
            if any(k in line.lower() for k in ("handover_digest", "gate_all", "cl958", "commit_gate")):
                print(n, line)
