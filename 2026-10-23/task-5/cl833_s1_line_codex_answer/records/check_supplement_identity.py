from pathlib import Path
import hashlib
import sys
d = Path(__file__).resolve().parents[1]
target = d / "SUPPLEMENT_01_CL833_R2_VERDICT_COUNT.md"
expected = "9d8af0435b9d89a3303efe4fd570fabc11f29e18c3a350e9e3848f177cd4a1fc"
actual = hashlib.sha256(target.read_bytes()).hexdigest()
print("file:", target.name, "observed:", actual, "expected:", expected)
print("initial receipt lookup: CLAIMS_SUPPLEMENT_01_CL833_R2_VERDICT_COUNT.txt ; observed: Cannot find path ; expected: matching PASS receipt")
for p in sorted(d.glob("*SUPPLEMENT*")):
    print("sibling:", p.name)
    if p.name.startswith("CLAIMS") and p.suffix == ".txt":
        for line in p.read_text(encoding="utf-8-sig").splitlines():
            if "sha256 after fill:" in line or line.startswith("RESULT:"):
                print(line)
sys.exit(int(actual != expected))
