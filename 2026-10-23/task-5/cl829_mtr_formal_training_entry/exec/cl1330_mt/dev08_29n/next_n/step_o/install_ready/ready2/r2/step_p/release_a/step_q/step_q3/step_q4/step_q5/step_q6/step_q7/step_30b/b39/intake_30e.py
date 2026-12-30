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
 "1010": [
  "cl_mainline_coord_resume_20261226\\takeover\\DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "1011": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ]
}
self_pin()
for i,x in enumerate(ticket(1010,1011),1): print(i,x)
self_pin()
