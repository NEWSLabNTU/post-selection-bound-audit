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
 "650": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ASSEMBLY_29Q.md",
  "dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee"
 ],
 "651": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ASSEMBLY_29Q.txt",
  "e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9"
 ]
}
self_pin()
rows=ticket(650,651)
keep=True
refs=set()
for j,line in enumerate(rows,1):
    if line.startswith('```'):break
    k=re.match(r'^(\d+)[.、 ]',line)
    if k:keep=k[1]=='3'
    if keep or re.match(r'^(共同|本次|共用|各岗|交付|范围|台北|共通|本单|沿用|限本机|同岗|第零步|通用|统一|所有|其余)',line):
        print(j,line)
        refs.update(re.findall(r'\[(C\d+)\]',line))
for line in rows:
    if line.split(' ',1)[0] in refs: print(line)
self_pin()
print('RECEIPT AND ORDER VERIFIED')
