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
 "185": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "187": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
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
 "2915": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/accept16.py",
  "2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2917": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/oracle16.py",
  "e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791"
 ],
 "2924": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "2955": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "2966": [
  "cl1329_keyan11/primary_29a/shared/HANDOFF_SHARED_29A.md",
  "ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033"
 ],
 "2967": [
  "cl1329_keyan11/primary_29a/shared/CLAIMS_HANDOFF_SHARED_29A.txt",
  "b32fec2beeaeb10aa0c54118fbe1e24889797ba0b556e0dfe75a7eed89aa90f4"
 ],
 "2970": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_FOLLOW_ON_29D.md",
  "cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8"
 ],
 "2971": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_FOLLOW_ON_29D.txt",
  "995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35"
 ],
 "2972": [
  "cl1329_keyan11/primary_29d/zero_29d.py",
  "27e14924818e97d9513a9f98b808566f8f9943be7ea16d3db9e9003692c75407"
 ],
 "2973": [
  "cl1329_keyan11/primary_29d/records/zero_29d.txt",
  "ff59a50015e1ed95e26efd33d7e102302649ca560a63f4b056970ddcb8ccb87c"
 ],
 "2974": [
  "cl1329_keyan11/primary_29a/plane_29d/contract_29d.py",
  "92d6d509064f27cdb877f7c5ca952a66adb60904dea9decc8e29c9cec9fa2b68"
 ],
 "2975": [
  "cl1329_keyan11/primary_29a/plane_29d/records/contract_29d.txt",
  "07c4b48718289c1e241f7f3e12985108677c9955f6d5b40c9b6b470d0f8e8fc2"
 ],
 "2976": [
  "cl1329_keyan11/primary_29a/plane_29d/routes_29d.py",
  "bf41ba981c831bf960ccfb525e3a58f7d35f5d81457430a8fd38adc1c7f92b1e"
 ],
 "2977": [
  "cl1329_keyan11/primary_29a/plane_29d/records/routes_29d.txt",
  "79ec199cf5027abfa18500cd3dbd1723924fd4c215305db58b31159604cdbf12"
 ],
 "2978": [
  "cl1329_keyan11/primary_29a/plane_29d/plane_29d.py",
  "3bce433884b7d3a430fdf1c7c042ff41e1c9328d6a9ea6b6cd9e98e832248073"
 ],
 "2979": [
  "cl1329_keyan11/primary_29a/plane_29d/verify_plane.py",
  "5199be12938b34ec5972ea38475655795fb707d29ddddb2882a76a47cf8f2b63"
 ],
 "2980": [
  "cl1329_keyan11/primary_29a/plane_29d/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "2981": [
  "cl1329_keyan11/primary_29a/plane_29d/PLAN_PLANE_29D.md",
  "7933cc857a4b08f952a793cfec473ec5f9e11b4f05cb725f25ac13287e36e6ae"
 ],
 "2982": [
  "cl1329_keyan11/primary_29a/plane_29d/CLAIMS_PLAN_PLANE_29D.txt",
  "8af43d9937be829b1933db17c47fb8948446d7514626e99e514dbc044b5add8e"
 ],
 "2983": [
  "cl1329_keyan11/primary_29a/plane_29d/records/gate_plan_29d.txt",
  "83a4ce7bd939177d69839ad3d928fb92d5ac471bb6069307ac000f50014b4fec"
 ],
 "2984": [
  "cl1329_keyan11/primary_29a/plane_29d/records/verify_plane.txt",
  "717ecc9bf3f031aa91b9ae1056eeb4e84672ce88be7804df8cfa0269f5c0d93e"
 ],
 "2985": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/zero_fix.py",
  "5194a7510d77238cf7e9142e71762f7b762424a74c234f06dfff490f3393e038"
 ],
 "2986": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/records/zero_fix.txt",
  "f92c26170e064351aa7490221eecc32cdce3587d79a30dabcece938daa89f2ca"
 ],
 "2987": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/records/decision_fix.txt",
  "835974dd15a03d2f0685224df6a0cc66e33d00d636b09d5316cff8d01432a0fb"
 ],
 "2988": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "2989": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/verify_plane.py",
  "18e79040b0e0cf681757168ac5e238e1c1458780637a7f187c8ca6d5526c34b0"
 ],
 "2990": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/verify_patch.py",
  "cb6c534eabfdeb5b0dd1aa92995cd8cf654c0c2662570d25fdb5b31353095f86"
 ],
 "2991": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/records/verify_patch.txt",
  "e597c770e7e00a62208fd8e84e8812a23750dabe83778bfc59530b1937205b96"
 ],
 "2992": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/records/verify_plane_r2.txt",
  "7d900c2dc76a81e6c16a26d277cc09abda9a732c2d6e94a5b71791611d8556ef"
 ],
 "2993": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "2994": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/pages_29d.js",
  "b638b62b67040d62170ba3dcbd83098105bfd6d196bb1f783f67bbb4724ba0e4"
 ],
 "2995": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/records/session_29d.json",
  "3b8ea2138d7d7eefb8483db2ea77954baa9b0571f48d70fb8e32310073d81f2f"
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
data=json.loads((R/'session_29d.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],["01a2bd7f-1bff-78a3-b59a-2b9805d05ee1","01a2bd7a-2ef4-7101-a549-2a69b17afeee"])
ck('start',data['first'],data['turns'][-1])
for when in ['before','after']:ck(when,data['collector'][when],ref['2994'][1])
items=[]
cursor={}
ck('2 standalone pages',len(data['pages']),2)
for page,tid in zip(data['pages'],data['turns']):
    ck('page',page['q'],cursor)
    ck('turn',page['tid'],tid)
    ck('remaining items',page['more'],None)
    cursor={'cursor':page['prev']}
    items=page['items']+items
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


ck('first failure preserved, no additional shell failure',trouble,[(['verify_plane.py'],1)])
ck('calls in order',ran,['zero_29d.py','contract_29d.py','routes_29d.py','gate_k.py','verify_plane.py','zero_fix.py','verify_patch.py','verify_plane.py'])
ck('draft updates',totals['update'],0)
print('路径单列 首次获知派发正文要求前，首步脚本、输出位于本岗 primary_29d，非 primary_29a 子目录，列于 C2972、C2973。两者留在首次位置。')
for k,(p,h) in ref.items():
    i=int(k)
    if i in (2902,2972,2974,2976,2980,2985,2990,2993,2994):role='工具'
    elif i in (2917,):role='背景 旧例方法'
    elif i in (2978,2979,2984,2986,2987,2991):role='前提 第1节 首件停报和另版差异'
    elif i in (16,17,181,183,185,187,2916,2924,2955,2975,2977,2988):role='前提 第2节 公式、原接口及新部件'
    elif i in (2915,2981,2982,2983,2989,2992):role='前提 第3节 原计划及一次另版验收'
    elif i==2995:role='前提 第4节 两轮会话底单'
    else:role='前提 第1节 第零步与前件范围'
    print(role,'C'+k,p,h)
    ck('C'+k,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
for i in (2970,2900,2966,2981):doc(i)
for i,exitcode in [(2984,1),(2992,0)]:
    lines=raw(i)
    ck('exit '+str(i),lines[-1],f'exit observed {exitcode} expected 0')
    h=ref[str(2979 if i==2984 else 2989)][1]
    for k,pos in [('before',0),('after',-2)]:
        ck('verify '+k,lines[pos],f'{k} observed {h} expected {h}')
ck('acceptance tail',lines[-3],'RESULT: PASS')
for tag,n in [('PROOF ',15),('REJECT ',5)]:
    ck(tag+' total',sum(s.startswith(tag) for s in lines),n)
for j,x in enumerate(lines,1):
    if x.startswith(('PROOF ','REJECT ','24 restart','25 fit','26 fit','24 empty','26 difference','25 alpha','25 remaining','25 retuned','link exact','RESULT:')):print('verify',j,x)
for i in (2972,2974,2976,2978,2979,2985,2988,2989,2990,2993,2924,2955,16,2916):
    calls=[]
    for node in ast.walk(ast.parse((T/ref[str(i)][0]).read_bytes())):
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir','import_module','__import__'}:
                calls.append((node.lineno,op))
    print('source operations',i,calls)
    ck('destructive operations '+str(i),[x for x in calls if x[1] in ('unlink','rename','rmdir','rmtree','kill','system','write_text','write_bytes')],[])
for j,s in enumerate(raw(2988),1):
    if s.startswith(('def ','class ')):print('entry',j,s)
for f,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    p=T/'cl958_reviewer_tools_v6/r3'/f
    print('工具',p)
    read(p,h)
print('来源 Codex read_thread 本岗首轮及更正轮至取页，原样见 records/session_29d.json，未取工具输出与消息正文。')
print('工具 取页后手补 pages_29d.js 的后摘要、回读、records/session_29d.json 新增和摘要、audit_29d.py 及 records/audit_29d.txt 输出和回读。')
print('工具 本轮 HANDOFF_PLANE_29D_r2.md 新增、散列、gate_k.py 与所绑定程序、相邻 CLAIMS_HANDOFF_PLANE_29D_r2.txt 与 records/gate_end_29d.txt 终稿回执另记。')
print('未覆盖 V8 代码编辑、解释器与原生库隐式加载、其他会话和系统进程。无服务器命令、SSH 行段或应有而缺的本单指定文件。未核实物保持未证。')
print('RESULT: PASS')
