from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

doc=pair(A/'DECIDE_G_WF_PLAN_HEADER_28G.md','7ae9c7028575ba9834840f921c0c7203f6d762062031cf68cc597c7dfadc6570','fd5405b853eb91b506d7550a95da9cf98b16d1f92c38e4d85ae0572d5a0d0aa9')
for i,line in enumerate(doc,1):print('order',i,line)
orig=read(D/'PLAN_G_WF.md','4bc17895e180fc64b7db4b83abcef3dfbd72811571365008a42ecd42ae100417')
log=read(R/'gate_plan_g_wf.txt','0472b2d366df9710029069b1627590341c1d420c4f3cdcebf3a71a5b0fb88408')
r=(D/'CLAIMS_PLAN_G_WF.txt').read_bytes()
print('prior receipt SHA256',hashlib.sha256(r).hexdigest())
lines=r.decode('utf-8-sig').splitlines()
ck('old tail',lines[-1],'RESULT: REFUSE')
ck('old flag',[s for s in lines if s.startswith('line ')],['line 18: expectation without claim tag: '+orig[17]])
ck('old header',orig[17],'|性质及来源|必须通过的自造例或静核|单项变化与预期|')
ck('first check output exists',(R/'check_g_wf.txt').exists(),False)
print('RESULT: PASS')
