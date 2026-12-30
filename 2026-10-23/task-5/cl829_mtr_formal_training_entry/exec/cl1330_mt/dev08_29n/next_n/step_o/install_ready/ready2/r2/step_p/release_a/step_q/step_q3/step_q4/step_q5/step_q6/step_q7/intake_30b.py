from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "930": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_PREP_30B.md",
  "b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8"
 ],
 "931": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_PREP_30B.txt",
  "00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e"
 ]
}
self_pin()
for n,l in enumerate(ticket(930,931),1):print(n,l)
self_pin()
