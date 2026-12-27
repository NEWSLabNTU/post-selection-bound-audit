from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
docs={"C1400":["cl_mainline_coord_resume_20261226\\takeover\\START_INVENTORY_S_CG_20261227.md","966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa"],"C1401":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_START_INVENTORY_S_CG_20261227.txt","af75a58615e570aa19115638099d882aca359603be22b2fc6e6f75638b90d14a"],"C1402":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md","cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c"],"C1403":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SAME_SCOPE_R2_20261227.txt","643ce283d920a4a7f728b639ebb92bdb2015d216ec86a5f7a5d675f192ac630b"]}

for i in (1401,1403):
    f,h=docs['C'+str(i)]
    p=root/f
    ck(f+' present',p.is_file(),True)
    data=p.read_bytes()
    ck(f,sha(data),h)
    lines=data.decode('utf-8-sig').splitlines()
    ck('ending',lines[-1],'RESULT: PASS')
    ck('after-fill',lines[1],'draft sha256 after fill: '+docs['C'+str(i-1)][1])
for i in (1400,1402):
    f,h=docs['C'+str(i)]
    b=(root/f).read_bytes()
    ck(f,sha(b),h)
    for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
