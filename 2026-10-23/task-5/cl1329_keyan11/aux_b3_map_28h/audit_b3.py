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
 "1500": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_B3_STATIC_28H.md",
  "5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d"
 ],
 "1501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_B3_STATIC_28H.txt",
  "b5af5ba9de539a6f6c5311ebf8b7e0862e11953c160136afa345ee1d989068ef"
 ],
 "1502": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1503": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_REGISTER_20261228_r3.md",
  "7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"
 ],
 "1504": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r10.html",
  "8983347b742589d4fb9d4f8861f4a0d3115f4c12239586dc64501379b175b565"
 ],
 "1505": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1506": [
  "cl1329_keyan11/aux_b3_map_28h/zero_b3.py",
  "e5542443ec9ef41a3a5df63ce986751aea6c1b6dab8fe0887820ad68ce29bae3"
 ],
 "1507": [
  "cl1329_keyan11/aux_b3_map_28h/records/zero_b3.txt",
  "8169d001709540af7376c24b1184eefac39d3b4925837d51517c8d11adf3f0b3"
 ],
 "1508": [
  "cl1329_keyan11/aux_b3_map_28h/index_b3.py",
  "98feee7476da8b23cb422f4f47716c251363acef65e13f603615d8ed05d552ee"
 ],
 "1509": [
  "cl1329_keyan11/aux_b3_map_28h/records/index_b3.txt",
  "582375064ab49151d8ec16afbb3af4ca902350f830e4bbfda09b4059b0d68e97"
 ],
 "1510": [
  "cl1329_keyan11/aux_b3_map_28h/map_b3.py",
  "d94b35bc6c75de6945af1be9c241adbcc4021bbbc3629224cee5e63169cd874a"
 ],
 "1511": [
  "cl1329_keyan11/aux_b3_map_28h/records/map_b3.txt",
  "0edd3ce045c53545d63db3ef7d606d2da224b094945fab6a25c827a6f25db50d"
 ],
 "1512": [
  "cl1329_keyan11/aux_b3_map_28h/definitions_b3.py",
  "0fe3be290ec5d4ca2474b67dfd026b5b9ace1f5c606f94573ac64c5b5d2a8104"
 ],
 "1513": [
  "cl1329_keyan11/aux_b3_map_28h/records/definitions_b3.txt",
  "a8d1db0df38873240bfdee08fd9498e457354601ad7ade0fb11daf2de40774c7"
 ],
 "1514": [
  "cl1329_keyan11/aux_b3_map_28h/gate_h.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1515": [
  "cl1329_keyan11/aux_b3_map_28h/pages_b3.js",
  "c235caef75334f9ffbf73f6960c38a8925b776c1f5956918c766b184141e32ce"
 ],
 "1516": [
  "cl1329_keyan11/aux_b3_map_28h/records/session_b3.json",
  "da2ce8bdbe21e9f19fbf8b459c3bf501b005d845e9e216d99532c1dd7f2c08e6"
 ]
}
for k,(p,h) in catalog.items():
    ck(k+' '+p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
raw=json.loads((R/'session_b3.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],['01a2bc09-3279-7b50-a350-d915e739502d'])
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
for v in ['before','after']:ck('collector '+v,raw['collector'][v],catalog['1515'][1])
print('Source: Codex own current turn, through collection. No message contents or command outputs.')
print('Scope: raw external shell/changed files and direct calls in new code, not interpreter internals.')
for k,(p,h) in catalog.items():
    i=int(k)
    if i in (1505,1506,1508,1510,1512,1514,1515):role='工具'
    elif i==1503:role='背景 仅摘要'
    elif i in (1500,1501,1507):role='前提 第1节'
    elif i==1516:role='前提 第3节'
    else:role='前提 第2节'
    print(role,'C'+k,p)
for p in ('cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','audit_b3.py','records/audit_b3.txt','records/gate_b3.txt','HANDOFF_B3_STATIC_H.md','CLAIMS_HANDOFF_B3_STATIC_H.txt'):
    print('工具',p)
for k in ('1506','1508','1510','1512','1514'):
    p=T/catalog[k][0]
    ops=[]
    modules=[]
    for node in ast.walk(ast.parse(p.read_bytes())):
        if isinstance(node,ast.Import):modules.extend(z.name for z in node.names)
        if isinstance(node,ast.ImportFrom):modules.append(node.module)
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir','import_module','__import__'}:
                ops.append((node.lineno,op))
    print('工具',p.name,sorted(ops),modules)
    ck('no import of the subject '+p.name,[z for z in modules if 'b2_item4b' in z],[])
    if k!='1514':ck('only static file reads '+p.name,[x for x in ops if x[1] not in ('read_text','read_bytes')],[])
ck('single selected rows',[s.split()[1] for s in (R/'map_b3.txt').read_text(encoding='utf-8-sig').splitlines() if s.startswith('scope ')],['A09','A10','A11','A24','A25','A26','A27'])
print('Static audit only. Not a test of the subject. Snapshot save, audit, closing note and gate after cutoff listed separately.')
print('RESULT: PASS')
