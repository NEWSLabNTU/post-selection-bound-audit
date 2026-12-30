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
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1902": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1903": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1937": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "2400": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_TO_EXECUTION_28K.md",
  "68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"
 ],
 "2401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_TO_EXECUTION_28K.txt",
  "ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"
 ],
 "2402": [
  "cl1329_keyan11/aux_nd_28j/HANDOFF_AUX_J.md",
  "e6d922ce71adf87c66e7320abb1881dc3cd505bc5895b4001591611b5491161f"
 ],
 "2403": [
  "cl1329_keyan11/aux_nd_28j/CLAIMS_HANDOFF_AUX_J.txt",
  "3b75710c68dfb4638399eb5953ee19fea52725a2b6336638166e8a88d181b52f"
 ],
 "2441": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "2443": [
  "cl1329_keyan11/aux_nd_28k/gate_k.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2447": [
  "cl1329_keyan11/aux_nd_28k/records/verify_k.txt",
  "5a704536c42ece793108e07ce9192c9bd05c581c0f819def34decb620a5dad02"
 ],
 "2500": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md",
  "48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed"
 ],
 "2501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt",
  "ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c"
 ],
 "2502": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "2503": [
  "cl1329_keyan11/aux_nd_28k/CLAIMS_HANDOFF_AUX_K.txt",
  "62580952442ee52e3f7b46452de4bfe8f87e125db12955c8d96b16c54bbbc623"
 ],
 "2504": [
  "cl1329_keyan11/aux_nd_28k_pass/zero_pass.py",
  "00771a5e93a2fdc1502b92d43cd1b24019ae6c35bead9553b6fcd24322f31810"
 ],
 "2505": [
  "cl1329_keyan11/aux_nd_28k_pass/records/zero_pass.txt",
  "097043216796b7fe9e9f8d09ba3415689d49284c36358c14b296b7cbf768ee31"
 ],
 "2506": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "2507": [
  "cl1329_keyan11/aux_nd_28k_pass/verify_pass.py",
  "5517802468d49b60e9a99adfafb94585bda547e19cad1c545b0e7aa877c45a75"
 ],
 "2508": [
  "cl1329_keyan11/aux_nd_28k_pass/gate_k.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2509": [
  "cl1329_keyan11/aux_nd_28k_pass/PLAN_PASS.md",
  "020ba56e29c3206dffc30a36c870d849516ed043f67e3503a85942209e87ec9a"
 ],
 "2510": [
  "cl1329_keyan11/aux_nd_28k_pass/CLAIMS_PLAN_PASS.txt",
  "d32b6ea3b1e0223eb1cfa6a53714922afb6adab4304f79f62298127a87ae0387"
 ],
 "2511": [
  "cl1329_keyan11/aux_nd_28k_pass/records/gate_plan_pass.txt",
  "d0b71faf76dc3191ebf4400108cc0a86fc982108210def1cbb0ea8d1c4816fdd"
 ],
 "2512": [
  "cl1329_keyan11/aux_nd_28k_pass/records/verify_pass.txt",
  "1efbd734a9eee838967156de968699bc0461af06f6fe2a4566950371fcdca2d1"
 ],
 "2513": [
  "cl1329_keyan11/aux_nd_28k_pass/pages_pass.js",
  "f703d714f1106573714eb5383bdf989268c6b101ebbb70aa506def96d2218caf"
 ],
 "2514": [
  "cl1329_keyan11/aux_nd_28k_pass/records/session_pass.json",
  "08dbddf1587e38f85b6f6ece51aaf252b93ce76a1a6932decc6e807c99385929"
 ],
 "2530": [
  "cl1328_wf_origin/aux_wf_28k/HANDOFF_WF_28K.md",
  "cd6267e3f183dc3ca71ded5e25b454c3398871814a06eb7702154bba7c0149af"
 ],
 "2531": [
  "cl1328_wf_origin/aux_wf_28k/CLAIMS_HANDOFF_WF_28K.txt",
  "89a9a241d97ce768303dfbcdbe4bb3994247fb9817f51a5922b11958afb549c3"
 ],
 "2532": [
  "cl1329_keyan11/aux_nd_28k_pass/zero_role.py",
  "1becbf606281062f7b04d911b9f3ad3127937177f72c2b4da6d921381d52a75c"
 ],
 "2533": [
  "cl1329_keyan11/aux_nd_28k_pass/records/zero_role.txt",
  "20b52f5fe4bd1cd8f594d83e0fefb292334de37a64d0ad6717ad118a16476c4a"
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
data=json.loads((R/'session_pass.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],['01a2bd44-3d3c-7861-9571-81a6aac1e3e9'])
ck('start',data['first'],data['turns'][0])
for when in ['before','after']:
    ck(when,data['collector'][when],ref['2513'][1])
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
            if D not in path.parents:bad.append(i)
            if kind=='update':
                if frozen or path not in drafts or path.name not in ('verify_pass.py','one_pass_k.py') or c['kind'].get('move_path'):bad.append(i)
            elif kind!='add':bad.append(i)
            if kind=='add':drafts.add(path)
            if path.name=='PLAN_PASS.md':frozen=True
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
ck('calls',Counter(ran),Counter(['zero_pass.py','zero_role.py','gate_k.py','verify_pass.py']))
ck('draft updates',totals['update'],0)
print('背景 同轮 V8 已持原交接、工具范本与手例布局仅供定位，均未执行旧验收。手补上轮脚本范本页 pages_k.js、audit_k.py、verify_k.py 与 PLAN_K.md 取自已持会话片段，本轮未另开这些旧件。')
for k,(p,h) in ref.items():
    i=int(k)
    if i in (1902,1903,2443,2504,2507,2508,2513,2532): role='工具'
    elif i in (2400,2401,2402,2403,2530,2531,2533): role='前提 独立 A21 文字回报'
    elif i==2514:role='前提 第4节 本轮会话底单'
    elif i in (2509,2510,2511,2512):role='前提 第3节 首次合成验收'
    elif i in (1641,1714,1937,1939,2441,2506):role='前提 第2节 各格入口与同一归约'
    elif i==2447:role='背景 原合成结果仅复用'
    else:role='前提 第1、2节 续单范围及既有前提'
    print(role,'C'+k,p,h)
    ck('C'+k,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
rows=raw(2512)
for tag in ('PASS ','REJECT '):
    ck(tag+' total',sum(s.startswith(tag) for s in rows),8)
ck('verify exit',rows[-1],'exit observed 0 expected 0')
for i,s in enumerate(raw(2506),1):
    if s.startswith('def '):print('entry',i,s)
for i in (2504,2532,2506,2507,2508,2441,1937,1939,1641,1714):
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
rec=raw(2510)
ck('plan binding',rec[1],'draft sha256 after fill: '+ref['2509'][1])
ck('plan tail',rec[-1],'RESULT: PASS')
print('来源 Codex read_thread 本轮派发至取页，只读本会话命令、变更及事件元信息。见 session_pass.json。')
print('工具 取页后手补 pages_pass.js 后摘要与回读、records/session_pass.json 存档及摘要、audit_pass.py 新增和执行、records/audit_pass.txt 输出与回读。')
print('工具 终稿新增与散列 HANDOFF_ONE_PASS_K.md、gate_k.py 及绑定文证工具、相邻 CLAIMS_HANDOFF_ONE_PASS_K.txt 与 records/gate_end_pass.txt 由终稿文证另记，依实际退出和回读。')
print('未覆盖 其他会话、系统进程、隐式库加载、V8 内部编辑操作。未运行现场程序、无本轮服务器命令和 SSH 行段，未证项不据此宣称文件不存在。本轮无应有而缺失的指定文件。')
print('RESULT: PASS')
