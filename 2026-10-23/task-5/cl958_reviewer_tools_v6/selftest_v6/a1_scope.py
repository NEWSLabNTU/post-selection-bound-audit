"""Read only the dispatch and the bound shell script. Never resolve a fixture path."""
from pathlib import Path
import re

delivery = Path(__file__).resolve().parents[1]
root = delivery.parent
dispatch = root / "cl958_dispatch_reviewer_tools_v6/DISPATCH_CL958_REVIEWER_TOOLS_V6_r2.md"
script = root / "cl801_reviewer_tools_v5/selftest/run_selftest.sh"
with (delivery / "records/a1_scope.txt").open("x", encoding="utf-8") as record:
    def emit(line):
        print(line)
        print(line, file=record)

    for n, line in enumerate(dispatch.read_text(encoding="utf-8").splitlines(), 1):
        if any(key in line for key in ("先把 commit_gate.py", "受保护路径一律不打开", "A1（不伤 v5）", "停下问的情形")):
            emit(f"dispatch:{n} {line}")
    for n, line in enumerate(script.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("declare -A EXP="):
            cases = re.findall(r"\[([^]]+)\]=\d+", line)
            forbidden = [c for c in cases if re.search("truth|真值|sealed|封存|confirmation|judgement", c, re.I)]
            emit(f"{script.name}:{n} {line}")
            emit(f"declared cases: observed {len(cases)} expected 26")
            emit(f"case names conflicting with unconditional no-open rule: observed {forbidden} expected []")
        if 'cp "$f"' in line:
            emit(f"{script.name}:{n} {line}")
