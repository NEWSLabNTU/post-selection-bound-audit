from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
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
    from types import ModuleType
    from datetime import datetime,timedelta,timezone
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
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C8170": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/PLAN_ID7_r2.md",
      "dbb9bad8a76b0d38431c331c2d80a43ea2b37893d5eab4088e8c73b5dc80c67e"
     ],
     "C8171": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_PLAN_ID7_r2.txt",
      "7053a4bd5b12ab43e4c028f3aa662480c534f490367b37cb9f3d0d3d6f237939"
     ],
     "C8172": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/accept_id7_r2.txt",
      "9fe114cab842d10c3428d6dc5e5df70adb5d1914bbb16dda88a42bac01255cf8"
     ],
     "C8173": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/accept_id7_r2.py",
      "f462eec3dc7fe8e33b4e8221ebbc1c5bc75331a2bdfd05e2e1e0a0ce5ef9da0b"
     ],
     "C8174": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh",
      "3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"
     ],
     "C8175": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py",
      "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
     ],
     "C8176": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/accept_id7.txt",
      "31caf5c544487bfbfc527a79f2695ee66c2262fd1b6775f9479a172ca466cb78"
     ],
     "C8152": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md",
      "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
     ],
     "C8153": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt",
      "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
     ]
    }
    doc=pair(H/'P06_ID_30A_r2.md','5e940c7dc646e52af55e191a7c23d06c5f672c52a19d12bd7a1ee5801ff72d3d','3b7be6b4e4906973231d41b5ce4476aa0f2e58414b155fffc4780356ccdec0d1')
    cmd='python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh --timeout 90'
    for k,(path,h) in p.items():
        kind='exec' if k in ('C7189','C8174','C8175') else 'sha'
        eq('source in r2 '+k,k+' | '+kind+' | T5\\'+path.replace('/','\\')+' | '+h in doc,True)
    eq('r2 count',len(p),14)
    f={k:pin(T/x,h) for k,(x,h) in p.items()}
    for a,b in [('C8170','C8171'),('C8152','C8153')]:
        pair(T/p[a][0],p[a][1],p[b][1])
    log('C7810 and C7811 plan identifiers only')
    rx=ModuleType('receive_id7')
    exec(compile(f['C8175'],'receive_id7.py','exec'),vars(rx))
    eq('actual r2 command',cmd,rx.COMMAND)
    eq('original r2 command reference',cmd in doc.splitlines()[4],True)
    eq('root',Path.cwd(),T)
    eq('relative path',T/rx.REL,T/p['C8174'][0])
    eq('request',sha(f['C8174']),rx.REQUEST)
    eq('wrapper',sha(f['C7189']),rx.WRAPPER)
    h=pin(T/'cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/check_29l.txt','283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1')
    eq('old evidence',sha(h),rx.HISTORY)
    start='2026-12-30T10:47:55.321+08:00'
    until='2026-12-30T11:47:55.321+08:00'
    first=f['C8176'].decode().splitlines()
    eq('initial preserved',first[106],'NEG C.crlf observed= terminal expected= encoding')
    r=f['C8172'].decode().splitlines()
    eq('rehearsal outcome',r[106],'NEG C.crlf observed= encoding expected= encoding')
    eq('plan coverage',r[165],'SUMMARY ID7 synthetic POS NEG [13, 67] pinned 15 no live input or command')
    eq('pass',r[-1],'RESULT: PASS')
    for j in [0,166]:
        eq('fixed rehearsal sha '+str(j+1),r[j].count(p['C8173'][1]),2)
    bounded=pin(Z/'zero_id30r2.txt','f616aba093133ca53058d7b3f55847002200661291ef71bb8a47f2e7ac4f2519')
    eq('grant timestamp',b'HANDOFF 33887 2026-12-30T02:47:55.321Z function_call_output' in bounded,True)
    cl=pin(T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/receive_149a.txt','5ae8cdca241cf8052caedbb6088ae0920d2a040992eab9d64cd35a4cc2589bda')
    eq('previous returned',cl.decode().splitlines()[-1],'RESULT: PASS')
    old=pin(H/'P06_ID_30A.md','e2c67637cf42c3b395204e3632fa0ab1de1c06dfe28917abe031a23dcc626abf').decode('utf-8-sig')
    log('retired command reference',old.splitlines()[4])
    log('replaced by',doc.splitlines()[4])
    eq('unissued',(Z/'issued_id30.json').exists(),False)
    eq('LF',b'\r' not in f['C8174'],True)
    log('request first line',f['C8174'].splitlines()[0])
    for j,line in enumerate(f['C8174'].decode().splitlines(),1):log('request script',j,line)
    names=[x.name for x in ((T/p['C7189'][0]).parent/'ssh_log').iterdir() if x.is_dir()]
    eq('latest number',max(int(x.split('_')[0]) for x in names if re.match(r'^\d+_',x)),12874)
    eq('new number',len(names)+1,12875)
    now=datetime.now(timezone(timedelta(hours=8)))
    log('CLOCK',now.isoformat(),'required',start,until)
    eq('time',datetime.fromisoformat(start)<=now<datetime.fromisoformat(until),True)
    for k in ('C8174','C8175','C7189'):
        eq('final '+k,sha((T/p[k][0]).read_bytes()),p[k][1])
    log('SUMMARY 14 live order inputs plus original evidence, pre-dispatch. Prior absolute path never issued.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
