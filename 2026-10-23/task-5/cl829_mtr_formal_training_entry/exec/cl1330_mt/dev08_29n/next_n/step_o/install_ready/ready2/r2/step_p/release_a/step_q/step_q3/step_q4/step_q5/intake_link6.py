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
 "800": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_LINK_29Q6.md",
  "d9cbe60ee4892f7b6f3cee0ba2287b7ea1881c38f13a3c2260ed71642daee520"
 ],
 "801": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_LINK_29Q6.txt",
  "00d1723c367b541329592fd06a35aa4b57c1643b230dc22efe121840936d24d9"
 ]
}
self_pin()
for n,x in enumerate(ticket(800,801),1):
    print(n,x)
self_pin()
print('RECEIPT AND ORDER VERIFIED')
