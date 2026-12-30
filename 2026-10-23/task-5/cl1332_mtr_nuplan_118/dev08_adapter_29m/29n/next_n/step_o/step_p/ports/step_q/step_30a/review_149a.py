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
     "C870": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
      "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
     ],
     "C873": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/PLAN_LINK7.md",
      "561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d"
     ],
     "C876": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/records/verify_7.txt",
      "bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1"
     ],
     "C877": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INSTALL_CL149_7.sh",
      "6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e"
     ],
     "C878": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/EXPECTED_7.txt",
      "e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836"
     ],
     "C897": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CONTACT_7.json",
      "0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44"
     ],
     "C7814": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md",
      "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
     ],
     "C7815": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt",
      "c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de"
     ],
     "C7934": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/HANDOFF_CL149_6.md",
      "5c282dd766831a18eadb04d3ce5667003ffd4b9d54040dc7a28610744af49906"
     ],
     "C7935": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_CL149_6.txt",
      "edbd77abb39aa09c110e8d9c193e219f7ba24eed1bafeb10c69923bb29861709"
     ],
     "C7936": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
      "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
     ],
     "C7937": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
      "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
     ],
     "C8150": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_CL149_7.md",
      "b1be97780f61093f01aa143674f36f30e798aa74d15df19dc7efbe902fbf556d"
     ],
     "C8151": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_CL149_7.txt",
      "9da8e507b5d831d4aefa5ede68fbc71395b6e9dd3a43f1e8e13385845e1a5ac5"
     ],
     "C8152": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md",
      "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
     ],
     "C8153": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt",
      "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
     ],
     "C8121": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/meta.json",
      "be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f"
     ],
     "C8122": [
      "cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stdout.txt",
      "7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd"
     ]
    }
    dispatch=pair(H/'P06_CL149_INSTALL_30A.md','9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc','23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d')
    for k,(path,h) in p.items():
        role='exec' if k in ('C870','C877','C7189') else 'sha'
        eq('30A CL149 '+k,k+' | '+role+' | T5\\'+path.replace('/','\\')+' | '+h in dispatch,True)
    files={k:pin(T/x,h) for k,(x,h) in p.items()}
    eq('bound files',len(files),23)
    log('C7810 C7811 plan identifiers only')
    for k,c in [('C7814','C7815'),('C7934','C7935'),('C8150','C8151'),('C8152','C8153')]:
        pair(T/p[k][0],p[k][1],p[c][1])
    req=files['C877']
    eq('LF',b'\r' not in req,True)
    eq('source length',len(files['C7936']),8172)
    for k in ['C877','C878','C897','C8150','C876','C873','C870']:
        for i,line in enumerate(files[k].decode('utf-8-sig').splitlines(),1):
            if k in ('C8150','C873') and line=='\x60\x60\x60claims':break
            log(k,i,line if len(line)<900 else line[:130]+' ... length '+str(len(line)))
    log('wrapper same as authenticated #12873, source already logged in before_30a.txt')
    d=T/p['C7189'][0]
    a=sorted(int(x.name.split('_')[0]) for x in (d.parent/'ssh_log').iterdir() if re.match(r'^\d+_',x.name))
    log('wrapper numbering only, latest 5 observed',a[-5:],'expected fresh n with exclusive CPU administrative window, no foreign log opened')
    log('absolute request',T/p['C877'][0])
    zone=timezone(timedelta(hours=8))
    log('clock',datetime.now(zone).isoformat(),'expected within one hour of named appointment')
    session=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    for i,raw in enumerate(session.open('rb'),1):
        if i<33523 or not raw.endswith(b'\n'):continue
        row=json.loads(raw); event=row.get('payload',{})
        if not isinstance(event,dict):continue
        if '现在独占交还你 241 原共用短口' in str(event) and event.get('type') not in ('custom_tool_call','function_call'):
            log('handoff occurrence',i,row.get('timestamp'),event.get('type'))
        if event.get('type')=='function_call' and event.get('name','').endswith('exec_command') and 'INSTALL_CL149_7.sh' in event.get('arguments',''):
            log('prior issue candidate',i,event.get('name'))
    log('SUMMARY CL149 original files preserved')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
