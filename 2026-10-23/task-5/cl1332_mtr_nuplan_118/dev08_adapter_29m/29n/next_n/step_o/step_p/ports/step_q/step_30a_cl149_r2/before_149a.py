from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    from datetime import datetime,timezone,timedelta
    p={
     "C3200": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CL149_INSTALL_30A.md",
      "9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc"
     ],
     "C3201": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CL149_INSTALL_30A.txt",
      "23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d"
     ],
     "C3212": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/PLAN_ENV149.md",
      "106498f7b4f5711aec44cb45883d3c9b01e5d0453124ad69cf456a0865a75162"
     ],
     "C3213": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_PLAN_ENV149.txt",
      "70bb891f68d0f5516011a83122876330a5d011e51cc13d7fb687a594acd75f43"
     ],
     "C3216": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/prep_r2149.txt",
      "696364a62b7c21e9026dfcafb7d4b6a959e9054388cbc0d05e1364114096c9ea"
     ],
     "C3218": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/rehearse_149a.py",
      "a8cb16c3110a77024659ee800385b15aa3b20e73e86f351404bf4150f2256662"
     ],
     "C3219": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/receive_149a.py",
      "fcffd83b795fb5fcd687124add9ef15f0de0c729b5cabc25fa67758537763b4b"
     ],
     "C3221": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/rehearse_149a.txt",
      "435ef198a7667f837aa1bc9218a04d0caf6cedd84b2634a2a0f774c2287ce8c8"
     ],
     "C877": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INSTALL_CL149_7.sh",
      "6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e"
     ],
     "C878": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/EXPECTED_7.txt",
      "e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C7936": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
      "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
     ],
     "C7937": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
      "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
     ]
    }
    for a,b in [('C3200','C3201'),('C3212','C3213')]:
        pair(T/p[a][0],p[a][1],p[b][1])
    f={k:pin(T/x,h) for k,(x,h) in p.items()}
    eq('full POSIX rehearsal',f['C3221'].decode().splitlines()[-1],'RESULT: PASS')
    eq('verified new time origin',b'HANDOFF 33771 2026-12-30T02:44:36.557Z function_call_output' in f['C3216'],True)
    eq('command','python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+str(T/p['C877'][0])+' --timeout 90',r"python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\INSTALL_CL149_7.sh --timeout 90")
    eq('workdir',Path.cwd(),T)
    names=[x.name for x in ((T/p['C7189'][0]).parent/'ssh_log').iterdir() if x.is_dir()]
    eq('exclusive wrapper next directory number',len(names)+1,12874)
    eq('previous maximum',max(int(x.split('_')[0]) for x in names if re.match(r'^\d+_',x)),12873)
    eq('own terminal unissued',(Z/'issued_149a.json').exists(),False)
    s=datetime.fromisoformat('2026-12-30T10:44:36.557+08:00')
    now=datetime.now(timezone(timedelta(hours=8)))
    log('actual PC now',now.isoformat(),'expected',s.isoformat(),(s+timedelta(hours=1)).isoformat())
    eq('window',s<=now<s+timedelta(hours=1),True)
    eq('wrapper last',sha((T/p['C7189'][0]).read_bytes()),p['C7189'][1])
    eq('request last',sha((T/p['C877'][0]).read_bytes()),p['C877'][1])
    log('SUMMARY One CL149 under renewed allocation. No ID call launched here. No simultaneous issue.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
