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
 "740": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_ENTRY_FIX_29Q5.md",
  "263c0758a79c20baa70d7f6c4ce6409cbf893f3dbe5d4a567f0ca9e58ca66ab2"
 ],
 "741": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_ENTRY_FIX_29Q5.txt",
  "d2bb81bb4186a7a79408d639f9bc323d8c508cd86357143617157755aaa5db94"
 ]
}
self_pin()
lines=ticket(740,741)
for j,x in enumerate(lines,1):print(j,x)
self_pin()
print('RECEIPT AND ORDER VERIFIED')
