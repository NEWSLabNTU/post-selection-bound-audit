"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5500": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CREATE_AND_MEASURE_29I_r3.md",
  "542f65046bda4f0668b97e1977f55b5846b4a249c82714934cc01346f1c7735a"
 ],
 "C5501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CREATE_AND_MEASURE_29I_r3.txt",
  "9195ab7c464caa1c6f839e25f29552df5f908f5699813d4f82aa97e1a070ea7f"
 ],
 "C5404": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ],
 "C4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C5307": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "C5309": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json",
  "206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5"
 ],
 "C5400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DIR_PREP_29I.md",
  "e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7"
 ],
 "C5401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DIR_PREP_29I.txt",
  "5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5"
 ],
 "C5408": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/accept_dirs.txt",
  "29e718d1fefb22871d39a3a5dfbb09da311603bfc40690cc4741c8d30173fdc3"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_make.txt').open('x',encoding='utf-8') as out:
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
    order=pair('C5500','C5501')
    me()
    import os, ast, datetime
    claims=[s.split(' | ') for s in order if re.match('^C[0-9]+ [|] ',s)]
    eq('order references',len(claims),40)
    eq('unique',len({r[0] for r in claims}),40)
    eq('plans',[(k,t) for k,typ,t in [z for z in claims if z[1]=='plan']],[('C4951','DIRS.P1-P4'),('C4952','DIRS.P1-P6'),('C4953','P06_DISKS_ORDER_29I_r6.P1'),('C4954','LOG.P1-local-only')])
    eq('exec',sorted(r[0] for r in claims if r[1]=='exec'),['C3895','C4230','C4430'])
    eq('sha',sum(r[1]=='sha' for r in claims),33)
    refs=[r for r in claims if r[1] in ('sha','exec')]
    eq('PC references',len([r for r in refs if len(r)==4 and r[2].startswith('T5\\') and '..' not in r[2]]),36)
    stated={r[0]:[r[2][3:].replace('\\','/'),r[3]] for r in refs}
    for a,b in [('C3895','C3895'),('C1800','C1800'),('C4038','C4802'),('C4360','C5309'),('C4362','C5307'),('C4402','C5400'),('C4403','C5401'),('C4430','C5404'),('C4230','C4230'),('C4444','C5408')]:
        eq('pinned '+a,stated[a],pins[b])
    pins.update(stated)
    for k in stated:raw(k)
    pair('C4402','C4403')
    pair('C4441','C4442')
    pair('C4431','C4432')
    prior=pair('C4245','C4246')
    eq('prior channel',lines('C4411')[-1],'ACCEPTED_CHECK 25')
    eq('coordinator checklist',lines('C4438')[-1],'ACCEPTED_CHECK 35')
    done=lines('C4444')
    eq('test status',done[-1],'RESULT: PASS')
    eq('test count',sum('exit/state/phase/made/verified observed' in a for a in done),18)
    for k in ['C4441','C4442','C4443','C4430']:
        eq('test trace '+k,any('observed '+pins[k][1]+' expected '+pins[k][1] in l for l in done),True)
    eq('wrapper',pins['C3895'][0],'cl131_post_seed2_tools/phase_b/ssh_log.py')
    eq('original account',"'thsxw@' + a.host" in raw('C3895').decode(),True)
    eq('r3 and r6',all(x in order[3] for x in ('10.4.42.241','--timeout 90')) and '--script C4230 --timeout 90' in prior[4],True)
    cfg=json.loads(raw('C4807'))['branches']
    paths=dict(cfg['disks']['parents'],control=cfg['disks']['control'])
    before=json.loads(raw('C4360'))
    eq('source',(before['n'],before['host'],before['rc'],before['stdout_sha256']),(12771,'10.4.42.241',0,pins['C4362'][1]))
    before=json.loads(raw('C4362'))['results']
    eq('software',before['software'],dict(at=None,matched=25,state='ALL_LISTED_MATCH'))
    req=raw('C4430').decode('ascii')
    first=ast.parse(req.split(" -c '\n",1)[1][:-2])
    plan=ast.literal_eval(first.body[1].value)
    eq('identity routes',[r[0] for r in plan],['home','evo','control'])
    eq('five levels',[len(r[2]) for r in plan],[1,2,2])
    for role,base,tail,anchor in plan:
        eq(role+' position',('/'+'/'.join(base+tail),before[role]['depth'],before[role]['state'],before[role]['wx'] is True,tuple(before[role]['anchor'])==anchor),(paths[role],len(base),'MISSING',True,True))
    eq('exact writes',['/'+'/'.join(base+tail[:i]) for _,base,tail,_ in plan for i in range(1,len(tail)+1)],[s.split(' | ')[-1] for s in order if s.startswith('WRITE | 241 | ')])
    eq('read anchors',['/'+'/'.join(base) for _,base,_,_ in plan],[s.split(' | ')[-1] for s in order[14:17]])
    eq('exec paths',[s.split(' | ')[-1][3:].replace('\\','/') for s in order if s.startswith('RUN | ')],[pins[k][0] for k in ['C4230','C4430','C3895']])
    head="nvidia-smi --help >/dev/null 2>&1 || exit $?\nexport CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1\nexec "+cfg['runtime_observed']['interpreter']+" -IBS -X utf8 -c '\n"
    eq('shell envelopes',req.startswith(head) and raw('C4230').startswith(head.encode()),True)
    eq('two rounds','interval_s=1, io=None' in raw('C4230').decode(),True)
    eq('T5',Path.cwd(),T)
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('channel',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[p.name for p in home.iterdir() if p.is_dir()]
    eq('prior number seen','12772_10.4.42.241' in names,True)
    eq('later 241 entries',[p for p in names if p.endswith('_10.4.42.241') and p.split('_')[0].isdigit() and int(p.split('_')[0])>12772],[])
    next_no=len(names)+1
    eq('next name unused',('%04d_10.4.42.241'%next_no) not in names,True)
    log('number from names only, next',next_no)
    eq('prior occupation',any((W/'records'/f).exists() for f in ('return_make.txt','return_measure.txt','check_make.txt','check_measure.txt')),False)
    raw('C3895')
    raw('C4430')
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    log('PC Taipei',now.isoformat())
    eq('within order',datetime.datetime.fromisoformat('2026-12-29T10:21:00+08:00')<=now<datetime.datetime.fromisoformat('2026-12-29T11:00:00+08:00'),True)
    log('command',r'python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DIRS_29I.sh --timeout 90')
    me()
    log('RESULT: PASS')
print('P06 r3 step0 first, PC only, no send')
