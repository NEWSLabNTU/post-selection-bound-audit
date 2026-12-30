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
     "C3206": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/rehearse_149a.py",
      "a8cb16c3110a77024659ee800385b15aa3b20e73e86f351404bf4150f2256662"
     ],
     "C3207": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/receive_149a.py",
      "fcffd83b795fb5fcd687124add9ef15f0de0c729b5cabc25fa67758537763b4b"
     ],
     "C3208": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/PLAN_ENV149.md",
      "3c981803770eabf41f3645e514ab021406a8f6959c78c58a0546fa2d08c09d9a"
     ],
     "C3209": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/CLAIMS_PLAN_ENV149.txt",
      "2c6b781c829f699fa71f45713095eadf6dd01f36048b5bd02240f874ad464dd3"
     ],
     "C3210": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/gate_PLAN_ENV149.txt",
      "be1629a1129934a6298a7f4f96ed6c61ec9adbcaca6da95c7ec0ccae50f623bc"
     ],
     "C3212": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/PLAN_ENV149.md",
      "106498f7b4f5711aec44cb45883d3c9b01e5d0453124ad69cf456a0865a75162"
     ],
     "C3213": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_PLAN_ENV149.txt",
      "70bb891f68d0f5516011a83122876330a5d011e51cc13d7fb687a594acd75f43"
     ],
     "C3214": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/gate_PLAN_ENV149.txt",
      "8dbb29b9493d49c30c52404d00ae4fa65a9b06424c1f5fd417896bf20ec669a0"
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
     "C876": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/records/verify_7.txt",
      "bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1"
     ]
    }
    pair(T/p['C3200'][0],p['C3200'][1],p['C3201'][1])
    pair(T/p['C3212'][0],p['C3212'][1],p['C3213'][1])
    f={k:pin(T/x,h) for k,(x,h) in p.items()}
    eq('first refusal',f['C3209'].decode().splitlines()[-1],'RESULT: REFUSE')
    log('reason',json.loads(f['C3210'])['output'].split('flags: ')[-1][:115])
    def clean(b):
        return re.sub(r'台北 [0-9-]+ \d\d:\d\d', '台北 {{NOW}}', b.decode('utf-8-sig')).splitlines(True)
    old,new=clean(f['C3208']),clean(f['C3212'])
    put(Z/'plan.diff',''.join(difflib.unified_diff(old,new,'step_30a/PLAN_ENV149.md','step_30a_cl149_r2/PLAN_ENV149.md')).encode())
    eq('only L12 after excluding auto stamp', [i for i,t in enumerate(zip(old,new),1) if t[0]!=t[1]],[12])
    eq('line count',len(new),len(old))
    eq('no semantic change',re.sub(r' ?\[C\d+\]','',new[11]),old[11])
    for k in ['C3206','C3207']:
        put(W/Path(p[k][0]).name,f[k])
    log('literal shell edge bytes',repr(f['C877'][:220]),repr(f['C877'][-50:]))
    log('literal expected tail',repr(f['C878'][-40:]))
    zone=timezone(timedelta(hours=8))
    log('current clock',datetime.now(zone).isoformat())
    for i,raw in enumerate(Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb'),1):
        if i<33645 or not raw.endswith(b'\n'):continue
        row=json.loads(raw)
        event=row.get('payload',{})
        if not isinstance(event,dict):continue
        if '共用号现在正式再交你先办本单软件身份一次' in str(event) and event.get('type') not in ('custom_tool_call','function_call'):
            log('HANDOFF',i,row.get('timestamp'),event.get('type'))
    log('SUMMARY copy for separate immutable plan and latest grant only')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
