"""Compares every sha / exec / line claim of a received file with the files on this PC.   usage: python -I -B check_bound.py FILE.md"""
import hashlib
import sys
from pathlib import Path
T5, bad, n = Path("D:/Codex/2026-10-23/task-5"), 0, 0
text = Path(sys.argv[1]).read_text(encoding="utf-8")
for x in text.split("```claims\n")[1].split("```")[0].splitlines():
    f = [a.strip() for a in x.split(" | ")]
    if f[1] in ("sha", "exec"):
        ok = hashlib.sha256((T5 / f[2][3:].replace("\\", "/")).read_bytes()).hexdigest() == f[3]
    elif f[1] == "line":
        ok = f[4][len('contains "'):-1] in (T5 / f[2][3:].replace("\\", "/")).read_text(encoding="utf-8", errors="replace").splitlines()[int(f[3]) - 1]
    else:
        continue
    n, bad = n + 1, bad + (not ok)
    print("OK " if ok else "DIFFERS", f[0], f[2].split("\\")[-1])
print("BOUND", n, "differ", bad)
sys.exit(1 if bad else 0)
