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
ref={
 "1700": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PAIRING_AND_KEY_28I_R2.md",
  "51a33c3dcd6e2d7031215df697a885a1aad270d94292f06e1f76c10a806d5746"
 ],
 "1701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PAIRING_AND_KEY_28I_R2.txt",
  "00e8f56a17aa680fb45d52da075b522e43e70ad300896c1cfcdca9ea49e02c65"
 ],
 "1702": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "1703": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "1704": [
  "cl1329_keyan11/aux_28i/HANDOFF_AUX_I.md",
  "5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479"
 ],
 "1705": [
  "cl1329_keyan11/aux_28i/CLAIMS_HANDOFF_AUX_I.txt",
  "45efb737a9262cf8b95aeb7c77241ba0fc62a7b1f1ae9826bf675caeb00b1e0f"
 ],
 "1706": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1707": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_28i.json",
  "86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311"
 ],
 "1708": [
  "cl1329_keyan11/aux_28i/PLAN_AUX_I.md",
  "2ac7051c5b03c18ff8d2dbee9ca5e351b430672c6dc1dfcda0faaf42eab965e9"
 ],
 "1709": [
  "cl1329_keyan11/aux_28i/CLAIMS_PLAN_A25_KEY.txt",
  "e8af02573be5e384d12d5b272c1c0a0079bcc554a76f588974f55730a3f71c80"
 ],
 "1710": [
  "cl1329_keyan11/aux_28i/records/verify_key.txt",
  "7f42468237739b2167180be50415fccf9a016e51933e0b6831b68a52fe49866b"
 ],
 "1711": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1712": [
  "cl1329_keyan11/aux_28i_key/zero_key.py",
  "0655808f95c89b47f3f905a8c35463314b7b81f94cd69c8aa03ae1afdd095790"
 ],
 "1713": [
  "cl1329_keyan11/aux_28i_key/records/zero_key.txt",
  "a546d3514bc08c3b5889c93c60564504dcc58369f80998aeb7db18a123f7614f"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1715": [
  "cl1329_keyan11/aux_28i_key/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1716": [
  "cl1329_keyan11/aux_28i_key/verify_key.py",
  "9ee8311d5b6d13c9d55300866c659b9eaddec76b2b350d99acf416f33c0ae2ed"
 ],
 "1717": [
  "cl1329_keyan11/aux_28i_key/PLAN_A25_KEY.md",
  "24d957c657bdc95df15a374076c8cd0f2929cc1c37fbddb20d6283d0e6a88175"
 ],
 "1718": [
  "cl1329_keyan11/aux_28i_key/CLAIMS_PLAN_A25_KEY.txt",
  "28c0e6399e1bafa02472db86193127e9bf67fc6363a2dc7124470b6337ee14f7"
 ],
 "1719": [
  "cl1329_keyan11/aux_28i_key/records/gate_key_plan.txt",
  "81cebcb7dea9de2b87d7c5df168d204bbb612a85eb7721096523b81d591a062e"
 ],
 "1720": [
  "cl1329_keyan11/aux_28i_key/records/verify_key.txt",
  "b95e56c6006de290a1f8f645f13adfca8eea161a48baccc6b944eacbf6e03b98"
 ],
 "1721": [
  "cl1329_keyan11/aux_28i_key/records/key_only.diff",
  "ae7e73138497c8539a50fb8091636dac9edc7453bd01f9706ae9dcc4c2caa869"
 ],
 "1722": [
  "cl1329_keyan11/aux_28i_key/pages_key.js",
  "1fab089cfcdfb51c7b6e1b701edc2c812d07c97687b2659d5fa363147c7d3341"
 ],
 "1723": [
  "cl1329_keyan11/aux_28i_key/records/session_key.json",
  "eb98ab45d04acbd1aeec66801a84257e8cf8637ada60b883e3d5383ad21425fb"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json, ast, re
from collections import Counter
for k,(p,h) in ref.items():
    ck('C'+k+' '+p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
for name,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),
               ('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    print('工具',name,h)
data=json.loads((R/'session_key.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],['01a2bd08-9633-7f02-b782-521baf802cb1'])
ck('start',data['first'],data['turns'][0])
for when in ['before','after']:
    ck(when,data['collector'][when],ref['1722'][1])
items=[]
cursor={}
for page in data['pages']:
    ck('page',page['q'],cursor)
    ck('turn',page['tid'],data['first'])
    cursor={'itemCursor':page['more']}
    items=page['items']+items
ck('remaining',bool(cursor['itemCursor']),False)
print('Source',data['source'],'pages',len(data['pages']),'items',Counter(x['type'] for x in items))
events=[x for x in items if x['type'] in ('commandExecution','fileChange')]
ck('duplicate event ids',len(events)-len(set(x['id'] for x in events)),0)
unsafe=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:remove-item|remove-itemproperty|clear-content|set-content|move-item|rm|mv|rmdir|del|erase|rd|sudo|kill|taskkill|shutdown|stop-process|pkill|git\s+(?:clean|reset|push)|format-volume)(?=\s|$)')
direct=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-restmethod|ssh_log.py)(?=\s|$)')
bad=[]; networking=[]; trouble=[]; ran=[]
totals=Counter()
for i,x in enumerate(events,1):
    if x['type']=='fileChange':
        for c in x['changes']:
            path=Path(c['path'])
            print(i,'工具',x['id'],c['kind'],path,x['status'])
            totals['files']+=1
            if D not in path.parents or c['kind']['type']!='add':bad.append(i)
        continue
    cmd=x['command'].split(' -Command ',1)[-1]
    totals['commands']+=1
    print(i,'工具',x['id'],x['exitCode'],cmd)
    if unsafe.search(cmd):bad.append(i)
    if direct.search(cmd):networking.append(i)
    if x['exitCode']!=0:trouble.append(i)
    ran+=re.findall(r'python -B -X utf8 ([\w.]+)',cmd)
print('observed',totals)
ck('destructive, out-of-scope changes',bad,[])
ck('direct connections',networking,[])
ck('command failures',trouble,[])
ck('invocations',ran,['zero_key.py','gate_i.py','verify_key.py'])
for i in (1712,1714,1715,1716):
    path=T/ref[str(i)][0]
    ops=[]; imports=[]
    for node in ast.walk(ast.parse(path.read_bytes())):
        if isinstance(node,ast.Import):imports.extend(x.name for x in node.names)
        if isinstance(node,ast.ImportFrom):imports.append(node.module)
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir','import_module','__import__'}:
                ops.append((node.lineno,op))
    print('工具',path.name,imports,ops)
    allowed=set() if i==1714 else {'read_bytes','read_text'}
    if i==1715:allowed.add('run')
    if i==1716:allowed.add('open')
    ck('unlisted operations '+path.name,[o for o in ops if o[1] not in allowed],[])
lines=(R/'verify_i.txt').read_text(encoding='utf-8-sig').splitlines()
cases=[s for s in lines if s.startswith('case ')]
ck('total',len(cases),25)
ck('expected rejection',sum(not s.endswith(('expected True','expected False')) for s in cases),22)
ck('independent old comparison examples',sum(s.startswith('numpy comparison alone ') for s in lines),3)
ck('acceptance',lines[-3],'RESULT: PASS')
ck('gate/plan file', (D/'CLAIMS_PLAN_AUX_I.txt').read_text(encoding='utf-8-sig').splitlines()[-1],'RESULT: PASS')
for k,(p,h) in ref.items():
    j=int(k)
    if j in (1706,1712,1715,1716,1722):role='工具'
    elif j in (1700,1701,1702,1703,1704,1705,1707,1708,1709,1710,1713):role='前提 §1'
    elif j==1723:role='前提 §3'
    else:role='前提 §2'
    print(role,'C'+k,p)
for p in ['cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py',
          'records/session_key.json','audit_key.py','records/audit_key.txt','HANDOFF_A25_KEY.md','CLAIMS_HANDOFF_A25_KEY.txt','records/gate_key_end.txt']:
    print('工具',p)
print('背景 复用本会话上轮已读工具定义。当前回合未另开旧程序作执行。')
print('Scope: current Codex turn to snapshot. No tool output or message bodies. No SSH. Post-snapshot readback, scan, draft and gate outside snapshot, accounted above.')
print('RESULT: PASS')
