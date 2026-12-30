from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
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
    p={"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7014":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C7106":["cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh","8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"],"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C7107":["cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py","339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"],"C7108":["cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt","1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b"],"C7015":["cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"C7190":["cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md","d42b53513caa7602a91826dd30401ead197223c3eade8a2f8c42d443c9d22c40"],"C7191":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt","fde05f2708b21c52ae44c80dfa331c7c7ffcb95fa3ab5d6308d3548279eec723"],"C7179":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md","29c841fa97505df540a4ea5bdd876c7dc7d56fb9794a9f89ceb813127a99fe68"],"C7180":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt","24588058e14a8e8b4508167faaee852f030dcb0bc466959c9c40a18f12d85cfd"],"C7193":["cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md","7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e"],"C7194":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt","96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84"],"C7096":["cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md","60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"],"C7097":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt","f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"],"C9089":["cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30L.md","ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941"],"C9090":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30L.txt","d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107"],"C8949":["cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/meta.json","612e031dd247dc828e5278c547778060483dfccfcb4bc48fd2f630e239448d5b"]}
    dispatch=pair(H/'OBSERVE_P12_ND_30L.md','382f741fe67955194e5ea148dcdb39c6487a44cd90729cd87c27a2a644372505','2cb1084548beefd6aefc7148b7ae7a6c3552aa3f8b7b05c50822ee13805db286')
    for k,(path,h) in p.items():
        role='exec' if k in ('C7106','C7189') else 'sha'
        eq('30L '+k,k+' | '+role+' | T5\\'+path.replace('/','\\')+' | '+h in dispatch,True)
    log('C7300 C7301 are plan identifiers only.')
    files={k:pin(T/x,h) for k,(x,h) in p.items()}
    eq('bound files',len(files),19)
    for k,c in [('C9089','C9090'),('C7190','C7191'),('C7179','C7180'),('C7193','C7194'),('C7096','C7097')]:
        pair(T/p[k][0],p[k][1],p[c][1])
    for i,line in enumerate(files['C7189'].decode('utf-8-sig').splitlines(),1):
        if any(v in line.lower() for v in ('password','secret','passphrase','private_key')):continue
        log('wrapper',i,line)
    req=files['C7106']
    eq('request LF',b'\r' not in req,True)
    eq('first',req.splitlines()[0],b'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('prior rehearsal summary',files['C7108'].decode().splitlines()[17],'OK only synthetic transport, 2 accepted, 10 rejected')
    logs=T/p['C7189'][0]
    a=sorted(int(x.name.split('_')[0]) for x in (logs.parent/'ssh_log').iterdir() if re.match(r'^\d+_',x.name))
    log('wrapper number names only, highest numbers observed',a[-6:],'expected unused new number after previous sample #12896, do not open foreign logs')
    log('absolute script path',T/p['C7106'][0])
    log('PC execution clock Taipei',datetime.now(timezone(timedelta(hours=8))).isoformat(),'expected inside one hour after named assignment')
    log('new order named exclusive, no in-flight duplicate or withdrawal per handover, check before issue')
    eq("approved reader",sha((T/p['C7106'][0]).read_bytes()),p['C7106'][1])
    eq("approved wrapper",sha((T/p['C7189'][0]).read_bytes()),p['C7189'][1])
    log('request length',len(req.splitlines()),'lines')
    for i,r in enumerate(files['C7107'].decode('utf8').splitlines(),1):
        log('receiver',i,r)
    for i,r in enumerate(files['C7096'].decode('utf8').splitlines(),1):
        if i<=10:log('budget',i,r)
    pin(O/'resource_o.py','14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40')
    log('approved script for review only')
    for j,line in enumerate(req.decode('utf8').splitlines(),1):log('program',j,line)
    zone=timezone(timedelta(hours=8))
    found=[]
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    for i,raw in enumerate(src.open('rb'),1):
        if i<38265 or not raw.endswith(b'\n'):continue
        row=json.loads(raw)
        event=row.get('payload',{})
        if not isinstance(event,dict) or event.get('type') not in ('function_call_output','custom_tool_call_output','user_message','message'):continue
        body=str(event.get('output') or event.get('message') or event.get('content') or '')
        if '241共用短口现在交给你，按该单只办一次NDPNet即期测量' in body:
            found.append((i,row.get('timestamp'),event.get('type')))
    log('HANDOFF',found)
    for i,line in enumerate(files['C9089'].decode('utf-8-sig').splitlines(),1):
        if i<=7:log('authority',i,line)
    log('prior sample metadata',files['C8949'].decode('utf-8-sig')[:850])
    eq('named authority found',bool(found),True)
    first=found[0][0]
    start=datetime.fromisoformat(found[0][1].replace('Z','+00:00')).astimezone(zone)
    until=start+timedelta(hours=1)
    log('WINDOW',start.isoformat(),until.isoformat())
    eq('bound earlier plan reference','C7300 | plan | P12Q-30A.P1-P3' in dispatch,True)
    eq('new authority','交口后一小时内单独执行' in dispatch.splitlines()[4],True)
    eq('distinct call','新作业开始后的即时独立更新' in dispatch,True)
    n=1+sum(q.is_dir() for q in (logs.parent/'ssh_log').iterdir())
    eq('prior number in scope',12896 in a,True)
    eq('next',n,a[-1]+1)
    log('last wrapper directory number only', a[-1], 'named exclusive handover independent of other numbers')
    eq('new frame',n>12896,True)
    eq('unused',n in a,False)
    eq('only two plan references','C7301 | plan | LOG.P1-local-only' in dispatch and dispatch.count(' | plan | ')==2,True)
    seen=[]
    for index,line in enumerate(Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb'),1):
        if index<first or not line.endswith(b'\n'):continue
        ev=json.loads(line).get('payload',{})
        if not isinstance(ev,dict):continue
        item=ev.get('item') if ev.get('type')=='item_completed' else ev
        if not isinstance(item,dict) or item.get('type') not in ('exec_command_end','command_execution','CommandExecution'):continue
        cmd=item.get('command','')
        if isinstance(cmd,list) and cmd:cmd=cmd[-1]
        if 'ssh_log.py 10.4.42.241 --script' in str(cmd) and 'combined_29p.sh' in str(cmd):seen.append(index)
    eq('prior submit in session',seen,[])
    eq('not issued',(Z/'issued_30l.json').exists(),False)
    eq('clock from signed window',start<=datetime.now(zone)<until,True)
    eq('dispatch root',Path.cwd(),T)
    log('unique only by named handover and local events. No access to other log content.')


with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
