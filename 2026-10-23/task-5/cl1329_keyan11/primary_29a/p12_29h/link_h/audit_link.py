from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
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
 "186": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  "a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
 ],
 "187": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "260": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/HANDOFF_R16_READBACK_28B.md",
  "86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402"
 ],
 "500": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "503": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/run28c.py",
  "3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"
 ],
 "520": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/HANDOFF_STUDENT_28C.md",
  "f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2914": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/launch16.py",
  "8df6b5f3b6a0f9e317adf9f591c0ac17907449570ba004c0b9da455ea196a861"
 ],
 "2916": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "2924": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "2952": [
  "cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ],
 "2955": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "2988": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3004": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3007": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3020": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIRST_PAIR_29H.md",
  "fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"
 ],
 "3021": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIRST_PAIR_29H.txt",
  "84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"
 ],
 "3024": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "3030": [
  "cl1329_keyan11/primary_29a/p12_29h/gate_k.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "3031": [
  "cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md",
  "9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c"
 ],
 "3032": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_CONTRACT_P12_29H.txt",
  "6929085c0b8be9b67e202e017fae20286e9d999643b2d3594ba8e19024bbc039"
 ],
 "3036": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py",
  "19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"
 ],
 "3039": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "3040": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "3041": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3074": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py",
  "6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"
 ],
 "3075": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py",
  "d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"
 ],
 "3079": [
  "cl1329_keyan11/primary_29a/p12_29h/r4/records/verify_groups_h.txt",
  "d4b0bdac46dae89b82bcc19e88d566ec347c3d27b048eb179b64267ac46ea8c8"
 ],
 "3083": [
  "cl1329_keyan11/primary_29a/p12_29h/records/audit_h.txt",
  "bbad05e52246c8faf8bef0d0511606f8cbffba9fa931cd453b92355fed7a0d04"
 ],
 "3084": [
  "cl1329_keyan11/primary_29a/p12_29h/HANDOFF_P12_29H.md",
  "32903089f0da9ea5a4fca641427a09f32e6304765839c5d4a800e09deb501096"
 ],
 "3085": [
  "cl1329_keyan11/primary_29a/p12_29h/CLAIMS_HANDOFF_P12_29H.txt",
  "204a9cb53f48d4120f2f000791376c455a87046cda2244b1013d15e76a26c882"
 ],
 "3086": [
  "cl1329_keyan11/primary_29a/p12_29h/records/gate_end_29h.txt",
  "54eb062b6407ed403cad04c674c43cdd260433a60b8431d5ecf45de012c61d98"
 ],
 "3090": [
  "cl_mainline_coord_resume_20261226/takeover/P12_COMMON_LINK_29H.md",
  "cb74de472afea145c095bdb5e52d54ea196aab50b797f6fde3164139a758d60f"
 ],
 "3091": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_COMMON_LINK_29H.txt",
  "ca921e6ea012716a22f59e38b9907f81d3abe82c32127ab143bd37517f84a3cf"
 ],
 "3092": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_LINK_29H.md",
  "31c04314f3b7d64bf6bf32517b40895b7f9c410ede2aca680b3505fa00a63849"
 ],
 "3093": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_LINK_29H.txt",
  "1cfc15ff2cba76ad583f02a4daf9790060aba8d7acb46836a1aa065838a05d83"
 ],
 "3094": [
  "cl_mainline_coord_resume_20261226/takeover/records/p12_two_ports_29h.txt",
  "b7e76c6b83411bb5bb900ccfde3c80ef3853aa1a961e57d035e266fd175b5dab"
 ],
 "3095": [
  "cl1329_keyan11/primary_29a/shared/HANDOFF_SHARED_29A.md",
  "ec57da8c266a770838a04339b94b1550b65e4f31fbbaf7f50393f9d220ab2033"
 ],
 "3096": [
  "cl1329_keyan11/primary_29a/p12_29h/zero_link_29h.py",
  "3f3349a4fdb2d472b88e674e1356cfd11354f28a549b4058389ceadd90c21814"
 ],
 "3097": [
  "cl1329_keyan11/primary_29a/p12_29h/records/zero_link_29h.txt",
  "8fa89c0970db9166969fc1ba8e697be3312ec0f859098f71e23d2916b6924252"
 ],
 "3098": [
  "cl_mainline_coord_resume_20261226/takeover/P12_WOMD_29A_EVIDENCE.md",
  "7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e"
 ],
 "3099": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/sources_link.py",
  "e1246828851247e64562cd475f67633e757d7175ee0d4409fa443a9d0a9eec3d"
 ],
 "3100": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/records/sources_link.txt",
  "293fd5fe549d14b37766a8edbe6bc6319715e25571a9f817e47a42e8b3e16076"
 ],
 "3101": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/FIT_PORT_29H.md",
  "16e1cf7c8f915d18145e3f8c54027bf1ca38949c07cbf910a02d5d520a2c8512"
 ],
 "3102": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/CLAIMS_FIT_PORT_29H.txt",
  "d3d7eafc3c2394af27d7d7d1f331cc01a6be34a79720e810c1ab3f5bd02d9480"
 ],
 "3103": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/gate_link.py",
  "8a4e7d03cf71baf05b5d6737f1faef64a65be7dba165d7cb4ad631edbe3d715d"
 ],
 "3104": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/records/gate_fit_port.txt",
  "e9970db608dd0ef648901394912f51bab9cdd043b6de401c3c182e45ed240f8c"
 ],
 "3105": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "3106": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/two_inputs.py",
  "5fef92d177f641320fa55fb782e6a9448fcbb1d0f0ee52524f9620d8dda52346"
 ],
 "3107": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/verify_link.py",
  "3ded07e26012054f633bcfc4293c39277413eda16ee462939baf51cab057731e"
 ],
 "3108": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/PLAN_LINK_29H.md",
  "9e7283818e5ce43fc4beee787234010f945897bf00ce2ef72b79c4f5f56171e9"
 ],
 "3109": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/CLAIMS_PLAN_LINK_29H.txt",
  "8a8e9d388a2be30dc3036958230bd2d5942e1f2d5e0a844b4525ed409282db81"
 ],
 "3110": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/records/gate_plan_link.txt",
  "8d8669be850b76007a9fb322e74aee7941ebedc1ffbfd26d99145d87e4dbea65"
 ],
 "3111": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/records/verify_link.txt",
  "7f5f2cc94a10424e9b2a73c912f97fa8b854fb19f373c3476fb01f0f24adbba4"
 ],
 "3112": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/pages_link.js",
  "208237703785c27b875429b1f6d598f6292b2bea62916519334cc845ed8bf6e2"
 ],
 "3113": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/records/session_link.json",
  "eb741c0b0a5f4f3bef5198499a6a87104592f5d6ed14fa9495ff7a56d4e3f8b8"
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
data=json.loads((R/'session_link.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],["01a2bdbf-b1c2-76c3-b85b-d79d56c21dc2"])
ck('start',data['first'],data['turns'][-1])
for when in ('before','after'):ck(when,data['collector'][when],ref['3112'][1])
ck('distinct pages',len({str(p['q']) for p in data['pages']}),len(data['pages']))
for j,tid in enumerate(data['turns']):
    pages=[p for p in data['pages'] if p['tid']==tid]
    ck('first page',pages[0]['q'],{} if j==0 else {'cursor':previous})
    previous=pages[0]['prev']
    for x,y in zip(pages,pages[1:]):ck('chain',y['q'],{'itemCursor':x['more']})
    ck('last',pages[-1]['more'],None)
items=[x for p in reversed(data['pages']) for x in p['items']]
print('Source',data['source'],'pages',len(data['pages']),'items',Counter(x['type'] for x in items))
events=[x for x in items if x['type'] in ('commandExecution','fileChange')]
ck('duplicate event ids',len(events)-len(set(x['id'] for x in events)),0)
unsafe=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:remove-item|remove-itemproperty|clear-content|set-content|move-item|rm|mv|rmdir|del|erase|rd|sudo|kill|taskkill|shutdown|stop-process|pkill|git\s+(?:clean|reset|push)|format-volume)(?=\s|$)')
direct=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-restmethod|ssh_log.py)(?=\s|$)')
bad=[]; networking=[]; trouble=[]; ran=[]
allowed={T/p for p,h in ref.values()}
# Previously scanned r2-r4 events share this turn. Include names from the original audited list, no re-reading older results.
preceding=["cl1329_keyan11/primary_29a/p12_29h/r2/zero_resume.py","cl1329_keyan11/primary_29a/p12_29h/r2/records/zero_resume.txt","cl1329_keyan11/primary_29a/p12_29h/r2/observed_h.py","cl1329_keyan11/primary_29a/p12_29h/r2/records/observed_h.txt","cl1329_keyan11/primary_29a/p12_29h/r2/records/decision_h.txt","cl1329_keyan11/primary_29a/p12_29h/r2/reduced_h.py","cl1329_keyan11/primary_29a/p12_29h/r2/entry_h.py","cl1329_keyan11/primary_29a/p12_29h/r2/verify_h.py","cl1329_keyan11/primary_29a/p12_29h/r2/changes_h.py","cl1329_keyan11/primary_29a/p12_29h/r2/records/changes_h.txt","cl1329_keyan11/primary_29a/p12_29h/r2/records/verify_resume_h.txt","cl1329_keyan11/primary_29a/p12_29h/r3/diagnose_index.py","cl1329_keyan11/primary_29a/p12_29h/r3/records/diagnose_index.txt","cl1329_keyan11/primary_29a/p12_29h/r3/records/decision_index.txt","cl1329_keyan11/primary_29a/p12_29h/r3/verify_h.py","cl1329_keyan11/primary_29a/p12_29h/r3/diff_index.py","cl1329_keyan11/primary_29a/p12_29h/r3/records/diff_index.txt","cl1329_keyan11/primary_29a/p12_29h/r3/records/verify_index_h.txt","cl1329_keyan11/primary_29a/p12_29h/r4/diagnose_groups.py","cl1329_keyan11/primary_29a/p12_29h/r4/records/diagnose_groups.txt","cl1329_keyan11/primary_29a/p12_29h/r4/records/decision_groups.txt","cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py","cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py","cl1329_keyan11/primary_29a/p12_29h/r4/verify_h.py","cl1329_keyan11/primary_29a/p12_29h/r4/changes_groups.py","cl1329_keyan11/primary_29a/p12_29h/r4/records/changes_groups.txt","cl1329_keyan11/primary_29a/p12_29h/r4/records/verify_groups_h.txt","cl1329_keyan11/primary_29a/p12_29h/pages_h.js","cl1329_keyan11/primary_29a/p12_29h/records/session_h.json","cl1329_keyan11/primary_29a/p12_29h/audit_h.py"]
allowed.update(T/p for p in preceding)
start=next(i for i,item in enumerate(events) if "zero_link_29h.py" in item.get("command",""))
print('prior events',start,'current events',len(events)-start)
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



