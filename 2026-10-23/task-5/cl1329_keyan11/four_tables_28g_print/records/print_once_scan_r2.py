from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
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

import os,collections,re,json,datetime,ast
catalog={
 "1200": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRINT_28G_PC_r2.md",
  "adbe99d81710bb97196f7c57f00fc2c86f3df8b47ed69a0d51bb05cb6b78134b"
 ],
 "1201": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRINT_28G_PC_r2.txt",
  "8dcea47e1896c99aa66beded085dd68d1b18c719295c98c5863bf7ce41c402ac"
 ],
 "1202": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_print_28g.json",
  "87c937edb797e35c94eaf926245f31388b5b29581f617ddda01a373734ea4f6b"
 ],
 "1212": [
  "cl1329_keyan11/four_tables_28g_print/print_pair.sh",
  "346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40"
 ],
 "1213": [
  "cl1329_keyan11/four_tables_28g_print/receive_pair.py",
  "9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f"
 ],
 "1217": [
  "cl1329_keyan11/four_tables_28g_print/PLAN_PRINT_PC.md",
  "3bedb8af6979cee5995cefb3867d827f1379c13ff79dac4ccc97032190afeb6e"
 ],
 "1218": [
  "cl1329_keyan11/four_tables_28g_print/CLAIMS_PLAN_PRINT_PC.txt",
  "bde5574b4fea062bd7695a67b362752236d9f215c5ca0453e9cdefb462e849ea"
 ],
 "1220": [
  "cl1329_keyan11/four_tables_28g_print/records/prove_print.txt",
  "05cd9c577db6e7485c688839c656f167909bcccd6f110035a06d1870e9a4fbaf"
 ],
 "1224": [
  "cl1329_keyan11/four_tables_28g_print/HANDOFF_PRINT_PC.md",
  "e0a846d110e05ef3ea56700c06b7aede043c7016f0ab8e036c2ed4290ee25a04"
 ],
 "1225": [
  "cl1329_keyan11/four_tables_28g_print/CLAIMS_HANDOFF_PRINT_PC.txt",
  "25bf797ad1a4adda4028ea0dc40461e2bd3c452b1314763d52f35d74c92995b7"
 ],
 "1250": [
  "cl_mainline_coord_resume_20261226/takeover/RUN_PRINT_PAIR_28G_r3.md",
  "9156a76514436e49a8c740f1c18881d7474761b1b6b2a32de1f72e10dbcc160d"
 ],
 "1251": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RUN_PRINT_PAIR_28G_r3.txt",
  "5555025d443386a22a13756675bc9f99451fc74baf63e2682029a89b2d241382"
 ],
 "1253": [
  "cl_mainline_coord_resume_20261226/takeover/records/acl_native_module_print28g.txt",
  "62ac5892ccbe7bbd40930abe9bf377168a0d05e24266dd21776ab14da12af517"
 ],
 "1254": [
  "cl_mainline_coord_resume_20261226/takeover/records/print28g_prior_01.txt",
  "0cc25543deb67a85b1811ae25a322ce03745b247f167ba57a4af54562478cdb6"
 ],
 "1255": [
  "cl1329_keyan11/four_tables_28g_print/records/print_once_zero.py",
  "056e0e534717050219e5de3590974de5230d2ddf4aefce2bdf15bd83066ab412"
 ],
 "1256": [
  "cl1329_keyan11/four_tables_28g_print/records/print_once_zero.txt",
  "3e035c6671d8a8b608a5efceff62573bbd7e5b04198eba23cfc7dae56cc9bca4"
 ],
 "1257": [
  "cl1329_keyan11/four_tables_28g_print/records/print_once_observation.json",
  "b4af8ebfb953907a005ae403dd2acdebb80bee49c831ffb6fc7ad25534e95f40"
 ],
 "1258": [
  "cl1329_keyan11/four_tables_28g_print/records/print_once_pages.js",
  "19cf944ce01fcbea74244dbae7dc68894770197d487a455348808bf9e81dc45e"
 ],
 "1259": [
  "cl1329_keyan11/four_tables_28g_print/records/print_once_session.json",
  "7c7504b6294cced7c8327235b6790b78209e8453d8676e5ff027bdb5e41e8e29"
 ],
 "1260": [
  "cl1329_keyan11/four_tables_28g_print/records/gate_local_g.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "1800": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
}
print('Only this PRINT28G execution turn through collection of local tools. No intake folder, private logs or research inputs opened by audit.')
for k,(p,h) in catalog.items():
    ck(k+' '+p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
raw=json.loads((R/'print_once_session.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],['01a2bbb8-1f14-75b1-86fd-fbded8a81c8f'])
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
            if z['kind']['type'] not in ('add','update'):bad.append(i)
        continue
    report['shell']+=1
    cmd=x['command']
    plain=cmd.split(' -Command ',1)[-1]
    if unsafe.search(plain):bad.append(i)
    if direct.search(plain):links.append(i)
    if re.search(r'(?:python|python.exe) .*?(?:ssh_log\.py|receive_pair\.py|print_pair\.sh)',plain):calls.append((i,plain))
    if x['exitCode']!=0:failures.append((i,x['exitCode']))
    print(i,'工具',x['id'],'rc',x['exitCode'],plain)
ck('destructive commands or deletes',bad,[])
ck('raw direct transport commands',links,[])


ck('one receiver',len(calls),1)
ck('nonzero commands',failures,[])
print('observed events',report)
order=(T/catalog['1250'][0]).read_text(encoding='utf-8-sig').splitlines()
obs=json.loads((R/'print_once_observation.json').read_bytes())
ck('two lines as signed',obs['cmd'].splitlines(),order[11:13])
ck('entry and module setting in same shell record',order[12] in calls[0][1] and '$env:PSModulePath=$env:SystemRoot+' in calls[0][1] and 'WindowsPowerShell' in calls[0][1],True)
def local_clock(s):
    if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{7}[+-]\d\d:\d\d',s):
        raise ValueError('local precision')
    return datetime.datetime.fromisoformat(s[:26]+s[27:]),int(s[26])
start,end=[local_clock(obs[k]) for k in ('start','end')]
base=datetime.datetime(2026,12,28,16,15,tzinfo=datetime.timezone(datetime.timedelta(hours=8)))
print('local clock bracket',obs['start'],obs['end'],'expected intake',base.isoformat(),'to',(base+datetime.timedelta(minutes=60)).isoformat())
ck('within window and ordered',(base,0)<=start<(base+datetime.timedelta(minutes=60),0) and end>=start,True)
ck('actual terminal',obs['res']['exit_code'],0)
ck('only fixed administrative line',obs['res']['output'].replace('\r\n','\n'),'PRINT28G OK\n')
ck('no outstanding local process','session_id' in obs['res'],False)
print('BINDINGS 1 authority and prior tests, 2 terminal and custody, 3 own audit.')
for k,(p,h) in catalog.items():
    n=int(k)
    use='工具' if n in {1255,1260,1800} else '背景' if n in {1224,1225} else '前提 第3节' if n in {1258,1259} else '前提 第2节' if n in {1212,1213,1257} else '前提 第1节'
    print(use,'C'+k,p)
print('前提 第2节 C1252 fixed wrapper checked by C1255 and C1213, not re-opened by this scan.')
print('前提 第2节 server request C1212 lines 1 through',len((D/'print_pair.sh').read_bytes().splitlines()),'only, local bracket above.')
print('工具 Receiver private() checks ACL in native PowerShell. Receiver alone verifies request, streams, meta and three independent exclusive readbacks. No private contents or log hashes copied to audit.')
for k in ['1212','1213','1255','1260']:
    name=T/catalog[k][0]
    b=name.read_bytes()
    if name.suffix=='.sh':b=b.split(b"<<'END_PRINT_PC'\n",1)[1].split(b"\nEND_PRINT_PC\n",1)[0]
    for node in ast.walk(ast.parse(b)):
        if isinstance(node,ast.Call):
            last=getattr(node.func,'attr',getattr(node.func,'id',None))
            if last in {'run','Popen','system','remove','rmdir','unlink','rename','move','rmtree','write_text','write_bytes','exec','open','mkdir','write_new','main','fdopen','private'}:
                print('工具 C'+k,name.name,node.lineno,last)
for file in ['cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','records/print_once_scan.py','records/print_once_scan.txt','records/print_once_gate.txt']:print('工具',file)
print('No missing administrative evidence. Snapshot materialization, audit and closing document/gate after cutoff listed in handoff.')
print('RESULT: PASS')
