from pathlib import Path
import hashlib
import re
import json

root = Path(__file__).resolve().parents[3]
g = root / "cl1036_gate_cl1027_k31_reader_pc"
doc = g / "GATE_CL1036_CL1027_READER_AND_SUPPLEMENT_01_r3.md"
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
    if key=="C34":
        views = json.loads(data)["views"]
        check("prior views equal", views["geometry"]==views["sigmoid"], True)
        check("prior W3", views["geometry"]["W3"]["band"], [0,0])
print("STEP0 PASS")
