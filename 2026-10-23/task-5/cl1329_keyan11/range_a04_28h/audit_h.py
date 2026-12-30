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
 "1300": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md",
  "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
 ],
 "1301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
  "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
 ],
 "1302": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_resume_28h.json",
  "29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb"
 ],
 "1303": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
  "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
 ],
 "1304": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
  "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
 ],
 "1305": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md",
  "4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e"
 ],
 "1306": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt",
  "d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4"
 ],
 "1307": [
  "cl1329_keyan11/range_a04_28d/HANDOFF_A04_28D.md",
  "66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec"
 ],
 "1308": [
  "cl1329_keyan11/range_a04_28d/CLAIMS_HANDOFF_A04_28D.txt",
  "42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693"
 ],
 "1309": [
  "cl1329_keyan11/range_a04_28d_distance/HANDOFF_A04_DISTANCE_28D_01.md",
  "ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c"
 ],
 "1310": [
  "cl1329_keyan11/range_a04_28d_distance/CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt",
  "3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e"
 ],
 "1311": [
  "cl1329_keyan11/range_a04_28e/HANDOFF_COUNTS_28E.md",
  "2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae"
 ],
 "1312": [
  "cl1329_keyan11/range_a04_28e/CLAIMS_HANDOFF_COUNTS_28E.txt",
  "ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114"
 ],
 "1313": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "1314": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "1315": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1316": [
  "cl1329_keyan11/range_a04_28h/zero_h.py",
  "b340ff55a39fe74035a7b7abe4e7ade92d539f7f0e25335ff6d7d8a5e37158a2"
 ],
 "1317": [
  "cl1329_keyan11/range_a04_28h/records/zero_h.txt",
  "809793ae840d6ff622163fb561876e1a495faf75f9d7942a45a7e8a4ccfebf10"
 ],
 "1320": [
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 "1321": [
  "cl1329_keyan11/range_a04_28d_distance/summary_d1.py",
  "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
 ],
 "1322": [
  "cl1329_keyan11/range_a04_28e/counts_e.py",
  "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
 ],
 "1323": [
  "cl1329_keyan11/four_tables_28f/extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "1324": [
  "cl1329_keyan11/four_tables_28f/table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "1325": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "1326": [
  "cl1329_keyan11/range_a04_28h/schema_h.py",
  "97f3c414c88205125e14e0e5b1ddf5aa85fe83f6f40dbeae6ff2bd488260a916"
 ],
 "1327": [
  "cl1329_keyan11/range_a04_28h/records/schema_h.txt",
  "0849c5ccec5e94e3483f8bc3b04c2c338e14f2f12fc73734bea2d5b13b717071"
 ],
 "1328": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "1329": [
  "cl1329_keyan11/range_a04_28h/adapt_h.py",
  "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
 ],
 "1330": [
  "cl1329_keyan11/range_a04_28h/verify_h.py",
  "21be042f54c473e92cce77a670351821134c760adca0ec0552a9ca8c465c212a"
 ],
 "1331": [
  "cl1329_keyan11/range_a04_28h/gate_h.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1332": [
  "cl1329_keyan11/range_a04_28h/pages_h.js",
  "46920cf6cba0629abfcc5cf65d055b461d857098ceca8633564c16a51fd2b862"
 ],
 "1333": [
  "cl1329_keyan11/range_a04_28h/PLAN_ROUTE_H.md",
  "a1928e1d6b534a01edf004f252d1ba2a2451cc6575f4f0b04aba9fb01b8bfaab"
 ],
 "1334": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_PLAN_ROUTE_H.txt",
  "da1057da534c40b13aa883a80dd4b06509042cb6e7f66e806068e01c8f00b501"
 ],
 "1335": [
  "cl1329_keyan11/range_a04_28h/records/gate_plan_h.txt",
  "a3cd4a51de4bac66e3aa8e2e01ecc90194bcfef8824fe6227ce53d9294b5e75a"
 ],
 "1336": [
  "cl1329_keyan11/range_a04_28h/run_h.py",
  "41638793e50af94cd9345eb58c51db7e9c8c7ad40e4f0f9865843a9720dcfa6f"
 ],
 "1337": [
  "cl1329_keyan11/range_a04_28h/records/run_h.txt",
  "5ae18ea299c77a765745687ba435d5897c1eda16d4e8cd166707f0b951b5daca"
 ],
 "1338": [
  "cl1329_keyan11/range_a04_28h/records/session_h.json",
  "8d191ab94ba892e1d1bb498ae7fe402525ae34993bdf45e019977c6eba710e64"
 ]
}
for k,(p,h) in catalog.items():
    ck(k+' '+p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
raw=json.loads((R/'session_h.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],['01a2bbf8-6b3f-7751-8a0f-c1a425fe07ea'])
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
for v in ['before','after']:ck('collector '+v,raw['collector'][v],catalog['1332'][1])
print('Source: Codex own current turn, through collection. No message contents or command outputs.')
print('Scope: raw external shell/changed files and direct calls in new code, not interpreter internals.')
for k,(p,h) in catalog.items():
    i=int(k)
    if i in {1315,1316,1326,1331,1332,1336}:role='工具'
    elif i in {1304,1306,1308,1310,1312,1314}:role='前提 第1节 旁证'
    elif i in {1300,1301,1302,1317,1333,1334,1335,1337}:role='前提 第1节'
    elif i in {1303,1305,1307,1309,1311,1320,1321,1322,1327,1328,1329,1330}:role='前提 第2节'
    elif i in {1313,1323,1324,1325}:role='前提 第3节'
    elif i==1338:role='前提 第4节'
    else:role='背景'
    print(role,'C'+k,p)
for p in ('C:/Users/12254/.codex/skills/research-core/SKILL.md','C:/Users/12254/.codex/skills/research-analysis/SKILL.md','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','audit_h.py','records/audit_h.txt','records/gate_handoff_h.txt','HANDOFF_ROUTE_H.md','CLAIMS_HANDOFF_ROUTE_H.txt'):
    print('工具',p)
for k in ['1316','1326','1328','1329','1330','1331','1336']:
    p=T/catalog[k][0]
    ops=[]
    for node in ast.walk(ast.parse(p.read_bytes())):
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','replace','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir'}:
                ops.append((node.lineno,op))
    print('工具',p.name,sorted(ops))
    if k in ('1328','1329','1330'):
        ck('no I/O '+p.name,[(line,x) for line,x in ops if x!='replace'],[])
print('Typed table producer excerpt (C1323, definition only)')
for i,s in enumerate((T/catalog['1323'][0]).read_text(encoding='utf-8-sig').splitlines(),1):
    if 193<=i<=207 and any(x in s for x in ('table1','counts(','context(','_from_state(')):print('schema',i,s)
print('No remote calls, server logs or readings. Snapshot save, this scan and closing gate after cutoff listed separately.')
print('RESULT: PASS')
