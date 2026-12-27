from pathlib import Path
import hashlib
import re
import json

root = Path(__file__).resolve().parents[3]
g = root / "cl1114_dispatch_reader_stage_h_main_read_rest_and_mtr"
doc = g / "DISPATCH_CL1114_READER_STAGE_H_MAIN_READ_REST_AND_MTR.md"
receipt = (g / ("CLAIMS_" + doc.stem + ".txt")).read_text("utf-8-sig")
def check(i, observed, expected):
    print(i, "observed", observed, "expected", expected)
    assert observed == expected

check("receipt", receipt.splitlines()[-1], "RESULT: PASS")
check("dispatch", hashlib.sha256(doc.read_bytes()).hexdigest(), re.search(r"after fill: (\w{64})", receipt)[1])
for row in doc.read_text("utf-8-sig").splitlines():
    if not re.match(r"C\d+ \| \w+ \| T5", row):
        continue
    key, kind, name, value, *rest = row.split(" | ")
    data = (root / name[3:]).read_bytes()
    print(key, name)
    if kind == "output":
        check(key, len(re.findall(value[6:],data.decode("utf-8-sig").replace("\r\n","\n"),re.M)), int(rest[0].split()[-1]))
    elif rest:
        check(key, json.loads(rest[0][9:]) in data.decode("utf-8-sig").splitlines()[int(value)-1], True)
    else:
        check(key, hashlib.sha256(data).hexdigest(), value)

print("STEP0 CLAIM REFERENCES PASS")
