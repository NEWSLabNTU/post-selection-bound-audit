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
 "1800": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_W15_REVIEW_28I.md",
  "dc3e498a16b13d036d094b4242c5270069a9462e7ac13e6431f317019c5a5a6d"
 ],
 "1801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_W15_REVIEW_28I.txt",
  "4b50d0a4ce6b20e0a836966d4afe8e515fbdf0b3952fafdc0dca100eb285e543"
 ],
 "1802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_28i_q3.txt",
  "777eda860d281b9c705f454a67a2ae19b9fd710b5a8bc9f2504e3b6a30993497"
 ],
 "1803": [
  "cl1329_keyan11/REPORT_TOTAL_KEYAN11_20261221.md",
  "90771f918118cf7be1aaa396a1963f2995a6ec4ea894ce9df1e5bad84ef39529"
 ],
 "1804": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1805": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1806": [
  "cl1329_keyan11/w15_review_28i/zero_15.py",
  "8cf11c8cbb6bb8816780d54ca4cfa1e4236fb36eb6f280e45747d7b9a2f66883"
 ],
 "1807": [
  "cl1329_keyan11/w15_review_28i/records/zero_15.txt",
  "b7a4bcdcb3fb9e11b053a88bc487fc52b81150dee66a159c785adab58e8819bd"
 ],
 "1808": [
  "cl1329_keyan11/w15_review_28i/source_15.py",
  "04e408cc595bf0d4002c1c91369710c8587c69a7018bede7884b6850d148f9e7"
 ],
 "1809": [
  "cl1329_keyan11/w15_review_28i/records/source_15.txt",
  "ea5719a06dff6f403737db22675caacc5c3b72f9ccca09416f5025804890a36c"
 ],
 "1810": [
  "cl1329_keyan11/w15_review_28i/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1811": [
  "cl1329_keyan11/w15_review_28i/pages_15.js",
  "b5a9a1ada681794c72086df745756bb4c4d90ac2c62db782987424b96c6042f8"
 ],
 "1812": [
  "cl1329_keyan11/w15_review_28i/citations_15.py",
  "f207ac76594f9ffeb314316746dd3c3cc4b91652669c3984f5df312edad33a26"
 ],
 "1813": [
  "cl1329_keyan11/w15_review_28i/records/citations_15.txt",
  "2ef343bbe5a63d2a2141ff2cd77a4d0b1d8e2a913abb8134b1060c760a7ac870"
 ],
 "1814": [
  "cl1329_keyan11/w15_review_28i/records/session_15.json",
  "29e56664c543134884e7a598e8237772e945290d7b08f12a95df843275b95eb4"
 ],
 "1815": [
  "cl1329_keyan11/w15_review_28i/audit_15.py",
  "74a1460865db45a8d38c3214602944982d58e00bb870181e3aa5a84ad4bf27f4"
 ],
 "1816": [
  "cl1329_keyan11/w15_review_28i/records/audit_15.txt",
  "beb5b01fc1a4aeadd5b6ea388dc64f4f154e6bef25fd068c0a67f1131822138c"
 ],
 "1830": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_W15_VALUE_KIND_28I.md",
  "4ff399c1207e39664149a6d792714d487baa95bea4c21959cc1229ae6fbeebd0"
 ],
 "1831": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_W15_VALUE_KIND_28I.txt",
  "ca9abd31bbcf313df0b1207ebbfa9179c6b3e99b5b241a832e3db74976b65838"
 ],
 "1832": [
  "cl1329_keyan11/w15_review_28i/W15_REVIEW_28I.md",
  "171c9d9e07a09e4e46a07c255748f4997b717e8fd89931f5ffed3d5913558585"
 ],
 "1833": [
  "cl1329_keyan11/w15_review_28i/CLAIMS_W15_REVIEW_28I.txt",
  "8fec77f4fdcb1c4257199171f9d10f573c86e91b297a99daad95be372596da16"
 ],
 "1834": [
  "cl1329_keyan11/w15_review_28i/records/gate_15.txt",
  "8eb0fff95c72baabe8d0c3e4fa34faa85c274e95ab584d9807d483f1873f14e2"
 ],
 "1835": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "1836": [
  "cl1329_keyan11/w15_review_28i/zero15_r2.py",
  "eb60ade52308f5ba04e6fcf5834472eb5989dcc28be9238b9cafb7c00e78155e"
 ],
 "1837": [
  "cl1329_keyan11/w15_review_28i/records/zero15_r2.txt",
  "39982631db367481fa7b59ca8e1c272e7fdcf85ad8013c884b5f15c6ed253007"
 ],
 "1838": [
  "cl1329_keyan11/w15_review_28i/W15_REVIEW_28I_r2.md",
  "90408b4bfd791567d7c0375b1af64eb5ce79a4f1e64b53b5a420af323e88affe"
 ],
 "1839": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "1840": [
  "cl1329_keyan11/w15_review_28i/format15_r2.py",
  "65e26b2c78a56aac20c959f7a6ac4bfca45e7c99d066eb1628b648ea6ecf9d2c"
 ],
 "1841": [
  "cl1329_keyan11/w15_review_28i/records/format15_r2.txt",
  "95c8e237c160e6f84b5f66f1c176f2767b7261c53c659abc6e6363977480dd96"
 ],
 "1842": [
  "cl1329_keyan11/w15_review_28i/CLAIMS_W15_REVIEW_28I_r2.txt",
  "f6ee8fee8afe43e881fec19765a41dc92f7b58ee09340a8b5e53968fe59d0cb9"
 ],
 "1843": [
  "cl1329_keyan11/w15_review_28i/records/gate_15_r2.txt",
  "e3a30a86c50719f67eae036d70f2bfade1ffcd64a196f42976be6f4ffb3f413e"
 ],
 "1844": [
  "cl1329_keyan11/w15_review_28i/pages_15_r2.js",
  "eb683d5a5b0143c5eae88c55f55d4255b2f49877efb69fb06de7a972851667b1"
 ],
 "1845": [
  "cl1329_keyan11/w15_review_28i/records/session_15_r2.json",
  "825083df478acfb788bec1000713a5cf37dbcfdce14acf811dbab116896d5330"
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
data=json.loads((R/'session_15_r2.json').read_text(encoding='utf-8-sig'))
ck('thread',data['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',data['turns'],['01a2bd12-af03-74b3-aca8-6e4848e74b34'])
ck('start',data['first'],data['turns'][0])
for when in ['before','after']:
    ck(when,data['collector'][when],ref['1844'][1])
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
ck('invocations',ran,['zero15_r2.py','format15_r2.py','gate_i.py'])
for k,(p,h) in ref.items():
    i=int(k)
    if i in (1804,1805,1806,1808,1810,1811,1812,1815,1835,1836,1839,1840,1844):role='工具'
    elif i in (1800,1801,1802,1803,1807,1809,1813):role='前提 第1、2节原判与解释边界'
    elif i in (1830,1831,1832,1833,1834,1837,1838,1841):role='前提 修订说明及四条同源引证'
    elif i in (1842,1843):role='前提 修订稿文证'
    elif i==1845:role='前提 本次扫描范围'
    else:role='前提 首稿核对记录'
    print(role,'C'+k,p)
for i in (1810,1836,1840):
    src=(T/ref[str(i)][0]).read_bytes()
    calls=[]
    for node in ast.walk(ast.parse(src)):
        if isinstance(node,ast.Call):
            op=getattr(node.func,'attr',getattr(node.func,'id',None))
            if op in {'unlink','rename','remove','rmdir','rmtree','kill','run','Popen','call','system','open','read_bytes','read_text','write_text','write_bytes','exec','eval','mkdir','import_module','__import__'}:
                calls.append((node.lineno,op))
    print('source operations',i,calls)
    allowed={'read_bytes','read_text'}
    if i==1810:allowed.add('run')
    ck('other operations '+str(i),[x for x in calls if x[1] not in allowed],[])

rec=raw(1842)
ck('binding',rec[1],'draft sha256 after fill: '+ref['1838'][1])
ck('tail',rec[-1],'RESULT: PASS')
ck('flags', [s for s in rec if s.startswith('flags:')],['flags: 0'])
ck('value receipts',[s.split()[0] for s in rec if ' VALUE source ' in s],['C1820','C1821','C1822','C1823'])
print('背景 本机修订派发及上轮本会话既有核对，未另追原件。验收计划沿原单，限文证静核，无新增实验或功能验收。')
print('来源 Codex read_thread，本轮派发至取页。工具输出与会话正文不入底单。子程序按已绑定入口、文证声明及源文件另列。')
print('工具 取页后手补 pages_15_r2.js 后摘要、records/session_15_r2.json 新增及摘要、audit_15_r2.py 新增和执行、records/audit_15_r2.txt 输出与回读。')
print('未覆盖 系统其他会话、系统级进程与隐式库加载，不据此判断。未接站，服务器命令和 SSH 行号不适用。')
print('未查到的原判后件沿原答，不是本次应交文件。本次无应有而缺失的指定文件。')
print('RESULT: PASS')
