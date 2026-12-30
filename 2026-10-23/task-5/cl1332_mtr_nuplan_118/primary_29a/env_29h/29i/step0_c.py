"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5300": [
  "cl_mainline_coord_resume_20261226/takeover/P06_COMPONENTS_29I.md",
  "2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca"
 ],
 "C5301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_COMPONENTS_29I.txt",
  "d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa"
 ],
 "C5302": [
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt",
  "0ff93c0bba3eb695c5c58c69bb44de3df0cbbc3dc45db9f7ccec00ae11762b64"
 ],
 "C5060": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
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
 "C5061": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/verify_paths_i.py",
  "2d9de9e32ce9d3dd5c775a0a460408c0eb418c3043c71d5ef953b84d8629ec68"
 ],
 "C5062": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_PATHS_29I.md",
  "02ec02b3d97527a605a1e329dfc5683e3815a9584517a63f9c1990458b8662cf"
 ],
 "C5063": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_PATHS_29I.txt",
  "64ac286420ea5b27ac2505b2b25b463babb1d8b47bae4d375434a792127cf57c"
 ],
 "C5064": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/verify_paths_i.txt",
  "e467ca5d048fecedb2b684b641696d043b05df591e5b97a76c78da32d84e8cfd"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_c.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C5300','C5301')
    me()
    pair('C5000','C5001')
    pair('C5062','C5063')
    for k in ('C27','C1800','C4802','C5002','C5060','C5302','C5061'):raw(k)
    eq('incremental',lines('C5064')[-1],'RESULT: PASS')
    claims=[s.split(' | ') for s in order if re.match('^C[0-9]+ [|] ',s)]
    eq('components count',len(claims),17)
    eq('unique ids',len(set(row[0] for row in claims)),17)
    eq('sha only',all(len(r)==4 and r[1]=='sha' and r[2].startswith('T5\\') and '..' not in r[2] for r in claims),True)
    stated={r[0]:[r[2][3:].replace('\\','/'),r[3]] for r in claims}
    for a,b in [('C27','C27'),('C1800','C1800'),('C4038','C4802'),('C4200','C5002'),('C4344','C5060'),('C4351','C5302'),('C3895','C3895')]:
        eq('components '+a,stated[a],pins[b])
    pins.update(stated)
    for k in stated:raw(k)
    eq('wrapper',pins['C3895'][0],'cl131_post_seed2_tools/phase_b/ssh_log.py')
    eq('direct scope',all(x in order[3] for x in ['10.4.42.241','--script C4344 --timeout 90']),True)
    log('scope',order[3])
    log('request',order[5])
    log('coord review last',lines('C4351')[-1])
    request=raw('C4344')
    eq('T5',Path.cwd(),T)
    eq('origin count',request.count(b'P06_29I_241_PATHS_MANIFEST_118'),1)
    body=ast.parse(request.decode().split(" -c '\n",1)[1][:-2])
    vals={a.targets[0].id:ast.literal_eval(a.value) for a in body.body if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None) in ('paths','expected','bundle')}
    allowed=[s.split(' | ')[-1] for s in order if s.startswith('READ | 241 | ')]
    eq('routes',allowed[:3],list(vals['paths'].values()))
    eq('interpreter',request.decode().splitlines()[2].split()[1],allowed[3])
    eq('all named files',allowed[4:]==[vals['bundle']+'/'+x for x,h in vals['expected']],True)
    eq('file count',len(vals['expected']),25)
    logroot=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('log dir',logroot.is_dir(),True)
    eq('local log access',os.access(logroot,os.R_OK|os.W_OK),True)
    names=[p.name for p in logroot.iterdir() if p.is_dir()]
    next_no=len(names)+1
    eq('next number available',('%04d_10.4.42.241'%next_no) not in names,True)
    log('number from names only, next',next_no)
    eq('own receipt already claimed',(W/'records/return_paths_i.txt').exists(),False)
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    log('PC Taipei',now.isoformat())
    eq('within order',datetime.datetime.fromisoformat('2026-12-29T10:07:00+08:00')<=now<datetime.datetime.fromisoformat('2026-12-29T10:45:00+08:00'),True)
    log('command',r'python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_PATHS_MANIFEST_29I.sh --timeout 90')
    me()
    log('RESULT: PASS')
print('P06 component order step 0 exclusive PC attempt reserved, not yet sent')
