"""P06 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6600": [
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md",
  "2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b"
 ],
 "C6601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_BASE_ONLY_29L.txt",
  "96cc36ed70d265c0f0ccbad58cfcafd45fb4be3f0bf58e345e22a544223396b5"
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
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C4756": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md",
  "eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"
 ],
 "C5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "C5042": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md",
  "1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d"
 ],
 "C5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ],
 "C5181": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt",
  "6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4"
 ],
 "C5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "C5186": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/accept29k.txt",
  "c547cf1e8d25c29c45f9d74f543a0f1a2e87207f6f757b5b121da147adef3509"
 ],
 "C5188": [
  "cl_mainline_coord_resume_20261226/takeover/verify_29l_base.py",
  "e234125f7112a7cea80c56a3dd38fdc89f4afce6fa010aca1aff746efdb73251"
 ],
 "C5189": [
  "cl_mainline_coord_resume_20261226/takeover/records/verify_29l_base.txt",
  "b04a1ea7d745fa1b5a17b8fad988711bdd0d78557ba5ef5a49fb0494feed104e"
 ],
 "C6401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_ORIGIN_29K.txt",
  "e5e12d6a1463b42bc95a655ee35fb5fa426c2d38b76dc8d2e177b03efeb1379b"
 ],
 "C6412": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/accept29k.py",
  "2a0e98bc89badb9e8651782ad9d198f2ec9ab247e5489fba82b3ee39e36d8604"
 ],
 "C6413": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/PLAN_29K.md",
  "e257d6584f3aded01ac31bd6132d31abf0d25fb878da7938b766ccdaa39dc6de"
 ],
 "C6414": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_PLAN_29K.txt",
  "6d261b8af0d8fb0ae83374730062d3246f2ad084db51fb84c05be30abd5dbfec"
 ],
 "C6602": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29l.py",
  "29033721454d6b3976d1555c794960128981d58d0fac6b75c11e8b050b1e971a"
 ],
 "C6603": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29l.txt",
  "a7d1927e93795ecc6b3c825e0edbe3fc5febd8c4505a0c678d25e15609a2445f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/preflight_29l.txt').open('x',encoding='utf-8') as out:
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
    import datetime as dt,ast,os,mmap
    me()
    order=pair('C6600','C6601')
    raw('C6602')
    eq('step0',lines('C6603')[-1],'RESULT: PASS')
    rows=[l.split(' | ') for l in order if re.match(r'^C[0-9]+ [|] ',l)]
    keys=["C13","C27","C1800","C3895","C4038","C4201","C4622","C4756","C5012","C5042","C5180","C5181","C5182","C5186","C5188","C5189"]
    eq('scope', [x[0] for x in rows],keys)
    for k,t,path,h in rows:
        eq('binding '+k,(t,path,h),('sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]))
        raw(k)
    eq('number',len(rows),16)
    pair('C5042','C6401')
    hand=pair('C5180','C5181')
    pair('C6413','C6414')
    raw('C6412')
    eq('earlier appointment','241 环境由 118 原岗量、统筹核' in raw('C4038').decode('utf8'),True)
    eq('remote authority',(order[2],all(x in order[3] for x in ['2026-12-29 12:12 之前','受理本段一次','无人重复在途且未撤回'])),('Action: read-only',True))
    eq('restrictions',all(s in order[5] for s in ('13 件','禁卡','不导入目标包','不补发','无安装认可','短口即还')),True)
    accept=lines('C5186')
    eq('old acceptance',accept[-1],'RESULT: PASS')
    eq('unique examples',accept[131],'TOTAL PC cases 98 unique 98')
    eq('earlier channel check',accept[92],'R4.base.guard observed [] expected []')
    eq('program before after',sum(x.startswith('C6409 ') and x.endswith('observed '+pins['C5182'][1]+' expected '+pins['C5182'][1]) for x in accept),2)
    creview=lines('C5189')
    eq('coordinator',creview[-1],'ACCEPTED_CHECK 21')
    for k in ('C3895','C5182','C5186'):
        eq('coordinator '+k, k+' observed '+pins[k][1]+' expected '+pins[k][1] in creview,True)
    command='python -B '+pins['C3895'][0]+' 10.4.42.241 --script '+pins['C5182'][0]+' --timeout 90'
    eq('literal invocation',order[3].split('T5 下 ')[1].split('，')[0],command)
    eq('handoff',command in hand[17].replace('\\','/'),True)
    wrapper=raw('C3895').decode('utf-8-sig')
    eq('original account',all(s in wrapper for s in ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","'10.4.42.241'")),True)
    req=raw('C5182').decode('utf8')
    head,doc=req.split("<<'P06_BASE_PY'\n")
    eq('first',head.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    eq('isolation','CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1' in head and head.endswith('/bin/python3.10 -IBS -X utf8 - '),True)
    eq('last',doc.splitlines()[-1],'P06_BASE_PY')
    tree=ast.parse(doc[:-len('P06_BASE_PY\n')])
    libs=set()
    for n in ast.walk(tree):
        if isinstance(n,ast.Import):libs.update(x.name for x in n.names)
        elif isinstance(n,ast.ImportFrom):libs.add(n.module)
    eq('standard only',sorted(libs),sorted('base64 csv hashlib io json os re stat sys email.parser'.split()))
    eq('scope paths',all(x in doc for x in ['patchlevel.h','numpy-2.2.6.dist-info','h5py-3.16.0.dist-info',"'METADATA','RECORD'","'INSTALL_CANDIDATE_ONLY'"]),True)
    eq('T5',Path.cwd(),T)
    # Only this session, from the first local preparation of this particular request.
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    hits=[]
    with src.open('rb') as fh,mmap.mmap(fh.fileno(),0,access=mmap.ACCESS_READ) as m:
        start=m.find(b'P06_P09_ORIGIN_29K.md')
        eq('source active',start>=0,True)
        m.seek(m.rfind(b'\n',0,start)+1)
        log('own session',src,'bytes',start,len(m))
        while m.tell()<len(m):
            pos=m.tell()
            line=m.readline()
            if not line.endswith(b'\n') or b'response_item' not in line[:200]:continue
            obj=json.loads(line)['payload']
            if obj.get('type') not in ('function_call','custom_tool_call'):continue
            body=str(obj.get('input',obj.get('arguments','')))
            if 'P06_BASE_29K.sh' in body:
                checker_text="await eval(load('add'))('preflight_29l.py',s)" in body and 'let s=eval(load("prefixExt"))' in body
                direct=bool(re.search(r'tools[.]exec_command\s*\(|sandbox_permissions\s*:',body))
                log('mention',pos,'draft_preflight',checker_text,'direct',direct,'input_sha',sha(body.encode()))
                if direct or (not checker_text and re.search(r'require_escalated',body)):
                    hits.append(pos)
        log('prior tool inputs that combine literal filename with execution tool',hits)
    eq('prior original invocation identifiable',hits,[])
    home=(T/pins['C3895'][0]).parent/'ssh_log'
    eq('PC wrapper log permissions',home.is_dir() and os.access(home,os.R_OK|os.W_OK),True)
    names=[p.name for p in home.iterdir() if p.is_dir()]
    next_no=len(names)+1
    log('names only for number, previous 241 highest',max(int(n.split('_')[0]) for n in names if n.endswith('_10.4.42.241') and n.split('_')[0].isdigit()))
    log('names only provisional number',next_no)
    eq('unused next',('%04d_10.4.42.241'%next_no) not in names,True)
    eq('earlier local capture for this order',any((W/'records'/n).exists() for n in ('return_29l.txt','check_29l.txt')),False)
    log('Current handoff from original coordinator: shared long P12 jobs kept, no other foreground request. No new status probe. No withdrawal received.')
    raw('C3895')
    raw('C5182')
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))
    log('PC Taiwan',now.isoformat())
    eq('after appointment before deadline',dt.datetime.fromisoformat('2026-12-29T11:58:00+08:00')<=now<dt.datetime.fromisoformat('2026-12-29T12:12:00+08:00'),True)
    log('command',command)
    me()
    log('RESULT: PASS')
print('P06 first only, preflight, no send.')
