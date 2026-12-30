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
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1617": [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/B3_CROSSWALK_20261226.md",
  "e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0"
 ],
 "1620": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "1621": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "1624": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "1626": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "1627": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1900": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PARALLEL_28J.md",
  "50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"
 ],
 "1901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PARALLEL_28J.txt",
  "e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"
 ],
 "1902": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1903": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1905": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28I.md",
  "b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed"
 ],
 "1906": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28I.txt",
  "dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c"
 ],
 "1907": [
  "cl_mainline_coord_resume_20261226/takeover/FOUR_DECISIONS_28I_r3.md",
  "6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"
 ],
 "1908": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FOUR_DECISIONS_28I_r3.txt",
  "7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"
 ],
 "1937": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "1938": [
  "cl1329_keyan11/aux_nd_28j/menu_j.py",
  "17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "1942": [
  "cl1329_keyan11/aux_nd_28j/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2006": [
  "cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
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
 "2404": [
  "cl1329_keyan11/aux_nd_28k/zero_k.py",
  "31388773b4f2df5b8790b2c8ae2db9f76a94419806f49de996153dbe4bab7771"
 ],
 "2405": [
  "cl1329_keyan11/aux_nd_28k/records/zero_k.txt",
  "96e3fbf2ee29c6dac23b150a1eba255a8db5ae3b2c4e8795b3ddbfeda833096f"
 ],
 "2406": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_THREE_WOMD_ORIGINAL_28G.md",
  "d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336"
 ],
 "2407": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt",
  "19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001"
 ],
 "2408": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_WOMD_THREE_ORIGINAL_28G_r2.md",
  "fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0"
 ],
 "2409": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt",
  "d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c"
 ],
 "2410": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "2411": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "2412": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "2413": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "2414": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
  "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
 ],
 "2415": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
  "14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f"
 ],
 "2416": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_B3_STATIC_28H.md",
  "5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d"
 ],
 "2417": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_B3_STATIC_28H.txt",
  "b5af5ba9de539a6f6c5311ebf8b7e0862e11953c160136afa345ee1d989068ef"
 ],
 "2418": [
  "cl1329_keyan11/aux_nd_28k/rights_k.py",
  "d4f51a742e060d13ac6d9bdec3000f34d3b49bde4763c4a75eb428aab5c8f692"
 ],
 "2419": [
  "cl1329_keyan11/aux_nd_28k/records/rights_k.txt",
  "b09c0036a504be5ef60150e77e9eebd596ea11535f4875d2fa7068d678acbb85"
 ],
 "2420": [
  "cl1329_keyan11/aux_nd_28k/port_k.py",
  "a0beb0a5433d2675fb94ea14d8e314d488bd72b023f2ad502356154da27aa04f"
 ],
 "2421": [
  "cl1329_keyan11/aux_nd_28k/records/port_k.txt",
  "d362ed051329b3043e5743a0e960df9184f127d3e652ea4d2c29c6925547323a"
 ],
 "2422": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_status_28k.json",
  "4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb"
 ],
 "2423": [
  "cl1329_keyan11/aux_nd_28k/records/writer_k.js.txt",
  "7749f178044c52f9baa50e1660abf5fbac65bc8af6d20ce2ff46d3f77df39b02"
 ],
 "2424": [
  "cl1329_keyan11/aux_nd_28k/records/writer_first_k.txt",
  "e854de9b4a57e16c78a09b826e07559730c4318dd1646945bb7a07541ac0455f"
 ],
 "2425": [
  "cl1329_keyan11/aux_nd_28k/show_writer_k.py",
  "90d1bc149f2fd41f9a33a00abc4c8eb9ccb2cf9db6e38701692bae1199b778fb"
 ],
 "2426": [
  "cl1329_keyan11/aux_nd_28k/records/show_writer_k.txt",
  "818d94beb7ffb67d2fa0cf631af85cafefdbdc16a1c14d606f5d46047cc7613f"
 ],
 "2427": [
  "cl1329_keyan11/aux_nd_28k/records/reason_writer_k.txt",
  "0e67cee32c5699e6261e8db8c8be088690d9bfd7c6896e1e2706a18bfdfb3178"
 ],
 "2428": [
  "cl1329_keyan11/aux_nd_28k/writer_k_e1.js",
  "20f1a7932aac7eb6244a59cb1fb69f06a7b7879957a81ab19bcf4d1398c3f790"
 ],
 "2429": [
  "cl1329_keyan11/aux_nd_28k/diff_writer_k.py",
  "02689604ad6f902138eb2efa14abd180c1c14983a4b5618ca395088d2969d7f0"
 ],
 "2430": [
  "cl1329_keyan11/aux_nd_28k/records/diff_writer_k.txt",
  "837a3f5818a803dc3ccf71793e81711bc8ee800722aec3746b41f5c017145559"
 ],
 "2431": [
  "cl1329_keyan11/aux_nd_28k/records/writer_k_e1.txt",
  "6d3b6ed634a6d6ab761f0f899f20e5320a2f1e35cccb34d9375a310e18997640"
 ],
 "2432": [
  "cl1329_keyan11/aux_nd_28k/scope_k_e1.py",
  "203865d5baf22ba8696147ed8918f351dcb40b32fd1136682fb848518c3c36c8"
 ],
 "2433": [
  "cl1329_keyan11/aux_nd_28k/records/scope_k_e1.txt",
  "abc027e5cd760d30a1932ad0c227ba58ce25f42be6a7874806ab820000e95bcb"
 ],
 "2435": [
  "cl1329_keyan11/ORDER_TONGCHOU_B2_GATE_ANSWERS_R4_20261226.md",
  "6efd7aef545a2cc71afdbd47ce2a360c0df90199f4373cbe0c7dbba09f549149"
 ],
 "2436": [
  "cl1329_keyan11/aux_nd_28j/records/issued_j.txt",
  "13cbdc2a94e9360d03bfbf4598440475059e89992dde224296667186a37ee86f"
 ],
 "2437": [
  "cl1329_keyan11/aux_nd_28k/legacy_k.py",
  "26e8cc431347e7fb2aa61f62944f64b0b1ff6f4e1b1fca7b4456472eec753a27"
 ],
 "2438": [
  "cl1329_keyan11/aux_nd_28k/records/legacy_k.txt",
  "0575e445e318d58cf9168321b821e44eb03b47916297e1a8e1259fbbfe95165d"
 ],
 "2439": [
  "cl1329_keyan11/aux_nd_28k/limits_k.py",
  "297242392f3f35eb71694879cc11ffde60ae9bfa683d292c5bb1502eb5cd0eda"
 ],
 "2440": [
  "cl1329_keyan11/aux_nd_28k/records/limits_k.txt",
  "ac4f3df95296b947f923401fed5040990e020f7d4b2f6444f40087ca49e24737"
 ],
 "2441": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "2442": [
  "cl1329_keyan11/aux_nd_28k/verify_k.py",
  "cf272f5059a19aac1626b061c27fda1004474d4d3b03ddfa70f186beb327c745"
 ],
 "2443": [
  "cl1329_keyan11/aux_nd_28k/gate_k.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "2444": [
  "cl1329_keyan11/aux_nd_28k/PLAN_K.md",
  "9e61441a195113ff7d9663d5ab7589788e31e31b20a9fed6b85087a5153b59d3"
 ],
 "2445": [
  "cl1329_keyan11/aux_nd_28k/CLAIMS_PLAN_K.txt",
  "411fdd195d577071e9477177cbf0e96417aea88df2b4aefd4dad4f558d761637"
 ],
 "2446": [
  "cl1329_keyan11/aux_nd_28k/records/gate_plan_k.txt",
  "f3a5e002a4d1b3b85cd0f1dae3c4540c275ceb0bf5f6a2fb70bfa34a6fbea588"
 ],
 "2447": [
  "cl1329_keyan11/aux_nd_28k/records/verify_k.txt",
  "5a704536c42ece793108e07ce9192c9bd05c581c0f819def34decb620a5dad02"
 ],
 "2448": [
  "cl1329_keyan11/aux_nd_28k/pages_k.js",
  "75cc6303ecd07c6126de96bda36afe54ac0ad4f72a9fcaa76f5ce1ccfde9cb4b"
 ],
 "2449": [
  "cl1329_keyan11/aux_nd_28k/records/session_k.json",
  "257b1757bffb5dee8d77d983671ab87dfb9fc377fc59495b42d4a4ebe4adf042"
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
data=json.loads((R/'session_k.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],['01a2bd3a-af03-79f1-897b-43947ce5b0b2'])
ck('start',data['first'],data['turns'][0])
for when in ['before','after']:
    ck(when,data['collector'][when],ref['2448'][1])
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
                if frozen or path not in drafts or path.name not in ('verify_k.py','cell_k.py') or c['kind'].get('move_path'):bad.append(i)
            elif kind!='add':bad.append(i)
            if kind=='add':drafts.add(path)
            if path.name=='PLAN_K.md':frozen=True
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
ck('calls',Counter(ran),Counter(['zero_k.py','rights_k.py','port_k.py','show_writer_k.py','diff_writer_k.py',
    'scope_k_e1.py','legacy_k.py','limits_k.py','gate_k.py','verify_k.py']))
ck('draft updates',totals['update'],2)
print('手补 自用编辑器 V8 首稿语法错误无系统命令事件。原片段、报错、诊断、修正前记录、差异、另版和输出见 C2423–2431。')
print('手补 前件会话缓存 28J 已持普通摘录用于定位原交接，底单按实际使用的原报告与代码列示，未新开原实物或原日志。')
for k,(p,h) in ref.items():
    i=int(k)
    if i in (1902,1903,1942,2404,2418,2420,2425,2428,2429,2432,2437,2439,2442,2443,2448):
        role='工具'
    elif i in (1620,1627,1907,1908,2436):role='背景'
    elif i in (2449,2423,2424,2426,2427,2430,2431):role='前提 第4节 自用工程与会话底单'
    elif i in (2444,2445,2446,2447):role='前提 第3节 首次验收'
    elif i in (1611,1617,1621,1624,1626,1641,1714,1937,1938,1939,2006,2421,2440,2441):
        role='前提 第2节 单格接点与缺口'
    else:role='前提 第1、2节 派发、接续与授权'
    print(role,'C'+k,p,h)
    ck('C'+k,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
rows=raw(2447)
for tag in ('PASS ','REJECT '):
    ck(tag+' total',sum(s.startswith(tag) for s in rows),8)
ck('verify exit',rows[-1],'exit observed 0 expected 0')
for i,s in enumerate(raw(2441),1):
    if s.startswith('def '):print('entry',i,s)
for i in (2404,2418,2420,2425,2429,2432,2437,2439,2441,2442,2443,1937,1939,1641,1714):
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
rec=raw(2445)
ck('plan binding',rec[1],'draft sha256 after fill: '+ref['2444'][1])
ck('plan tail',rec[-1],'RESULT: PASS')
print('来源 Codex read_thread 本轮派发至取页。仅取本会话命令、变更及事件元信息。原样命令和变更见 session_k.json。')
print('工具 取页后手补 pages_k.js 后摘要与回读、records/session_k.json 存档及摘要、audit_k.py 新增和执行、records/audit_k.txt 输出与回读。')
print('工具 终稿新增与散列 HANDOFF_AUX_K.md、gate_k.py 及所调用的绑定文证工具、相邻 CLAIMS_HANDOFF_AUX_K.txt 与 records/gate_end_k.txt 由终稿文证另记，以真实退出和回读为准。')
print('未覆盖 其他会话、系统进程、隐式库加载不涉及本轮行政接点。无本轮服务器命令和 SSH 范围。历史编号仅引本机报告。未证项不据此宣称文件不存在。本轮无应有而缺失的指定文件。')
print('RESULT: PASS')
