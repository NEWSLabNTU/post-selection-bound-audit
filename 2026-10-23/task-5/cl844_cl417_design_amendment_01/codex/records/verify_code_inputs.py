"""Verify dispatch bindings and inventory explicitly authorized review code."""
import hashlib
import json
import re
from pathlib import Path
root = Path(__file__).resolve().parents[3]
dispatch = root / "cl844_cl417_design_amendment_01/DISPATCH_CL844_CODE_REVIEW.md"
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
expected = "777eff2ada65ffd618c9dcc87b7309bb911cf1014eccefcc8b2f8b1bd0144ae7"
assert sha(dispatch) == expected
print("DISPATCH MATCH", expected)
for row in dispatch.read_text(encoding="utf8").splitlines():
    if re.match(r"C\d+ \| sha \| ", row):
        key, _, relative, expected = row.split(" | ")
        path = root / relative.removeprefix("T5\\")
        observed = sha(path)
        print(key, str(path.relative_to(root)), "observed", observed, "expected", expected, "MATCH" if observed == expected else "MISMATCH")
        assert observed == expected
base = root / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval"
for path in sorted(base.iterdir()):
    if path.is_file() and path.suffix in (".py", ".md"):
        print("INVENTORY", path.name, "lines", len(path.read_text(encoding="utf8").splitlines()), "sha256", sha(path))
extra = [
"cl826_cl417_pc_train_scoring/run_01/verify_cl826_p6.py",
"cl826_cl417_pc_train_scoring/gate_recompute/recompute.stdout.txt",
"cl826_cl417_pc_train_scoring/gate_recompute/estimate.stdout.txt",
"cl844_cl417_design_amendment_01/codex/records/verify_review.py",
"cl844_cl417_design_amendment_01/codex/records/verification.txt",
"cl826_cl417_pc_train_scoring/GATE_CL826_TRAIN_POSITIVE_CONTROL.md"]
for relative in extra:
    print("EXTRA", relative, sha(root / relative))
print("RESULT: PASS")

