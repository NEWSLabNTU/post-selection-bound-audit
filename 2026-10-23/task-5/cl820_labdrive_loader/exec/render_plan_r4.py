import hashlib
import json
import re
from pathlib import Path


root = Path(__file__).resolve().parent
source = root / "ACCEPTANCE_PLAN_r3.md"
text = source.read_text(encoding="utf-8")
text = text.replace("# CL820 acceptance plan r3", "# CL820 acceptance plan r4", 1)
text = text.replace("This revision retains the Windows checker's path-format fix and corrects the receiver script digest in the P4 citation.",
                    "This revision generates the script SHA-256 citations directly from the saved files.")
for earlier, current in (("benchmark_118.py", "benchmark_118.py"),
                         ("check_acceptance_r3.py", "check_acceptance_r4.py"),
                         ("receive_subset_118.py", "receive_subset_118.py")):
    digest = hashlib.sha256((root / current).read_bytes()).hexdigest()
    pattern = re.escape(earlier) + r" SHA-256 ([0-9a-f]+)"
    before = re.findall(pattern, text)
    if len(before) != 1:
        raise ValueError(f"Expected one citation for {earlier}")
    print(json.dumps({"script": current, "old_text_digest": before[0], "old_length": len(before[0]),
                      "file_sha256": digest, "expected_length": 64}))
    text = re.sub(pattern, current + " SHA-256 " + digest, text)
output = root / "ACCEPTANCE_PLAN_r4.md"
with output.open("x", encoding="utf-8", newline="\n") as stream:
    stream.write(text)
print(json.dumps({"path": str(output), "sha256": hashlib.sha256(output.read_bytes()).hexdigest()}))
