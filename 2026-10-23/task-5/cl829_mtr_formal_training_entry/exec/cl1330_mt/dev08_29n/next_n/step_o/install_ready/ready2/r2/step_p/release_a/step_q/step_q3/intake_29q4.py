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
 "680": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_RELEASE_ISOLATED_29Q4.md",
  "b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38"
 ],
 "681": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt",
  "2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2"
 ]
}
self_pin()
lines=ticket(680,681)
for j,x in enumerate(lines,1):print(j,x)
self_pin()
print('RECEIPT AND ORDER VERIFIED')
