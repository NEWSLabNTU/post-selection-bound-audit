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
 "730": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_8_INSTALL_29Q5_r3.md",
  "8dce800aa7736a1e5def2943051682ec0af73aa8317fe24c7777cb366bea4329"
 ],
 "731": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_8_INSTALL_29Q5_r3.txt",
  "c9cb2eb9f0fd4c1cb31f9ce9bfd757a1382b5f302b6db58c12528571abf51d2e"
 ]
}
self_pin()
lines=ticket(730,731)
for j,x in enumerate(lines,1):print(j,x)
self_pin()
print('RECEIPT AND ORDER VERIFIED')
