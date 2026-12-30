"""P06 29L deployment request preflight. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C7000": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOY_READ_29L.md",
  "9d75ff08c944fdbd67174c2c4fe147c0fe34ea68c272fe74674125a59d29b0da"
 ],
 "C7001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOY_READ_29L.txt",
  "bdc61fe7d780c5c95eac0eb85e21508a174f5ed3a8fece8588b0e60ba56fd351"
 ],
 "C7002": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/step0_deploy.py",
  "545c6e0e9d749e89261494e7eed144093a603f39ecafc841b7a912304073e5c8"
 ],
 "C7003": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/step0_deploy.txt",
  "88af1ac8e2aa0d543a1a2f79db3d53d9497a332b71836cc34d6c840e12a41c51"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "C4756": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md",
  "eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"
 ],
 "C5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ],
 "C5190": [
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md",
  "2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b"
 ],
 "C5215": [
  "cl_mainline_coord_resume_20261226/takeover/records/recv_base_29l.txt",
  "f12cb4375412acf34b0a593905b72d9e241319eac7f3a39956ebda8dcb9d097e"
 ],
 "C5270": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md",
  "9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363"
 ],
 "C5349": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_07.txt",
  "8f809bf9b772e78de95e6de1cd1fe4b6d6d32f36ba5733d985be8d11dcf4ebca"
 ],
 "C5350": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
  "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
 ],
 "C5397": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/read_delta29l.py",
  "f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C5461": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/PLAN_LIST_R2.md",
  "667ddbd737bb4eeb39fd87e2967313874a441d9c10cc9191db57d8a94a7bf3cd"
 ],
 "C5462": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_PLAN_LIST_R2.txt",
  "95f8b7d2fdceef09f5eff0baeaf0db00fe28070577c94b2a025ece9c44d589aa"
 ],
 "C5463": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/accept_list_r2.txt",
  "6631984118ccd6806d0a9722df60099762a837a280d392aba7ac25a7cf42b8a0"
 ],
 "C5464": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/DIFF_29L_R2.txt",
  "7cd48b2c61234ce30279862a3c4e1025ef6ad2e3f60aebd1f06856ad9c130c75"
 ],
 "C5465": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/records/compare_raw.txt",
  "8138f90e1699ff6f1e6346a36d7f425aa1f501a11422a033150b8cadfb776382"
 ],
 "C5476": [
  "cl_mainline_coord_resume_20261226/takeover/records/edge_receive_29l.txt",
  "f132f3091e994f609ed9d27375979779baa21bb56f5e58e64a9823e585bd63ef"
 ],
 "C5489": [
  "cl_mainline_coord_resume_20261226/takeover/records/P12_scope_29K_08.txt",
  "851cab7e0bdb58a02b6430338b94a8582eea786ec618f732baa20c4f26a16e58"
 ],
 "C5490": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md",
  "73055eb2e89e29980ed50b2853373442908979d7e83ce556366b3d981629c8b1"
 ],
 "C5491": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt",
  "e387d72372f1a942dc56aff6b453ef3683d61ceb821959f9b0d08d32372b68d7"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4430": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ],
 "C5510": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt",
  "207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd"
 ],
 "C5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "C5809": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt",
  "b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C6837": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/accept_list_r2.py",
  "ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7"
 ],
 "C6815": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/accept_next29l.py",
  "4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05"
 ],
 "C6816": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/records/accept_next29l.txt",
  "1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc"
 ],
 "C4506": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md",
  "3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409"
 ],
 "C5715": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt",
  "8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f"
 ],
 "C5505": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stdout.txt",
  "f6b01f34de73cad9e8a8b2da30578779eab1a6675a738b147c0b9c3b8a576049"
 ],
 "C5507": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/meta.json",
  "895773b0dc3f9ba2da0fce71f83ce6fbf433b7ab1b8790a24587037129b531da"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/preflight_deploy.txt').open('x',encoding='utf-8') as out:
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
    import ast,datetime as dt,os,mmap
    me()
    order=pair('C7000','C7001')
    eq('step0 script',sha(raw('C7002')),pins['C7002'][1])
    eq('step0 original',lines('C7003')[-1],'RESULT: PASS')
    keys=["C13","C27","C1800","C3895","C4038","C4201","C4756","C5180","C5190","C5215","C5270","C5349","C5350","C5397","C5460","C5461","C5462","C5463","C5464","C5465","C5476","C5489","C5490","C5491"]
    claims=[x.split(' | ') for x in order if re.match(r'^C\d+ [|] ',x)]
    eq('exact order keys',[v[0] for v in claims],keys)
    for k,t,path,digest in claims:
        eq(k+' bound path',(t,path,digest),('sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]))
        raw(k)
    eq('official order hashes',len(claims),24)
    hand=pair('C5490','C5491')
    pair('C5461','C5462')
    for k in ('C6815','C6837'):raw(k)
    appointment=raw('C4038').decode('utf8')
    eq('appointed',all(s in appointment for s in ('241 环境由 118 原岗量、统筹核','以上不含任何读标签或评分许可')),True)
    eq('delegated engineering','工程、排期、资源和验收你代批' in raw('C13').decode('utf-8-sig'),True)
    eq('permission',order[2],'Action: read-only')
    eq('assignment',all(s in order[3] for s in ('118 原岗','2026 年 12 月 29 日 12:51 前受理一次','仅在统筹明确交接短口后发','两笔 P12 前台不动')),True)
    eq('scope',all(s in order[5] for s in ('两级目录身份','十五件包内及四件包外','无目录枚举或业务导入','共用试验日志',pins['C5460'][1])),True)
    eq('stop and pending',all(s in order[6] for s in ('IDENTITY_PENDING','不重发','时段即还','不得发起其他操作')),True)
    eq('first measurement disposition','INSTALL_CANDIDATE_ONLY' in raw('C5350').decode('utf8'),True)
    eq('original source gap','No simultaneous full snapshot inferred' in lines('C6816')[159],True)
    post=lines('C5463')
    eq('original acceptance and changed line',(post[36],post[139],post[141],post[-1]),
       ('changed lines observed [167] expected [167]','new synthetic cases (unique) observed (58, 58) expected (58, 58)',
        'unchanged wire vs both original complete frames observed True expected True','RESULT: PASS'))
    for name,k in [('C6836','C5460'),('C6814','C5397')]:
        eq('tested before and after '+k,sum(x.startswith(name+' ') and x.endswith('observed '+pins[k][1]+' expected '+pins[k][1]) for x in post),2)
    review=lines('C5476')
    eq('coordinator review',review[-1],'ACCEPTED_CHECK 29')
    for i in range(5460,5466):
        k='C'+str(i)
        eq('reviewed '+k,k+' observed '+pins[k][1]+' expected '+pins[k][1] in review,True)
    command='python -B '+pins['C3895'][0]+' 10.4.42.241 --script '+pins['C5460'][0]+' --timeout 90'
    eq('literal order command',order[5].split('本次从 T5 执行 ')[1].split(' 。唯一脚本')[0],command)
    eq('literal handoff',command in hand[17],True)
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('original account',all(x in wrapper for x in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'","'bash --noprofile --norc -s'")),True)
    req=raw('C5460').decode('ascii')
    pats={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(wrapper).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('both restrictions',sorted(pats),['DENY','RM'])
    eq('static forbidden', [k for k,v in pats.items() if v.search(req)],[])
    head,tail=req.split("<<'P06_DELTA_PY'\n")
    eq('first',head.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('isolated','CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1' in head and head.endswith('/bin/python3.10 -IBS -X utf8 - '),True)
    eq('canonical boundary',tail.endswith('\nP06_DELTA_PY\n') and '\r' not in req,True)
    doc=tail.rsplit('\nP06_DELTA_PY\n',1)[0]
    lib=[x.name for n in ast.walk(ast.parse(doc)) if isinstance(n,ast.Import) for x in n.names]
    eq('only standard modules',lib,['hashlib','json','os','stat','sys'])
    eq('no additional imports',[n.module for n in ast.walk(ast.parse(doc)) if isinstance(n,ast.ImportFrom)],[])
    def literal(src,name):
        n,=[x for x in ast.parse(src).body if isinstance(x,ast.Assign) and getattr(x.targets[0],'id',None)==name]
        return ast.literal_eval(n.value)
    # Independent earlier observations and PC references. Read no current result.
    ref=json.loads(raw('C4063'))
    template=json.loads(raw('C3206'))['spec_template']
    eq('template',ref['source_template'],pins['C3206'][1])
    eq('original step',(template['step'],template['mode'],template['seed']),('01_s06_f3','f3',20261006))
    eq('control path',literal(doc,'CONTROL'),template['control'])
    runtime=raw('C4607')
    inner,outer=literal(runtime,'INNER'),literal(runtime,'OUTER')
    eq('scope counts',(len(set(inner)),len(set(outer))),(15,4))
    eq('original positions and 15 pins',literal(doc,'INNER')=={k:[ref['inner'][k]['path'],ref['inner'][k]['sha256']] for k in inner},True)
    base=raw('C5182').decode('utf8').split("<<'P06_BASE_PY'\n",1)[1].rsplit('\nP06_BASE_PY\n',1)[0]
    lock=literal(base,'LOCK')
    eq('original host and interpreter',(literal(doc,'HOST'),head.splitlines()[-1].split()[1]),(lock['host'],ref['python_path']))
    prior={}
    external=lines('C5809')
    for i,key in enumerate(outer):
        row=external[37+2*i].split()
        eq('prior name',row[:2],['static',key])
        prior[key]=[row[2],int(row[3]),row[4]]
    eq('prior only for continuity',prior==lock['external'],True)
    eq('only four old positions',literal(doc,'OUTER'),{k:v[0] for k,v in prior.items()})
    eq('nineteen distinct',len(set([ref['inner'][k]['path'] for k in inner]+[p[0] for p in prior.values()])),19)
    # Original creation frame, ONLY the two independently recorded control identities.
    original=pair('C4506','C5715')
    make=lines('C5510')
    eq('old creation receipt',make[-1],'RESULT: PASS')
    for key in ('C5505','C5507'):
        eq('original '+key,any(l.startswith(key+' | sha | ') and l.endswith(pins[key][1]) for l in original),True)
    create=raw('C4430').decode('ascii').split(" -c '\n",1)[1].rsplit("\n'",1)[0]
    _,root,parts,anchor=next(v for v in literal(create,'plan') if v[0]=='control')
    eq('control and original anchor',(template['control'],literal(doc,'ANCHOR')),('/'+'/'.join(root+parts),anchor))
    frame=json.loads(raw('C5505'))
    meta=json.loads(raw('C5507'))
    eq('independent creation evidence',(meta['n'],meta['host'],meta['rc'],meta['request_sha256'],meta['stdout_sha256']),
        (12773,'10.4.42.241',0,pins['C4430'][1],pins['C5505'][1]))
    eq('old disposition',(frame['origin'],frame['state'],frame['phase']),('P06_29I_241_DIRS_118','CREATED','final'))
    ids=frame['verified']
    if all(k in ids for k in ('control1','control2')):
        both=[ids['control1'],ids['control2']]
        eq('old identity fields',all(type(v) is list and len(v)==2 and v[0]==anchor[0] and all(type(i) is int and i>0 for i in v) for v in both) and both[0]!=both[1],True)
        log('old control reference only',both)
    else:log('IDENTITY_PENDING no independently bound pair')
    eq('local root',Path.cwd(),T)
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    mentions=[]
    with src.open('rb') as fh,mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ) as snap:
        ix=snap.find(b'P06_P09_NEXT_29L.md')
        eq('scope anchor',ix>=0,True)
        snap.seek(snap.rfind(b'\n',0,ix)+1)
        log('own tool inputs since initial PC preparation',ix,len(snap))
        while snap.tell()<len(snap):
            pos=snap.tell()
            b=snap.readline()
            if not b.endswith(b'\n') or b'response_item' not in b[:200]:continue
            e=json.loads(b)['payload']
            if e.get('type') not in ('function_call','custom_tool_call'):continue
            body=str(e.get('input',e.get('arguments','')))
            if Path(pins['C5460'][0]).name not in body:continue
            direct=bool(re.search(r'tools[.]exec_command\s*\(|sandbox_permissions\s*:|require_escalated',body))
            log('literal filename mention',pos,sha(body.encode()),'direct/tool escalation',direct)
            if direct:mentions.append(pos)
    eq('identifiable prior sends',mentions,[])
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('original audit root local permission',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[v.name for v in home.iterdir() if v.is_dir()]
    n=len(names)+1
    log('names only numbering',max(int(v.split('_')[0]) for v in names if v.endswith('_10.4.42.241') and v.split('_')[0].isdigit()),'provisional',n)
    eq('available next number',('%04d_10.4.42.241'%n) not in names,True)
    eq('already received this request here',any((W/'records'/k).exists() for k in ('return_deploy.txt','check_deploy.txt')),False)
    log('Coordinator handed this foreground window to original 118, two ongoing P12 calls excluded. No withdrawal, conflicting order or prior submission observed in this session. No additional status probe.')
    raw('C3895')
    raw('C5460')
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    log('Taipei preflight',now.isoformat())
    eq('active window',dt.datetime.fromisoformat('2026-12-29T12:23:00+08:00')<=now<dt.datetime.fromisoformat('2026-12-29T12:51:00+08:00'),True)
    log('command',command)
    me()
    log('RESULT: PASS')
print('P06 deploy preflight only.')
