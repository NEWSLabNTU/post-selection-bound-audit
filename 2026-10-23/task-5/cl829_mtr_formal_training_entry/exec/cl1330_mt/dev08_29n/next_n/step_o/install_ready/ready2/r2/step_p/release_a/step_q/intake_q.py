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
 "601": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_RUNWAY_29Q.md",
  "7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e"
 ],
 "602": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_RUNWAY_29Q.txt",
  "96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84"
 ]
}
self_pin()
lines=ticket(601,602)
take=True
for j,line in enumerate(lines,1):
    if line.startswith('```'):
        break
    k=re.match(r'^(\d+)[.、 ]',line)
    if k:
        take=k[1]=='5'
    if take or re.match(r'^(共同|本次|共用|各岗|交付|范围|台北|共通|本单|中文|限本机|同岗|第零步|通用|统一|所有|其余)',line):
        print(j,line)
self_pin()
print('RECEIPT AND ORDER VERIFIED')
