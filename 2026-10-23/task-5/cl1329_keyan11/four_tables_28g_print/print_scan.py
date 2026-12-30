from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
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

import re,collections,ast,json
catalog={
 "759": [
  "cl1329_keyan11\\four_tables_28f\\table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "795": [
  "cl1329_keyan11\\four_tables_28f\\extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "854": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "920": [
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "929": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "932": [
  "cl1329_keyan11/four_tables_28g/request28g_wf.sh",
  "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
 ],
 "979": [
  "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
  "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
 ],
 "1100": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_WOMD_THREE_ORIGINAL_28G_r2.md",
  "fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0"
 ],
 "1101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt",
  "d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c"
 ],
 "1118": [
  "cl1329_keyan11/four_tables_28g/records/admin_g_resume.json",
  "11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566"
 ],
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
 "1203": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "1204": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "1205": [
  "cl1329_keyan11/four_tables_28g/records/HANDOFF_W28G_RESUME01.md",
  "95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f"
 ],
 "1206": [
  "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_W28G_RESUME01.txt",
  "23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53"
 ],
 "1207": [
  "cl1329_keyan11/four_tables_28g/records/print_pc_zero.py",
  "185b54c71e7fc322569b6df3acd4bcc0f991213342e381b879cab67c9d0fe7a3"
 ],
 "1208": [
  "cl1329_keyan11/four_tables_28g/records/print_pc_zero.txt",
  "5c36179f69414a92171d7347146b11103fe7e1608b57365b29e532013ce54bc2"
 ],
 "1210": [
  "cl1329_keyan11/four_tables_28g_print/sources.py",
  "09a9db78bbb1e91c1c7bedc18edea31495ffd3860e0c9301194222ed3ce03516"
 ],
 "1211": [
  "cl1329_keyan11/four_tables_28g_print/records/sources.txt",
  "e66e735c2bd546dee16ca42bdfa769035777d9536aa2353f7723730e5c643f12"
 ],
 "1212": [
  "cl1329_keyan11/four_tables_28g_print/print_pair.sh",
  "346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40"
 ],
 "1213": [
  "cl1329_keyan11/four_tables_28g_print/receive_pair.py",
  "9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f"
 ],
 "1214": [
  "cl1329_keyan11/four_tables_28g_print/prove_print.py",
  "6509a691a949e8dc408c5dafad8982489c5bc26973201eae651f1cf8af547222"
 ],
 "1215": [
  "cl1329_keyan11/four_tables_28g_print/gate_print.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1216": [
  "cl1329_keyan11/four_tables_28g_print/records/print_pages.js",
  "eb42836f5281dae088561d47b43ab4dc12cd7761774764a304bb51fd97403443"
 ],
 "1217": [
  "cl1329_keyan11/four_tables_28g_print/PLAN_PRINT_PC.md",
  "3bedb8af6979cee5995cefb3867d827f1379c13ff79dac4ccc97032190afeb6e"
 ],
 "1218": [
  "cl1329_keyan11/four_tables_28g_print/CLAIMS_PLAN_PRINT_PC.txt",
  "bde5574b4fea062bd7695a67b362752236d9f215c5ca0453e9cdefb462e849ea"
 ],
 "1219": [
  "cl1329_keyan11/four_tables_28g_print/records/gate_print_plan.txt",
  "7208dff81b4af32fed3b017b481b80823c98f62fd8fbe090a099d8892ad7dd29"
 ],
 "1220": [
  "cl1329_keyan11/four_tables_28g_print/records/prove_print.txt",
  "05cd9c577db6e7485c688839c656f167909bcccd6f110035a06d1870e9a4fbaf"
 ],
 "1221": [
  "cl1329_keyan11/four_tables_28g_print/records/print_session.json",
  "5e4d10aac477220591e1443eba5dd10e1ad2aefd8fcca8e5ded35c4f38564534"
 ],
 "1800": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
}
print('Source: own Codex items through local acceptance only, no tool outputs or chat bodies')
for k,(p,h) in catalog.items():
    ck(k+' '+p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
raw=json.loads((R/'print_session.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],['01a2bbb1-e15e-77c2-b969-d4c2c57b2213'])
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

ck('direct transport or production command',calls,[])
ck('nonzero commands',failures,[])
print('observed events',report)
print('Bound operations; fake receiver replaces process, ACL and POSIX input before executing any transport code')
for k in ['1207','1210','1212','1213','1214','1215']:
    p=T/catalog[k][0]
    b=p.read_bytes()
    if p.suffix=='.sh':b=b.split(b"<<'END_PRINT_PC'\n",1)[1].split(b"\nEND_PRINT_PC\n",1)[0]
    for node in ast.walk(ast.parse(b)):
        if isinstance(node,ast.Call):
            last=getattr(node.func,'attr',getattr(node.func,'id',None))
            if last in {'run','Popen','system','remove','rmdir','unlink','rename','move','rmtree','write_text','write_bytes','exec','open','mkdir','write_new','main','fdopen','private'}:
                print('工具 C'+k,p.name,node.lineno,last)
print('BINDINGS 1 = scope and plan, 2 = handoff and test, 3 = session audit')
for k,(p,h) in catalog.items():
    n=int(k)
    use='工具' if n in {1207,1210,1215,1800} else '背景' if n in {979,932,1203,1204} else '前提 第3节' if n in {1216,1221} else '前提 第2节' if n in {854,1212,1213,1214,1219,1220} else '前提 第1节'
    print(use,'C'+k,p)
for file in ['ssh_log.py','ssh_log/index.jsonl','ssh_log/0001_10.4.42.241/request.txt','ssh_log/0001_10.4.42.241/stdout.txt','ssh_log/0001_10.4.42.241/stderr.txt','ssh_log/0001_10.4.42.241/meta.json','delivery/missing_first.json','delivery/overall.json','delivery/additional.json']:
    print('工具 records/fixture_print_only/'+file,'synthetic only')
for file in ['cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','print_scan.py','records/print_scan.txt','records/gate_print_handoff.txt']:print('工具',file)
print('No site command. No real request or private log collected. Later writes of own snapshot, scan, handoff and gate must be supplemented manually.')
print('RESULT: PASS')
