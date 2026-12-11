"""Record the exact source diff for the two local scanner versions."""

from difflib import unified_diff
from pathlib import Path


records = Path(__file__).resolve().parent
old = "scan_codex_session_04.py"
new = "scan_codex_session_04_r2.py"
diff = unified_diff(
    (records / old).read_text(encoding="utf-8").splitlines(keepends=True),
    (records / new).read_text(encoding="utf-8").splitlines(keepends=True),
    fromfile=old,
    tofile=new,
)
with (records / "SCAN_SOURCE_DIFF_04.diff").open("x", encoding="utf-8", newline="\n") as output:
    output.writelines(diff)
