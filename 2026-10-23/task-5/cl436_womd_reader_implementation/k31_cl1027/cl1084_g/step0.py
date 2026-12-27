from pathlib import Path
import hashlib
import re
import json

root = Path(__file__).resolve().parents[3]
g = root / "cl1084_dispatch_reader_stage_e_dense_real_inputs"
doc = g / "DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md"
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
home = root / "cl993_ndpnet_densetnt_seed08_ledger_criticalpath"
for k in range(20261006,20261009):
    log = home / f"dense_x118/records/s0pre_fetch133_{k}.txt"
    lines = log.read_text("utf-8-sig").splitlines()
    print(log)
    for n,line in enumerate(lines,1):
        if line.startswith(("NOW ","EXIT ","ROWS ","LOCAL_STREAM ","RESULT ")):
            print(n,line)
    exitline = next(l for l in lines if l.startswith("EXIT "))
    path = home / f"dense_s0pre118/rows/s0_rows_{k}.gz"
    check("named path",exitline.split(" LOCAL ")[1].split(" BYTES ")[0],str(path))
    check("size only",path.stat().st_size,int(exitline.split(" BYTES ")[1].split()[0]))
    header = next(l for l in lines if l.startswith("METADATA "))
    m = {k:json.loads(v) for k,v in json.loads(header[9:]).items()}
    check("metadata equals reported",json.loads((path.parent / f"s0_meta_{k}.json").read_bytes())==m,True)
    print("source observed", next(l for l in lines if l.startswith("NOW ")).split(" HOST ")[1].split()[0], "dispatch line 34 says 118")
print("STEP0 SOURCE DESCRIPTION CONFLICT. No compressed payload opened.")
