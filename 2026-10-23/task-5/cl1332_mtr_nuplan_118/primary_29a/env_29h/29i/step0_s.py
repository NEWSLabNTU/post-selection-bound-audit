"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5030": [
  "cl_mainline_coord_resume_20261226/takeover/P06_SOFTWARE_ORDER_29I_r2.md",
  "d5900fb74b21034a5b0372bd162e8bdfbe2d15f7e6f9bd29fee7cf6b9706783a"
 ],
 "C5031": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_SOFTWARE_ORDER_29I_r2.txt",
  "ef60cb614b821faeb7726971ff6c64e39a39726df0e8f00d2ee1343d72e1df6e"
 ],
 "C5032": [
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt",
  "4ecf1ce002c233b7230a677d0af90e6931d23abbfbd2345dd2e534fea49f52b7"
 ],
 "C5013": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_SOFTWARE_29I.sh",
  "752c8fe4a3c70596f22cee3f1f38491d500488dac16a9e3c7af9e52e46cc0cfb"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5002": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "C5000": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "C5001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C5014": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/accept_i.py",
  "dbc84934b2bad63b56417019f926da2fd54a587715875d2c38bac39b9de33cc8"
 ],
 "C5015": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_P06_29I.md",
  "ad57ff3b03681b189d94a27c4f0796ed4f619141fe0e2eee025758f4ebc9dbbe"
 ],
 "C5016": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_P06_29I.txt",
  "905a77033fa5b420cc3b0cd443da8d521ae1e46878de7bab7ba0db66861bd2c4"
 ],
 "C5017": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/accept_i.txt",
  "165f58d5053fe48b37e9d60503f8972953027eab068c561f505190c9c2305f1f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_s.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import os,datetime,ast
    order=pair('C5030','C5031')
    me()
    pair('C5000','C5001')
    pair('C5015','C5016')
    for k in ('C27','C1800','C4802','C5002','C5013','C5032','C5014'):raw(k)
    eq('incremental',lines('C5017')[-1],'RESULT: PASS')
    claims=[s.split(' | ') for s in order if re.match('^C[0-9]+ [|] ',s)]
    eq('r2 claims',len(claims),19)
    eq('r2 unique ids',len(set(row[0] for row in claims)),19)
    eq('r2 sha only',all(len(r)==4 and r[1]=='sha' and r[2].startswith('T5\\') and '..' not in r[2] for r in claims),True)
    stated={r[0]:[r[2][3:].replace('\\','/'),r[3]] for r in claims}
    for a,b in [('C27','C27'),('C1800','C1800'),('C4038','C4802'),('C4200','C5002'),('C4222','C5000'),('C4262','C5013'),('C4263','C5014'),('C4265','C5015'),('C4266','C5016'),('C4267','C5017')]:
        eq('r2 '+a,stated[a],pins[b])
    pins.update(stated)
    for k in stated:raw(k)
    eq('wrapper',pins['C3895'][0],'cl131_post_seed2_tools/phase_b/ssh_log.py')
    eq('direct scope',all(x in order[3] for x in ['10.4.42.241','--script C4262 --timeout 90']),True)
    log('scope',order[3])
    log('request',order[4])
    log('coord review last',lines('C4272')[-1])
    request=raw('C4262')
    eq('T5',Path.cwd(),T)
    eq('origin count',request.count(b'P06_29I_241_SOFTWARE_118'),1)
    body=ast.parse(request.decode().split(" -c '\n",1)[1][:-2])
    values={a.targets[0].id:ast.literal_eval(a.value) for a in body.body if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None) in ('python','members','bundle')}
    allowed=[s.split(' | ')[-1] for s in order if s.startswith('READ | 241 | ')]
    eq('covered software names',allowed[2:],[values['bundle']+'/'+x for x in values['members']])
    eq('interpreter',values['python'],allowed[0])
    logroot=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('log dir',logroot.is_dir(),True)
    eq('local log access',os.access(logroot,os.R_OK|os.W_OK),True)
    names=[p.name for p in logroot.iterdir() if p.is_dir()]
    next_no=len(names)+1
    eq('next number available',('%04d_10.4.42.241'%next_no) not in names,True)
    log('number from names only, next',next_no)
    eq('own receipt already claimed',(W/'records/return_software_i.txt').exists(),False)
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    log('PC Taipei',now.isoformat())
    eq('within r2',datetime.datetime.fromisoformat('2026-12-29T09:54:00+08:00')<=now<datetime.datetime.fromisoformat('2026-12-29T10:40:00+08:00'),True)
    log('command',r'python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_SOFTWARE_29I.sh --timeout 90')
    me()
    log('RESULT: PASS')
print('P06 r2 step 0 exclusive PC software attempt reserved, not yet sent')