ck('previous nonzero',trouble,[(['verify_h.py'],1)]*2)
ck('prior plus new executions',ran,['zero_resume.py','observed_h.py','changes_h.py','verify_h.py',
    'diagnose_index.py','diff_index.py','verify_h.py','diagnose_groups.py','changes_groups.py',
    'verify_h.py','audit_h.py','gate_k.py','zero_link_29h.py','sources_link.py','gate_link.py','gate_link.py','verify_link.py'])
ck('new nonzero',[(x['id'],x.get('exitCode')) for x in events[start:] if x.get('exitCode',0)!=0],[])
ck('updates',totals['update'],0)
print('增量命令',Counter(x['type'] for x in events[start:]))
print('增量底单',len(ref))
for k,(p,h) in ref.items():
    i=int(k)
    if i in (2902,3030,3096,3099,3103,3112):role='工具'
    elif i in (17,186,260,503,520,2914,3083,3086):role='背景 先前程序和原扫描'
    elif i in (181,183,187,500,2916,2924,2955,2988,3004,3007,3031,3032,3039,3040,3041,3075,3101,3102,3104,3105,3106):role='前提 第2节 两岗接口及共用程序'
    elif i in (3107,3108,3109,3110,3111):role='前提 第3节 计划、验收与实测'
    elif i==3113:role='前提 第4节 增量会话记录'
    else:role='前提 第1节 第零步、生成及范围'
    print(role,'C'+k,p,h)
    ck('C'+k,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
for i in (3090,3092,3084,3101,3108):doc(i)
from difflib import unified_diff
print(*unified_diff(raw(3030),raw(3103),'gate_k.py','gate_link.py',lineterm=''),sep='\n')
ck('changed gate root only',raw(3103),[s.replace('parents[2]','parents[3]') for s in raw(3030)])
print('相对 r4 新增独立输入、交接与验收，入口、投影、抽号、计量及旧例均沿已绑定摘要。')
for i in (3105,3106,3107):
    for j,x in enumerate(raw(i),1):
        if x.startswith(('def ','class ','    def ')):print('entry',i,j,x)
lines=raw(3111)
for pos,k in [(0,'before'),(-2,'after')]:
    h=ref['3107'][1]
    ck('verify '+k,lines[pos],f'{k} observed {h} expected {h}')
ck('exit',lines[-1],'exit observed 0 expected 0')
ck('acceptance',lines[-3],'RESULT: PASS')
for tag,n in [('REJECT ',11),('METER ',2),('GROUP ',16),('group cells ',16),('ISOLATED ',1)]:
    ck(tag+' count',sum(x.startswith(tag) for x in lines),n)
for j,x in enumerate(lines,1):
    if x.startswith(('METER ','ISOLATED ')):
        print('origin line',j,x[:18])
        z=json.loads(x[x.index('{'):])
        print('tree RSS bytes, UTC, seconds, peak, samples, maximum measured step, misses, state')
        for label,a in z['stages'].items():
            print(label,a['start'],a['end'],a['seconds'],a['tree_peak_rss_bytes'],a['samples'],a['largest_step_s'],a['misses'],a['status'])
for i in (3096,3099,3103,3105,3106,3107,3039,3040,3041,3074,3075,16,500,3036,2916,2924,2955,2988,3004,3007):
    calls=[]
    for node in ast.walk(ast.parse((T/ref[str(i)][0]).read_bytes())):
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir','import_module','__import__'}:
                calls.append((node.lineno,op))
    print('source operations',i,calls)
    ck('destructive operations '+str(i),[x for x in calls if x[1] in ('unlink','rename','rmdir','rmtree','kill','system' )],[])
for f,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    p=T/'cl958_reviewer_tools_v6/r3'/f
    print('工具',p)
    read(p,h)


print('来源 Codex read_thread 本岗本回合，原样见 records/session_link.json，无消息正文或工具输出。上单 r2 至 r4 同轮事件与两个旧退出一保留，前件见 C3083、C3084、C3086。')
print('工具 取页后手补 pages_link.js 的回读及后摘要，records/session_link.json 新增及摘要，audit_link.py 和 records/audit_link.txt 写入回读。')
print('工具 HANDOFF_LINK_29H.md 和 gate_link.py、绑定文证程序、相邻 CLAIMS_HANDOFF_LINK_29H.txt、records/gate_final_link.txt 以最后回执为准。')
print('未覆盖 V8 编辑表达式、解释器和库隐式加载、其他会话或系统进程。无服务器命令、SSH 行段或本单点名应有而缺文件。旧例源码静态调用不代表本轮执行。')
print('RESULT: PASS')
