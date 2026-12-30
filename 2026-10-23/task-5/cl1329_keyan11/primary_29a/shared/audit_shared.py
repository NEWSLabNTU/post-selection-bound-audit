from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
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
 "16": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "185": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "2900": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "2901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2903": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md",
  "a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2919": [
  "cl1329_keyan11/primary_29a/records/contract29.txt",
  "3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac"
 ],
 "2920": [
  "cl1329_keyan11/primary_29a/gate_k.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2924": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "2940": [
  "cl1329_keyan11/primary_29a/records/session29.json",
  "3f92037fa626e68862be6b1d70af97059b36748ce3c0693e7bd6459d89376645"
 ],
 "2941": [
  "cl1329_keyan11/primary_29a/audit29.py",
  "85a20bfb5ec17336353e47758531a7f060e62ceadcc3be3f576894004ee9a9d3"
 ],
 "2942": [
  "cl1329_keyan11/primary_29a/records/audit29.txt",
  "b741eeed8755b835721c49a891bbee22bffcbeb9875d66ee1869a9821b5ba84a"
 ],
 "2943": [
  "cl1329_keyan11/primary_29a/HANDOFF_P12_29A.md",
  "8e20bffcaa61e99cefb92b6e4ea62f1dd64d2c3576cfd9cd702776eb0c59f5af"
 ],
 "2944": [
  "cl1329_keyan11/primary_29a/CLAIMS_HANDOFF_P12_29A.txt",
  "c632382aec51019dfe6d7d575ab74cfc36e0d6bf709d2c6ac8b638aea91e07c5"
 ],
 "2945": [
  "cl1329_keyan11/primary_29a/records/gate_end29.txt",
  "b8e217336333b3c9f5881e1a757bb84e384faf4042dad46dc42b806d8e61fadf"
 ],
 "2950": [
  "cl_mainline_coord_resume_20261226/takeover/P12_SHARED_TARGET_29A_ADD.md",
  "3cbe25b90ed4c2f9196e97bbc503023f1a16eddfd3e1d1472a70fa419a7abf98"
 ],
 "2951": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SHARED_TARGET_29A_ADD.txt",
  "6fc8e21cad146d587a46283a34410b849eebee712800f635efb37061f3aa31db"
 ],
 "2952": [
  "cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ],
 "2953": [
  "cl1329_keyan11/primary_29a/zero_shared.py",
  "f92e8de52db251aa770535ad57f46a5e9fbae4ff68a31ba30bca469bb2de34ef"
 ],
 "2954": [
  "cl1329_keyan11/primary_29a/records/zero_shared.txt",
  "e4b44522936f381d06611b816c20ddc9440240b75600cc7db4b8a857606d149d"
 ],
 "2955": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "2956": [
  "cl1329_keyan11/primary_29a/shared/verify_shared.py",
  "a5bb5bc1ca519beb45bfd36c2c4c00ed97add9508a07aa6785f623fbec9751f3"
 ],
 "2957": [
  "cl1329_keyan11/primary_29a/shared/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "2958": [
  "cl1329_keyan11/primary_29a/shared/PLAN_SHARED_29A.md",
  "6f46f8b62f52cdd6c86930c8e262465b4f88c08fec3aed25c0a1346900857743"
 ],
 "2959": [
  "cl1329_keyan11/primary_29a/shared/CLAIMS_PLAN_SHARED_29A.txt",
  "fc0a388f7c956119b97921e315b651c5939e62963528f1b17b5a25af7d1c96a0"
 ],
 "2960": [
  "cl1329_keyan11/primary_29a/shared/records/gate_plan_shared.txt",
  "cf3654b7d7a3d696c7a9fa1ed26f53366b8a6d352c6bca0b7a460761e0719521"
 ],
 "2961": [
  "cl1329_keyan11/primary_29a/shared/records/verify_shared.txt",
  "763541d8fef1f5a1627179cf468628a7122fd389b759a8a0ef14f1f77f0fc9f0"
 ],
 "2962": [
  "cl1329_keyan11/primary_29a/shared/pages_shared.js",
  "028e2d53015c37a0f88de3350de0d61d12ae09f83c42c7f67c88562b4277b355"
 ],
 "2963": [
  "cl1329_keyan11/primary_29a/shared/records/session_shared.json",
  "d60879d898cf9597fd14f86c914b082788dae37636ed25df1fe77464cae76f79"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json, re, ast
from collections import Counter
for name,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),
               ('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    print('工具',name,h)
data=json.loads((R/'session_shared.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],['01a2bd6c-3637-7500-b0bc-5ca6cd7b1f27'])
ck('start',data['first'],data['turns'][0])
for when in ['before','after']:
    ck(when,data['collector'][when],ref['2962'][1])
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
drafts=set(); frozen=False; bad=[]; networking=[]; trouble=[]; ran=[]
totals=Counter()
for i,x in enumerate(events,1):
    if x['type']=='fileChange':
        for c in x['changes']:
            path=Path(c['path'])
            print(i,'工具',x['id'],c['kind'],path,x['status'])
            totals['files']+=1
            kind=c['kind']['type']
            if D.parent not in path.parents:bad.append(i)
            if kind=='update':
                if frozen or path not in drafts or path.name not in ('verify29.py','p12_bridge.py') or c['kind'].get('move_path'):bad.append(i)
            elif kind!='add':bad.append(i)
            if kind=='add':drafts.add(path)
            if path.name=='PLAN_P12_29A.md':frozen=True
            totals[kind]+=1
        continue
    cmd=x['command'].split(' -Command ',1)[-1]
    totals['commands']+=1
    print(i,'工具',x['id'],x['exitCode'],cmd)
    if unsafe.search(cmd):bad.append(i)
    if direct.search(cmd):networking.append(i)
    if x['exitCode']!=0:trouble.append((re.findall(r'python -B -X utf8 ([\w.]+)',cmd),x['exitCode']))
    ran+=re.findall(r'python -B -X utf8 ([\w.]+)',cmd)
print('observed',totals)
ck('destructive, out-of-scope changes',bad,[])
ck('direct connections',networking,[])


ck('shell failures',trouble,[])
ck('calls',Counter(ran),Counter(['zero_main.py','sources29.py','entry29.py','ports29.py','contract29.py','gate_k.py','show_draft29.py','writer_diff29.py','gate_k.py','verify29.py','audit29.py','gate_k.py','zero_shared.py','gate_k.py','verify_shared.py']))
ck('draft updates',totals['update'],0)
print('背景 首件条目与编辑自修详见 C2940 至 C2945，续件未再跑首件验收。')
for k,(p,h) in ref.items():
    i=int(k)
    if i in (2902,2920,2941,2953,2957,2962):role='工具'
    elif i in (2940,2942):role='前提 第4节 首件范围与扫描'
    elif i in (2956,2958,2959,2960,2961):role='前提 第3节 首次联合验收'
    elif i in (16,185,2916,2919,2924,2952,2955):role='前提 第2节 原列、主视图、共同目标'
    elif i==2963:role='前提 第4节 会话底单'
    else:role='前提 第1节 派单、第零步与首件界限'
    print(role,'C'+k,p,h)
    ck('C'+k,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
rows=raw(2961)
for tag,n in [('PASS ',32),('REJECT ',6)]:
    ck(tag+' total',sum(s.startswith(tag) for s in rows),n)
ck('exit',rows[-1],'exit observed 0 expected 0')
for j,x in enumerate(rows,1):
    if x.startswith(('origin ','during-call','joint groups','REJECT ','PASS AutoBot axial blank','PASS DenseTNT plane both','RESULT:')):print('verify_shared',j,x)
for j,x in enumerate(raw(2955),1):
    if x.startswith('def '):print('entry',j,x)
for i in (2953,2955,2956,2957,2924,16,2916):
    src=(T/ref[str(i)][0]).read_bytes()
    calls=[]
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir','import_module','__import__'}:
                calls.append((node.lineno,op))
    print('source operations',i,calls)
    ck('destructive operations '+str(i),[x for x in calls if x[1] in ('unlink','rename','rmdir','rmtree','kill','system','write_text','write_bytes')],[])
for f,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    p=T/'cl958_reviewer_tools_v6/r3'/f
    print('工具',p)
    read(p,h)
rec=raw(2959)
ck('plan binding',rec[1],'draft sha256 after fill: '+ref['2958'][1])
ck('plan tail',rec[-1],'RESULT: PASS')
print('来源 Codex read_thread 本轮至续件取页点，本会话命令、变更及事件元信息。原样见 records/session_shared.json。')
print('工具 手补 pages_shared.js 后摘要与回读、records/session_shared.json 存档及摘要、audit_shared.py 新增和执行、records/audit_shared.txt 输出与回读。')
print('工具 终稿新增与散列 HANDOFF_SHARED_29A.md、gate_k.py 及绑定文证工具、相邻 CLAIMS_HANDOFF_SHARED_29A.txt 与 records/gate_end_shared.txt 由终稿文证另记。')
print('未覆盖 其他会话、系统进程、隐式库加载、V8 内部编辑。首件工具首错见 C2943 第4节。本次无服务器命令和 SSH 行段。未核实物不据此宣称不存在，无应有而缺失的本轮指定文件。')
print('RESULT: PASS')
