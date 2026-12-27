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

pairs=[[["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DECISION_MTR_PC_INSPECT_COUNT_20261227.txt","9cb4f5ae5bd03006ff31e988414aeb9d107354b3192d1b9f013f85876ed50e30"],["cl_mainline_coord_resume_20261226\\takeover\\DECISION_MTR_PC_INSPECT_COUNT_20261227.md","9f4f5212d04fd428e5803c273e9c3e6dbbe03595b5cb304b7026be5b671423bf"]],[["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_VISIT_AUTH_20261227.txt","923af945158e9adf82fb173c64eeafacda31f266273273c6e2aad65e6c5988dc"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_VISIT_AUTH_20261227.md","bd00e9d00f65fca3f441344b26763ae52660715fe1c6c2ccf963b3b62f74061a"]]]
for (cf,ch),(df,dh) in pairs:
    ck(cf,(root/cf).is_file(),True)
    c=(root/cf).read_bytes()
    ck('proof',sha(c),ch)
    ck('last',c.splitlines()[-1],b'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in c.decode('utf-8-sig').splitlines() if x.lower().startswith('draft sha256 after fill:')], [dh])
    ck(df,(root/df).is_file(),True)
    d=(root/df).read_bytes()
    ck('dispatch',sha(d),dh)
    if df==pairs[0][1][0]:
        for i,line in enumerate(d.decode('utf-8-sig').splitlines(),1):say(i,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
