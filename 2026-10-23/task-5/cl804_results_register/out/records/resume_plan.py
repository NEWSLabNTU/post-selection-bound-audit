"""Apply and verify the authorized citation-only edit, keeping both originals."""
import hashlib
import json
from pathlib import Path

out = Path(__file__).resolve().parents[1]
def sha(b):
    return hashlib.sha256(b).hexdigest()
def put(p, b):
    with p.open("xb") as f:
        f.write(b)
first = out / "ACCEPTANCE_PLAN.md"
receipt = out / "CLAIMS_ACCEPTANCE_PLAN.txt"
old = first.read_bytes()
refused = receipt.read_bytes()
assert sha(old) == "6f8f909af7861eeca3f132ee816d5cb81dae3e89810af4d77d8f8ba1d9200520"
assert sha(refused) == "74ae71f0dabf4fafdb77a092df8791404663dd438f0c04931949e6ebb93c8f4d"
lines = old.splitlines(keepends=True)
needle = "保存首次证据并停止。".encode()
assert lines[19].count(needle) == 1
lines[19] = lines[19].replace(needle, needle + b"[C01]")
p = out / "ACCEPTANCE_PLAN_r2.md"
put(p, b"".join(lines))
actual = p.read_bytes().splitlines(keepends=True)
assert [i for i, (x, y) in enumerate(zip(old.splitlines(True),actual),1) if x != y] == [20]
assert b"".join(actual).replace(needle+b"[C01]",needle,1) == old
assert first.read_bytes() == old and receipt.read_bytes() == refused
runner = out / "records/phase_a.py"
new = runner.read_bytes().replace(b'"ACCEPTANCE_PLAN.md"',b'"ACCEPTANCE_PLAN_r2.md"').replace(b'"records/phase_a.py"',b'"records/phase_a_r2.py"')
put(runner.with_name("phase_a_r2.py"),new)
result = {"change":"Inserted five ASCII bytes [C01] on line 20. Reversal reproduces v1 byte for byte.",
          "original_sha256":sha(old),"original_refusal_sha256":sha(refused),"revision_sha256":sha(p.read_bytes()),
          "runner_change":"Record the revised plan and runner names in A_before and A_after."}
put(out / "records/plan_revision.json",json.dumps(result,indent=2).encode())
print(json.dumps(result))

