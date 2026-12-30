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
 "1600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "1601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "1602": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28H_r2.md",
  "e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899"
 ],
 "1603": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28H_r2.txt",
  "ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50"
 ],
 "1604": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ],
 "1605": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_28i.json",
  "86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311"
 ],
 "1606": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1607": [
  "cl1329_keyan11/aux_28i/zero_i.py",
  "76d50e90df6f07bdd3c6e7e83130fedd60a04e8b490c667501d951289b8cea6b"
 ],
 "1608": [
  "cl1329_keyan11/aux_28i/records/zero_i.txt",
  "d15c41e40b19f85d74afdf5458f93496880399be6e1a0114de12ac82abb68d41"
 ],
 "1609": [
  "cl1329_keyan11/aux_b3_map_28h/HANDOFF_B3_STATIC_H.md",
  "ec40732a1a6885c48f4af7468315e1de71d19237059071368e490d6924b8165f"
 ],
 "1610": [
  "cl1329_keyan11/aux_b3_map_28h/CLAIMS_HANDOFF_B3_STATIC_H.txt",
  "26c95e6470c7efb1d4ff6fb0d6e91ac14b62f4512f0fb8ee38bdc7e308097a4f"
 ],
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1612": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "1613": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "1614": [
  "cl1329_keyan11/aux_28i/basis_i.py",
  "75b0d65e16a6a3166ae904c64117e3ff46656bf3781b2fc18f71d82524992f23"
 ],
 "1615": [
  "cl1329_keyan11/aux_28i/records/basis_i.txt",
  "00b2b6135bcf60d362699be94b05231a0db681008b998619c7357f9b07498a01"
 ],
 "1616": [
  "cl1329_keyan11/aux_28i/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1617": [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/B3_CROSSWALK_20261226.md",
  "e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0"
 ],
 "1618": [
  "cl1329_keyan11/b2_1226/pc_handover_1226_01/CLAIMS_B3_CROSSWALK_20261226.txt",
  "38cf11eff1ac90a3a45139218bed7e45c276b10978b335dd8577d89783d0e758"
 ],
 "1619": [
  "cl1329_keyan11/b2_1226/b2_item4_03.py",
  "890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"
 ],
 "1620": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "1621": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "1622": [
  "cl1329_keyan11/aux_28i/links_i.py",
  "b5637b71d0e60d4a4ac7c5f03bb8ffbfa2549923df8fd961f5f5ac8fba182f94"
 ],
 "1623": [
  "cl1329_keyan11/aux_28i/records/links_i.txt",
  "072ed716b83fee0326b588af367cb847b369f50ee011ba99c9946c461f3262f6"
 ],
 "1624": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "1625": [
  "cl1329_keyan11/four_tables_28g/bridge_g.py",
  "77ec3d2d53de9786bd6173608dde22a78d345fa4e1f869f8b6a158289a617465"
 ],
 "1626": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "1627": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "1628": [
  "cl162_policy_pipeline_code/code/cl162/features_v1.py",
  "aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5"
 ],
 "1629": [
  "cl1329_keyan11/ruler_1225/t2_01.py",
  "003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc"
 ],
 "1630": [
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 "1631": [
  "cl1329_keyan11/b2_1226/b2_sec2_01.py",
  "91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4"
 ],
 "1632": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py",
  "9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"
 ],
 "1633": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py",
  "cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"
 ],
 "1634": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py",
  "97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"
 ],
 "1635": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl243_core.py",
  "ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6"
 ],
 "1636": [
  "cl1329_keyan11/da29/r2/collect_01/fit29/cl248_core.py",
  "2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"
 ],
 "1637": [
  "cl1329_keyan11/aux_28i/writer_i.py",
  "b14b41af26a5f3cf7050e64033ff78017730fcd35718f3803f722fb8b6a8930c"
 ],
 "1638": [
  "cl1329_keyan11/aux_28i/records/writer_i.txt",
  "f5aa004f621e02c98128884edf392adba77d3938ef6b87800d8c881f95871a1f"
 ],
 "1639": [
  "cl1329_keyan11/aux_28i/fields_i.py",
  "a8b18cecf4a2af7822147276623640dd4e62ce6c02560d4bca74761fb79428d5"
 ],
 "1640": [
  "cl1329_keyan11/aux_28i/records/fields_i.txt",
  "191d509a95ad269888b75f1338d9aab0546d064a89d0aa57dc8f8cda3fc8f415"
 ],
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1642": [
  "cl1329_keyan11/aux_28i/verify_i.py",
  "d4f134cd4712e143c9ff457768a85d5b8b91882056a3c7bc65e348df42502f54"
 ],
 "1643": [
  "cl1329_keyan11/aux_28i/PLAN_AUX_I.md",
  "2ac7051c5b03c18ff8d2dbee9ca5e351b430672c6dc1dfcda0faaf42eab965e9"
 ],
 "1644": [
  "cl1329_keyan11/aux_28i/CLAIMS_PLAN_AUX_I.txt",
  "e8af02573be5e384d12d5b272c1c0a0079bcc554a76f588974f55730a3f71c80"
 ],
 "1645": [
  "cl1329_keyan11/aux_28i/records/gate_plan_i.txt",
  "2301b2ee1067c8f9d5af36e2049535b34aa8dc7be4779997434b75dc2a176fd2"
 ],
 "1646": [
  "cl1329_keyan11/aux_28i/records/verify_i.txt",
  "7f42468237739b2167180be50415fccf9a016e51933e0b6831b68a52fe49866b"
 ],
 "1647": [
  "cl1329_keyan11/aux_28i/pages_i.js",
  "25cb18d43954e396fec736a4fc18f5aefea2b3d7d92ee9c3f3c294385cbbe65e"
 ],
 "1648": [
  "cl1329_keyan11/aux_28i/records/session_i.json",
  "92282ead3115a344e3ced663e42863e6e8a4ac93f4b4d8ddd2b668df5fc6beaa"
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
data=json.loads((R/'session_i.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],['01a2bd00-218d-7e90-a254-3ebd7025db23'])
ck('start',data['first'],data['turns'][0])
for when in ['before','after']:
    ck(when,data['collector'][when],ref['1647'][1])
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
ck('invocations',ran,['zero_i.py','basis_i.py','links_i.py','writer_i.py','fields_i.py','gate_i.py','verify_i.py'])
for i in (1607,1614,1616,1622,1637,1639,1641,1642):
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
    allowed=set() if i==1641 else {'read_bytes','read_text'}
    if i==1616:allowed.add('run')
    ck('unlisted operations '+path.name,[o for o in ops if o[1] not in allowed],[])
lines=(R/'verify_i.txt').read_text(encoding='utf-8-sig').splitlines()
print('comparison lines',Counter(s[:2] for s in lines if re.match('^2[4-7] ',s)))
ck('acceptance',lines[-3],'RESULT: PASS')
ck('gate/plan file', (D/'CLAIMS_PLAN_AUX_I.txt').read_text(encoding='utf-8-sig').splitlines()[-1],'RESULT: PASS')
for k,(p,h) in ref.items():
    j=int(k)
    if j in (1606,1607,1614,1616,1622,1637,1639,1642,1647):role='工具'
    elif j in (1625,1631,1634,1635):role='背景'
    elif j in (1600,1601,1602,1603,1604,1605,1608):role='前提 §1'
    elif j in (1609,1610,1611,1615,1617,1618,1619,1623,1626,1630,1641,1643,1644,1645,1646):role='前提 §2'
    elif j==1648:role='前提 §4'
    else:role='前提 §3'
    print(role,'C'+k,p)
for p in ['cl635_skills_release_active/ENVIRONMENT.md','cl958_reviewer_tools_v6/r3/commit_gate.py',
          'cl958_reviewer_tools_v6/r3/review_rules.py','cl1329_keyan11/aux_b3_map_28h/{gate_h.py,audit_b3.py,map_b3.py,pages_b3.js}',
          'records/session_i.json','audit_i.py','records/audit_i.txt','HANDOFF_AUX_I.md','CLAIMS_HANDOFF_AUX_I.txt','records/gate_end_i.txt']:
    print('工具',p)
for p in ('cl1329_keyan11/range_a04_28d/HANDOFF_A04_28D.md','cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md'):
    print('背景 仅程序名和摘要',p)
print('Scope: current Codex turn to snapshot, no tool outputs. File-name lists and hash-only lookups shown in commands. No site steps or SSH records. Post-snapshot save, audit, report and final gate are accounted for above, not part of the snapshot. No claim of OS-wide logging.')
print('RESULT: PASS')
