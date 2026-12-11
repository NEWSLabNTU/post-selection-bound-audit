import difflib
import hashlib
from pathlib import Path


root = Path(__file__).resolve().parent
with (root / "records" / "local_ast_filter_unified.diff").open("x", encoding="utf-8") as diff:
    for first, second in (("assemble_readback.py", "assemble_readback_r2.py"), ("finalize_cl815.ps1", "finalize_cl815_r2.ps1")):
        before = (root / first).read_text(encoding="utf-8").splitlines(keepends=True)
        after = (root / second).read_text(encoding="utf-8").splitlines(keepends=True)
        diff.writelines(difflib.unified_diff(before, after, fromfile=first, tofile=second))
        for name in (first, second):
            print(hashlib.sha256((root / name).read_bytes()).hexdigest(), root / name)
