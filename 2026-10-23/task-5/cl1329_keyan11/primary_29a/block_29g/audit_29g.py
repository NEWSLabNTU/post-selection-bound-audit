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
 "17": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "181": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "183": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2970": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_FOLLOW_ON_29D.md",
  "cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8"
 ],
 "2971": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_FOLLOW_ON_29D.txt",
  "995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35"
 ],
 "2975": [
  "cl1329_keyan11/primary_29a/plane_29d/records/contract_29d.txt",
  "07c4b48718289c1e241f7f3e12985108677c9955f6d5b40c9b6b470d0f8e8fc2"
 ],
 "2977": [
  "cl1329_keyan11/primary_29a/plane_29d/records/routes_29d.txt",
  "79ec199cf5027abfa18500cd3dbd1723924fd4c215305db58b31159604cdbf12"
 ],
 "2988": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "2998": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/HANDOFF_PLANE_29D_r2.md",
  "5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad"
 ],
 "2999": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/CLAIMS_HANDOFF_PLANE_29D_r2.txt",
  "2d54dbf791df2a50a6a6a940450e8257d04d52c606ba526630d40cadd021d622"
 ],
 "3000": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BLOCK_PLANE_29G.md",
  "58bb626f676096300d59ed1f81d511c5f8a94eace6d6de61e34ca9aec12820b4"
 ],
 "3001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BLOCK_PLANE_29G.txt",
  "5c212218453f318ee2bf093a44b94a2e86d7e26bf80d8c61fcc0be33857be7ea"
 ],
 "3002": [
  "cl1329_keyan11/primary_29a/block_29g/zero_29g.py",
  "3944f9a4969224284f79dc26cb3e93f66f318e345d1051a47c1714f8f02ce55e"
 ],
 "3003": [
  "cl1329_keyan11/primary_29a/block_29g/records/zero_29g.txt",
  "7977370086fe61c044077d0041603e686ffec5e3d1dcff17c3abe9adfa4f83c9"
 ],
 "3004": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3005": [
  "cl1329_keyan11/primary_29a/block_29g/draws_29g.py",
  "c9033a9ed89ad1b2b4bc025bf1f11655f60950c60fd6d789c5df619522d44e62"
 ],
 "3006": [
  "cl1329_keyan11/primary_29a/block_29g/records/pre_freeze_29g.txt",
  "9b0f57f2cd2eec7b4c00b145799217f00a457dd5d9f55c810aec103ffa976dc3"
 ],
 "3007": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3008": [
  "cl1329_keyan11/primary_29a/block_29g/verify_29g.py",
  "9c92b75124e0bdd2c6f1db56dca94dfe8add87149a050740d938a7dc823c8498"
 ],
 "3009": [
  "cl1329_keyan11/primary_29a/block_29g/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "3010": [
  "cl1329_keyan11/primary_29a/block_29g/PLAN_BLOCK_29G.md",
  "e32071ff3b4d9238129228d8f78dca0b5a48f705a6a01c95c3abf7a2c821a109"
 ],
 "3011": [
  "cl1329_keyan11/primary_29a/block_29g/CLAIMS_PLAN_BLOCK_29G.txt",
  "bde51911f280657c6d3309fcaa2b7b5bf0695615826e55062017d953fb13d922"
 ],
 "3012": [
  "cl1329_keyan11/primary_29a/block_29g/records/gate_plan_29g.txt",
  "81fac00a95a9c93e7591b3b861d763c6a9644b9fc59c67b9de85376ba9ab376f"
 ],
 "3013": [
  "cl1329_keyan11/primary_29a/block_29g/records/verify_29g.txt",
  "c0a06e6e8fe9b24b632b6e0fad77adcbb785036e4f137c894193eea00684d115"
 ],
 "3014": [
  "cl1329_keyan11/primary_29a/block_29g/pages_29g.js",
  "26366e73bf21610621f97d5a945a811705d82264d2f891c8c06ec067e20a9f8f"
 ],
 "3015": [
  "cl1329_keyan11/primary_29a/block_29g/records/session_29g.json",
  "80df5253febeaad12f89117a5779d8e157c9cf1e13479a07b7bbed85416ddc25"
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
data=json.loads((R/'session_29g.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],["01a2bd83-fda2-79a2-b269-8cd5aade5f33"])
ck('start',data['first'],data['turns'][-1])
for when in ['before','after']:ck(when,data['collector'][when],ref['3014'][1])
ck('one',len(data['pages']),1)
page=data['pages'][0]
ck('page',page['q'],{})
ck('tid',page['tid'],data['first'])
ck('more',page['more'],None)
items=page['items']
print('Source',data['source'],'pages',len(data['pages']),'items',Counter(x['type'] for x in items))
events=[x for x in items if x['type'] in ('commandExecution','fileChange')]
ck('duplicate event ids',len(events)-len(set(x['id'] for x in events)),0)
unsafe=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:remove-item|remove-itemproperty|clear-content|set-content|move-item|rm|mv|rmdir|del|erase|rd|sudo|kill|taskkill|shutdown|stop-process|pkill|git\s+(?:clean|reset|push)|format-volume)(?=\s|$)')
direct=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-restmethod|ssh_log.py)(?=\s|$)')
bad=[]; networking=[]; trouble=[]; ran=[]
allowed={T/p for p,h in ref.values()}
totals=Counter()
for i,x in enumerate(events,1):
    if x['type']=='fileChange':
        for c in x['changes']:
            path=Path(c['path'])
            print(i,'工具',x['id'],c['kind'],path,x['status'])
            totals['files']+=1
            kind=c['kind']['type']
            if kind!='add' or path not in allowed:bad.append(i)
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
ck('destructive, changes outside recorded new files',bad,[])
ck('direct connections',networking,[])


ck('failures',trouble,[])
ck('ran',ran,['zero_29g.py','gate_k.py','verify_29g.py'])
ck('draft updates',totals['update'],0)
for k,(p,h) in ref.items():
    i=int(k)
    if i in (2902,3002,3009,3014):role='工具'
    elif i in (2970,2971,2975,2977):role='背景 原派发与先前源码索引'
    elif i in (16,17,181,183,2916,2988,3004,3007):role='前提 第2节 公式、原接口及新部件'
    elif i in (3008,3010,3011,3012,3013):role='前提 第3节 验收计划及首次执行'
    elif i in (3005,3006,3015):role='前提 第4节 首稿差异及会话底单'
    else:role='前提 第1节 第零步与前件范围'
    print(role,'C'+k,p,h)
    ck('C'+k,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
for i in (2970,2998,3000,3010):doc(i)
from difflib import unified_diff
old=raw(3005)
new=raw(3007)
ck('only change',[j for j,(x,y) in enumerate(zip(old,new),1) if x!=y], [j for j,x in enumerate(old,1) if 'if r.proof is not None and r.point-h>plane.LIMIT' in x])
ck('one line',sum(x!=y for x,y in zip(old,new)),1)
ck('exact diff',new==[x.replace('if r.proof is not None and r.point-h>plane.LIMIT','if r.point-h>plane.LIMIT') for x in old],True)
print(*unified_diff(old,new,'draws_29g.py','reduce_29g.py',lineterm=''),sep='\n')
lines=raw(3013)
ck('exit',lines[-1],'exit observed 0 expected 0')
h=ref['3008'][1]
for k,pos in [('before',0),('after',-2)]:
    ck('verify '+k,lines[pos],f'{k} observed {h} expected {h}')
ck('acceptance tail',lines[-3],'RESULT: PASS')
for tag,n in [('AXES ',3),('DRAW ',2),('REJECT ',8)]:
    ck(tag+' total',sum(s.startswith(tag) for s in lines),n)
for j,x in enumerate(lines,1):
    if x.startswith(('AXES ','DRAW ','REJECT ','B sequence','C ','RESULT:')):print('verify',j,x)
for i in (3004,3007,3008):
    for j,x in enumerate(raw(i),1):
        if x.startswith(('def ','class ','    def ')):print('entry',i,j,x)
for i in (3002,3004,3007,3008,3009,2988,16,2916):
    calls=[]
    for node in ast.walk(ast.parse((T/ref[str(i)][0]).read_bytes())):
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
print('来源 Codex read_thread 本岗本轮至取页，原样见 records/session_29g.json，未取工具输出与消息正文。')
print('工具 取页后手补 pages_29g.js 后摘要、回读、records/session_29g.json 新增和摘要、audit_29g.py 及 records/audit_29g.txt 输出和回读。')
print('工具 本轮 HANDOFF_BLOCK_29G.md 新增、散列、gate_k.py 与所绑定程序、相邻 CLAIMS_HANDOFF_BLOCK_29G.txt 与 records/gate_end_29g.txt 终稿回执另记。')
print('未覆盖 V8 代码编辑、解释器与原生库隐式加载、其他会话和系统进程。无服务器命令、SSH 行段或应有而缺的本单指定文件。未核实物保持未证。')
print('RESULT: PASS')
