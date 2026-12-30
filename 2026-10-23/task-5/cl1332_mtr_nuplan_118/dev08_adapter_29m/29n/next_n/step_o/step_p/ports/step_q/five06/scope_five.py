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
    from datetime import datetime, timedelta, timezone
    p={
     "C7012": [
      "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
      "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
     ],
     "C7013": [
      "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
      "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
     ],
     "C7014": [
      "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
      "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
     ],
     "C7015": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
      "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
     ],
     "C7300": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
      "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
     ],
     "C7534": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/HANDOFF_29Q.md",
      "4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4"
     ],
     "C7535": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/CLAIMS_HANDOFF_29Q.txt",
      "3775250d0c5f2e3654967f713c78b3b7d54b8756c597d9c78b1f7b84d15701b7"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C7533": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/INSPECT_CL131_29Q.sh",
      "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
     ],
     "C7169": [
      "cl_mainline_coord_resume_20261226/takeover/MTR_CL131_A_RELEASE_29P.md",
      "de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e"
     ],
     "C7170": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_CL131_A_RELEASE_29P.txt",
      "625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313"
     ],
     "C7020": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
      "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
     ],
     "C7038": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
      "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
     ],
     "C7175": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/HANDOFF_29P.md",
      "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
     ],
     "C7176": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/CLAIMS_HANDOFF_29P.txt",
      "a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3"
     ]
    }
    for k,c in [('C7534','C7535'),('C7169','C7170'),('C7175','C7176'),('C7020','C7038')]:
        s=pair(T/p[k][0],p[k][1],p[c][1])
        for i,line in enumerate(s.splitlines(),1):
            if line.startswith(chr(96)*3+'claims') and k not in ('C7175','C7534'):break
            if ' | ' in line and not any(x in line for x in ('cache_build','model_adapter','native_rows','ledger.py','semantics','PLAN','BASE','29Q','accept','five','CL131','test','inspect','A.tsv','release','expected','ref.')):continue
            log(k,i,line)
    for k in ['C7012','C7013','C7014','C7015','C7300','C7189','C7533']:
        b=pin(T/p[k][0],p[k][1])
        if k=='C7533':
            for i,line in enumerate(b.decode('utf8').splitlines(),1):log(k,i,line)
    eq('bound files',len(p),15)
    eq('LF',b'\r' not in b,True)
    log('absolute',T/p['C7533'][0])
    log('Taipei local clock',datetime.now(timezone(timedelta(hours=8))).isoformat(),'expected within one hour of explicit handoff')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
