"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5020": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md",
  "ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"
 ],
 "C5021": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt",
  "a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1"
 ],
 "C5022": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_d.py",
  "fd8be230a40d8d96bf15972459390f93e8d1ad18d0321563d55107f0fec2fb9c"
 ],
 "C5023": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_d.txt",
  "2091a755fe2640e0c1576084196a4d9621472f8a4e096402631e06a58ed1fb04"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4230": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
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
with (W/'records/before_disk.txt').open('x',encoding='utf-8') as out:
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
    import os,datetime
    me()
    pair('C5020','C5021')
    pair('C5015','C5016')
    raw('C5022')
    raw('C5014')
    for k in ('C5023','C5017'):eq(k+' last',lines(k)[-1],'RESULT: PASS')
    wrapper=raw('C3895')
    request=raw('C4230')
    eq('T5',Path.cwd(),T)
    eq('named origin count',request.count(b'P06_29I_241_DISKS_118'),1)
    eq('wrapper flag option absent',b'--allow-term-own' in request,False)
    logroot=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('log dir',logroot.is_dir(),True)
    eq('local log access',os.access(logroot,os.R_OK|os.W_OK),True)
    names=[p.name for p in logroot.iterdir() if p.is_dir()]
    next_no=len(names)+1
    eq('next number available',('%04d_10.4.42.241'%next_no) not in names,True)
    log('number from names only, next',next_no)
    eq('own receipt already claimed',(W/'records/return_disks_i.txt').exists(),False)
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    log('PC Taipei',now.isoformat())
    eq('within r6',datetime.datetime.fromisoformat('2026-12-29T09:51:00+08:00')<=now<datetime.datetime.fromisoformat('2026-12-29T10:20:00+08:00'),True)
    log('command',r'python -B cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh --timeout 90')
    me()
    log('RESULT: PASS')
print('exclusive PC attempt reserved, not yet sent')
