"""Static comparison of existing source only. No script execution or import."""
from pathlib import Path
import hashlib, json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
b=Path(__file__).resolve().parents[1]
def sha(x):return hashlib.sha256(x).hexdigest()
def lf(f):return (b/f).read_text(encoding='utf-8-sig')
s=lf("predict_ledger_243_ndpnet_next_progress_DRAFT.py")
# Compare one source-only inverse of the progress change described on L9 of READBACK_NDP07_243_NVME_PREP_20261210.md.
lines=s.splitlines(keepends=True)
base=''.join(lines[:65]+['        for row in rows:\n']+lines[66:112]+lines[114:])
for seed,f,idx in [("06","RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh",10),
                  ("07","RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh",20),
                  ("08","RUN_NDP08_243_FORMAL_CL1017.sh",20)]:
    sh=lf(f)
    target=re.search('[0-9a-f]{64}',sh.splitlines()[idx-1]).group()
    writer=base if seed=='06' else s
    print(seed,"source-only candidate expected",target,"observed",sha(writer.encode()),"match",sha(writer.encode())==target)
    if seed=='06':
        expected=json.loads(lf("NDP06_243_FORMAL_LAUNCH_RECEIPT_20261209.json"))["exact_script_sha256"]
        print(seed,"launcher LF expected",expected,"observed",sha(sh.encode()),"match",sha(sh.encode())==expected)
for i,line in enumerate(lines,1):
    if "db.execute" in line or "sqlite3.connect" in line or "args.output.mkdir" in line:
        print("writer operation",i,line.strip().split("(")[0])
print("No current database identity, file content or custodial authority inferred.")

