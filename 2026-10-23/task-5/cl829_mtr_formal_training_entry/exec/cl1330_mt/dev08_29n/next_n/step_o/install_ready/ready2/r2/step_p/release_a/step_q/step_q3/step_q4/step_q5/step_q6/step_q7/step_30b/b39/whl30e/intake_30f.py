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
 "1043": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRODUCTION_HANDOVER_30F.md",
  "6c5587aec71c126747ae70da238b77fd8ba88714fcfb02888d1cbef5d744512d"
 ],
 "1044": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRODUCTION_HANDOVER_30F.txt",
  "3b9e4cef5cd1480a808925b67fc1dead4689946103950dcd498e64025caa6826"
 ]
}
self_pin()
lines=ticket(1043,1044)
wanted=set()
for n,x in enumerate(lines,1):
    if n<=4 or x.startswith(('第三','三、','3.','3、')) or (x and not x.startswith('C') and not x.startswith(('第一','第二','第四','第五','第六','第七','第八','SUPERSEDED','```'))):
        print(n,x)
        wanted.update(re.findall(r'\[C([0-9]+)\]',x))
for n,x in enumerate(lines,1):
    if x.startswith('C') and x.split(' ')[0][1:] in wanted:print(n,x)
self_pin()
