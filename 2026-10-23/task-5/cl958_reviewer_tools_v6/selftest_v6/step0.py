from hashlib import sha256
from pathlib import Path
import re
import sys

out = Path(__file__).resolve().parents[1]
root = out.parent
dispatch = root / "cl958_dispatch_reviewer_tools_v6/DISPATCH_CL958_REVIEWER_TOOLS_V6_r2.md"
expected = "8d5c3bfaede6c09f2399c3e1a9b8b6f014d81a31bb1e54cfe669730e230b343d"
receipt = dispatch.with_name("CLAIMS_" + dispatch.stem + "_2.txt")
records = out / "records"
records.mkdir(exist_ok=True)
with (records / "step0.txt").open("x", encoding="utf-8") as log:
    def check(label, actual, wanted):
        line = f"{label} | observed {actual} | expected {wanted}"
        print(line)
        print(line, file=log, flush=True)
        return actual == wanted

    digest = sha256(dispatch.read_bytes()).hexdigest()
    receipt_lines = receipt.read_text(encoding="utf-8").splitlines()
    ok = check("dispatch", digest, expected)
    ok &= check(receipt.name, receipt_lines[-1], "RESULT: PASS")
    ok &= check("receipt digest", receipt_lines[1].split()[-1], digest)
    if not ok:
        sys.exit(1)
    for tag, rel, wanted in re.findall(r"(?m)^(C\d+) \| (?:sha|exec) \| T5\\([^|\r\n]+?) \| ([a-f0-9]{64})$", dispatch.read_text(encoding="utf-8")):
        actual = sha256((root / rel).read_bytes()).hexdigest()
        ok &= check(tag + " " + rel, actual, wanted)
    sys.exit(0 if ok else 1)
