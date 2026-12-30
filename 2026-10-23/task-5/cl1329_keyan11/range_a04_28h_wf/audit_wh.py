from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import json,ast,re,collections
catalog={
 "1400": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_WF_REUSE_CHECK_28H.md",
  "939060db4a485286a4241ec54a93eb88ca79cc7aba351748e720f4d2881fcc18"
 ],
 "1401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_WF_REUSE_CHECK_28H.txt",
  "14b33fa2729e99e6bd2da1c162c7f305356acfc24f86a792f4473003fe31b50a"
 ],
 "1402": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md",
  "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
 ],
 "1403": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
  "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
 ],
 "1404": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "1405": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "1406": [
  "cl1328_wf_origin/range_a04_28h/HANDOFF_A04_WF_WOMD_28H.md",
  "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
 ],
 "1407": [
  "cl1328_wf_origin/range_a04_28h/CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
  "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
 ],
 "1408": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "1409": [
  "cl1328_wf_origin/range_a04_28h/wf_a04_28h.py",
  "4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526"
 ],
 "1410": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "1411": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1412": [
  "cl1329_keyan11/range_a04_28h_wf/zero_wh.py",
  "98b1accd61199e2a6ed11173fb24b9d3698dee92f2564a9ec1d1600dd2ecbd01"
 ],
 "1413": [
  "cl1329_keyan11/range_a04_28h_wf/records/zero_wh.txt",
  "f9702324c0421dcb4d3cbe6804dbc22ff8af49a0947a2ee63e6af4a0cbe6c158"
 ],
 "1414": [
  "cl1329_keyan11/range_a04_28h_wf/wf_route.py",
  "bd6984a4bfd0243e8d30032fd291c91f36fd2fd6f8004287946a9ea5532ee15d"
 ],
 "1415": [
  "cl1329_keyan11/range_a04_28h_wf/verify_wh.py",
  "b06d6f4861199aa572fb00fdbd68c1bb8b09a08065523ab3c4bb0484929148b1"
 ],
 "1416": [
  "cl1329_keyan11/range_a04_28h_wf/gate_h.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1417": [
  "cl1329_keyan11/range_a04_28h_wf/pages_wh.js",
  "304df5cc0f9f9134ba0495dc2b8b23c28fdd6a0f2a844ba727da567fb08f0c51"
 ],
 "1418": [
  "cl1329_keyan11/range_a04_28h_wf/PLAN_WF_ROUTE.md",
  "7ff1eb8d25e6f4dac6fa6716c2ad4ff43efa1d0bb0692a245479000a8c91cab4"
 ],
 "1419": [
  "cl1329_keyan11/range_a04_28h_wf/CLAIMS_PLAN_WF_ROUTE.txt",
  "f20f3efa70820831c67cef34c63e296157de56ed499dd2b3009e00eaf4aadf80"
 ],
 "1420": [
  "cl1329_keyan11/range_a04_28h_wf/records/gate_plan_wh.txt",
  "87995b95d0abf27a5571101188eb5a12856018465455c057a0b93086914163f0"
 ],
 "1421": [
  "cl1329_keyan11/range_a04_28h_wf/run_wh.py",
  "cd70edb2774cbd580c806dd9cd691ccd6dcc04cf3616d4c96a4153237c31fde2"
 ],
 "1422": [
  "cl1329_keyan11/range_a04_28h_wf/records/run_wh.txt",
  "4cf95427e78dbe19a2de78fd8cc3ffabf53b2ed19639cff5042229b3e5049aa2"
 ],
 "1423": [
  "cl1329_keyan11/range_a04_28h_wf/records/session_wh.json",
  "16b19a7bfa9d0ae49f8df7abeb47bf86dd4fbcb3b87b87f7f85c390743d74015"
 ]
}
for k,(p,h) in catalog.items():
    ck(k+' '+p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
raw=json.loads((R/'session_wh.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],['01a2bc03-18b8-77e1-a5db-67c1461b37e4'])
ck('start',raw['turns'][-1],raw['first'])
pages=raw['pages']
targets=raw['turns']
pos=0
body=[]
for i,tid in enumerate(targets):
    p=pages[pos]
    ck('turn cursor '+str(i),p['q'],{'cursor':prev} if i else {})
    prev=p['prev']
    part=[]
    while True:
        ck('turn '+str(pos),p['tid'],tid)
        print('page',pos,'format',p['keys'],'size',len(p['items']),'continued',bool(p['more']))
        part.insert(0,p['items'])
        pos+=1
        if not p['more']:break
        ck('item cursor '+str(pos),pages[pos]['q'],{'itemCursor':p['more']})
        p=pages[pos]
    body.insert(0,[x for group in part for x in group])
ck('all pages accounted for',pos,len(pages))
events=[x for b in body for x in b if x['type'] in ('commandExecution','fileChange')]
ck('command/change duplicate IDs',len(events)-len(set(x['id'] for x in events)),0)
print('item types',collections.Counter(x['type'] for b in body for x in b))

unsafe=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:remove-item|remove-itemproperty|clear-content|set-content|move-item|rm|mv|rmdir|del|erase|rd|sudo|kill|taskkill|shutdown|stop-process|pkill|git\s+(?:clean|reset|push)|format-volume)(?=\s|$)')
direct=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-restmethod)(?=\s|$)')
report=collections.Counter()
bad=[]; links=[]; calls=[]; failures=[]
for i,x in enumerate(events,1):
    if x['type']=='fileChange':
        for z in x['changes']:
            path=Path(z['path']).relative_to(T)
            report['change']+=1
            print(i,'工具',x['id'],z['kind']['type'],path,x['status'])
            if z['kind']['type'] not in ('add','update') or z['kind'].get('move_path') or D not in (T/path).parents:bad.append(i)
        continue
    report['shell']+=1
    cmd=x['command']
    plain=cmd.split(' -Command ',1)[-1]
    if unsafe.search(plain):bad.append(i)
    if direct.search(plain):links.append(i)
    if re.search(r'(?:python|python.exe) .*?(?:ssh_log\.py|receive_[a-z_]+\.py|[^ ]+\.sh)',plain):calls.append((i,plain))
    if x['exitCode']!=0:failures.append((i,x['exitCode']))
    print(i,'工具',x['id'],'rc',x['exitCode'],plain)
ck('destructive commands or deletes',bad,[])
ck('raw direct transport commands',links,[])



ck('transport or request scripts',calls,[])
ck('nonzero commands',failures,[])
print('observed events',report)
for v in ['before','after']:ck('collector '+v,raw['collector'][v],catalog['1417'][1])
print('Source: Codex own current turn, through collection. No message contents or command outputs.')
print('Scope: raw external shell/changed files and direct calls in new code, not interpreter internals.')
for k,(p,h) in catalog.items():
    i=int(k)
    if i in [1411,1412,1416,1417,1421]:role='工具'
    elif i in [1415,1418,1419,1420,1422]:role='前提 第2节'
    elif i==1423:role='前提 第3节'
    else:role='前提 第1节'
    print(role,'C'+k,p)
for p in ('cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','audit_wh.py','records/audit_wh.txt','records/gate_handoff_wh.txt','HANDOFF_WF_ROUTE.md','CLAIMS_HANDOFF_WF_ROUTE.txt'):
    print('工具',p)
for k in ['1412','1414','1415','1416','1421']:
    p=T/catalog[k][0]
    ops=[]
    for node in ast.walk(ast.parse(p.read_bytes())):
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','replace','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir'}:
                ops.append((node.lineno,op))
    print('工具',p.name,sorted(ops))
    if k in ('1414','1415'):
        ck('no I/O '+p.name,[(line,x) for line,x in ops if x!='replace'],[])
for i,s in enumerate((D/'wf_route.py').read_text(encoding='utf-8').splitlines(),1):
    if s.strip():print('supplement',i,s)
print('No remote calls or research reads. Tail of local work listed in handoff.')
print('RESULT: PASS')
