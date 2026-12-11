from pathlib import Path
from hashlib import sha256
d = Path(__file__).resolve().parents[1]
name = "SUPPLEMENT_01_CL833_R2_VERDICT_COUNT"
digest = sha256((d / (name + ".md")).read_bytes()).hexdigest()
expected = "b2b15b9fc444759f3944bfa780a249a4293b0c4de2421a2db0a1d7be1308a5e5"
lines = (d / ("CLAIMS_" + name + "_2.txt")).read_text(encoding="utf-8-sig").splitlines()
print("observed",digest,"expected",expected,"bound", "draft sha256 after fill: " + digest in lines,"expected True","last",lines[-1],"expected RESULT: PASS")
assert digest == expected and "draft sha256 after fill: " + digest in lines and lines[-1] == "RESULT: PASS"
