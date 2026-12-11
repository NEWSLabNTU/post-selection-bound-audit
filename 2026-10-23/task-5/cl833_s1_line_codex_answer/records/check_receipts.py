from pathlib import Path
from hashlib import sha256
import sys

root = Path(__file__).resolve().parents[2]
pairs = [
    ("cl833_s1_line_codex_answer/DISPATCH_CL833_CODEX_S1_PASS_LINE_ANSWER_r2.md", "771a15fc846e9be46a488b9c685cc479dc604589b4fc116ce1e5f9d03cb18c5b"),
    ("cl831_s1_line_consultation/CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md", "ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25"),
]
for name, expected in pairs:
    path = root / name
    receipt = path.with_name("CLAIMS_" + path.stem + ".txt")
    print("receipt", receipt.name, "exists", receipt.is_file(), "expected True")
    if not receipt.is_file():
        sys.exit(1)
    lines = receipt.read_text(encoding="utf-8-sig").splitlines()
    digest = sha256(path.read_bytes()).hexdigest()
    matched = [line for line in lines if digest in line.lower()]
    print("digest", digest, "expected", expected, "receipt matches", matched)
    print("last line", lines[-1], "expected RESULT: PASS")
    if digest != expected or not matched or lines[-1] != "RESULT: PASS":
        sys.exit(1)
