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
import json
self_pin()
calls=(D/"records/calls_q.json").read_bytes()
ck("calls",sha(calls),sys.argv[2])
ledger=json.loads(calls)
print("references",list(ledger['references']))
print("roles",ledger['roles'])
print("fixed",ledger['fixed'])
print("writes",ledger['writes'])
print("tools",ledger['tools'])
print("event 38",ledger['events'][37])
print("event 36",ledger['events'][35])
print("script lines")
for i,s in enumerate((D/"scan_q.py").read_text("utf-8-sig").splitlines(),1):
    if 'mark(' in s or 'r[' in s or "references" in s:print(i,s)
print("original output tail")
for s in (D/"records/scan_q.txt").read_text("utf-8-sig").splitlines()[-16:]:print(s)
self_pin()
