from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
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

import json,ast,re,collections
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
 "918": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "919": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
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
 "939": [
  "cl1329_keyan11/four_tables_28g/records/check_g_wf.txt",
  "a04c1aabe71009f1fcf04457b2d609685da78525f3edac66cbcd1106a95e9e24"
 ],
 "952": [
  "cl1329_keyan11/four_tables_28g/PLAN_G_WF_HEADER.md",
  "4f8cd5bd3c3ac06fa6b2d2a4d5a2318d22b7f83b1b8a8275fbd93f3a2249af02"
 ],
 "953": [
  "cl1329_keyan11/four_tables_28g/CLAIMS_PLAN_G_WF_HEADER.txt",
  "7fc966a465582e912ded632f6d2673cdb10aa8ad98b6c81ec583637112e5f0ed"
 ],
 "960": [
  "cl_mainline_coord_resume_20261226/takeover/RUN_WOMD_THREE_ORIGINAL_28G_r3.md",
  "9356a023383a3d2b392ca0d15c7e33335fb79ef1be700d4b80e016d02f24a94c"
 ],
 "961": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RUN_WOMD_THREE_ORIGINAL_28G_r3.txt",
  "8ec235829a69233cd5dcb844dec01ee3397200b55b3b017622fa096e3cefc8e4"
 ],
 "969": [
  "cl1329_keyan11/four_tables_28g/records/ordinary_once_g.json",
  "67759cb9ebfdffa0dea0af5d4a7dcc674149278696a8dd84b718ad36befda6fe"
 ],
 "970": [
  "cl_mainline_coord_resume_20261226/takeover/DEFAULT_PERMISSION_W28G_01.md",
  "024996ca118b17039dec51bc6855ffb7982081a48c795ba84985557a7cee00db"
 ],
 "971": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DEFAULT_PERMISSION_W28G_01.txt",
  "79df2a0dac8de16b1a5e505a249b2399dcf480a3b03d14157b021bc376616fc7"
 ],
 "975": [
  "cl1329_keyan11/four_tables_28g/records/net_zero_g.txt",
  "e3962d932faac0e367410c016b90adba108c81de44485d989b0b9ae919479797"
 ],
 "979": [
  "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
  "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
 ],
 "989": [
  "cl1329_keyan11/four_tables_28g/records/gate_local_g.py",
  "fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8"
 ],
 "990": [
  "cl1329_keyan11/four_tables_28g/records/PLAN_RESUME_G.md",
  "898e0f0e49cb4a292d5fad9e2f9b3847d8dd7af8ae1309c5e1195597ef309502"
 ],
 "991": [
  "cl1329_keyan11/four_tables_28g/records/CLAIMS_PLAN_RESUME_G.txt",
  "0a3381a6247e604fa078200a99fd1a47dac5d8b7bf7b45509fda7510bc6a757f"
 ],
 "993": [
  "cl1329_keyan11/four_tables_28g/records/test_resume_g.txt",
  "49e8ab03107ff04a2bd6319845263b24a686d1be6451d8aa0ef9a05ce5107226"
 ],
 "1100": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_WOMD_THREE_ORIGINAL_28G_r2.md",
  "fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0"
 ],
 "1101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt",
  "d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c"
 ],
 "1102": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_28g.json",
  "db2879aea43e2089ebc55017193b8341bb6ea229ef580c85bc155838b82e27fb"
 ],
 "1103": [
  "cl_mainline_coord_resume_20261226/takeover/records/pre_resume_28g.txt",
  "2052cc9845a4ddda8249d0babf52a822ebb89c4f754d14f1cc3ad0f94c69fc0b"
 ],
 "1104": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.md",
  "9491d46103ddf9dd588c8946f7c8ff7d78d7007a0dfa9236fdc4f50b96418789"
 ],
 "1105": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_TABLES_AND_TRANSPORT_28G_r3.txt",
  "5879e744c3e56fe65878d535037d329c87ecbafbfb2b345d1dc7e09b3bcc95ea"
 ],
 "1110": [
  "cl1329_keyan11/four_tables_28g/records/resume01_zero.py",
  "deeffe8643c3a67fbac1d595273cf07c7eabd24756dd61ab9689428a35b41c1d"
 ],
 "1111": [
  "cl1329_keyan11/four_tables_28g/records/resume01_zero.txt",
  "0b80964fe950fc17e2e41546a950fa7ef69aabbedf23e3678378fd268e691b0e"
 ],
 "1112": [
  "cl1329_keyan11/four_tables_28g/records/resume01_before.py",
  "47f4bc499472a300dfa29228c8d2468d254ab44ca416c8a23e2283e1db694b76"
 ],
 "1113": [
  "cl1329_keyan11/four_tables_28g/records/resume01_before.txt",
  "84a6a3462c89a7b1bf1694558bf6fb28f4c49c2e87798cd3580076ed99ff6626"
 ],
 "1114": [
  "cl1329_keyan11/four_tables_28g/records/resume01_call.json",
  "ac2cc8e441bb6ca1843e56ab7a01b25a8f62dba0657f0b45e64179df4ec9f068"
 ],
 "1115": [
  "cl1329_keyan11/four_tables_28g/records/resume01_end.py",
  "cb6782c939de61c08bba10c9a63532d8aebc834eaebf49dd44f63f2e429e5b61"
 ],
 "1116": [
  "cl1329_keyan11/four_tables_28g/records/resume01_end.txt",
  "0198fe351fb2a7ec2e062dd248fd2b562f10fb6b99e582d851ccf89fd3b6cb68"
 ],
 "1117": [
  "cl1329_keyan11/four_tables_28g/records/claimed_g_resume.json",
  "f8091c79c9f79dd052dbd21103e660b062b08124744cf15d06f80535c8a2268e"
 ],
 "1118": [
  "cl1329_keyan11/four_tables_28g/records/admin_g_resume.json",
  "11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566"
 ],
 "1119": [
  "cl1329_keyan11/four_tables_28g/records/resume01_pages.js",
  "83cdd979dc5bfe22e213887055ad093727b53a0a879725a2f24f6bcc60ed6581"
 ],
 "1120": [
  "cl1329_keyan11/four_tables_28g/records/resume01_session.json",
  "08a027e9bb0cab3fdf9948f4d631cb918f8290fc80741fd35a8f000b96914dad"
 ],
 "1121": [
  "cl1329_keyan11/four_tables_28g/records/net_both_vpn_after.txt",
  "c22251a690d6fa4275f504babeea9d32d8c8aa20aa02dae23382d2aebe351ccb"
 ],
 "1122": [
  "cl1329_keyan11/four_tables_28g/records/HANDOFF_G.md",
  "81d6ac0fa01fa371b27318612f4a5f4ba7d29853c4b2b42eea438a8a84995aa0"
 ],
 "1123": [
  "cl1329_keyan11/four_tables_28g/records/CLAIMS_HANDOFF_G.txt",
  "3591bf3a6177e7230d4da7edf5e191afe192dbd21472e314cfbc5472ac2c829c"
 ]
}
print('Source: Codex own turn from RESUME01 dispatch through post-run receipt verification; no chat bodies, no remote outputs in snapshot.')
for k,(p,h) in catalog.items():
    ck('C'+k+' '+p,hashlib.sha256((T/p).read_bytes()).hexdigest(),h)
raw=json.loads((R/'resume01_session.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],['01a2bba4-1e0a-7633-afa9-633e9c8fda1b'])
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

print('RAW SCAN')
unsafe=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:remove-item|remove-itemproperty|clear-content|set-content|move-item|rm|mv|rmdir|del|erase|rd|sudo|kill|taskkill|shutdown|stop-process|pkill|git\s+(?:clean|reset|push)|format-volume)(?=\s|$)')
direct=re.compile(r'(?i)(?:^|[\s;|&\x22\x27])(?:ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-restmethod)(?=\s|$)')
report=collections.Counter()
bad=[]; links=[]; calls=[]; failures=[]
for i,x in enumerate(events,1):
    if x['type']=='fileChange':
        for z in x['changes']:
            path=Path(z['path']).relative_to(D)
            report['change']+=1
            print(i,'工具',x['id'],z['kind']['type'],path,x['status'])
            if z['kind']['type'] not in ('add','update'):bad.append(i)
        continue
    report['shell']+=1
    cmd=x['command']
    plain=cmd.split(' -Command ',1)[-1]
    if unsafe.search(plain):bad.append(i)
    if direct.search(plain):links.append(i)
    if re.search(r'receive_g(?:_wf|_resume)?\.py\s+W28G-01',plain):calls.append((i,plain))
    if 'ssh_log.py' in plain:links.append(i)
    if x['exitCode']!=0:failures.append((i,x['exitCode']))
    print(i,'工具',x['id'],'rc',x['exitCode'],plain)
ck('destructive commands or deletes',bad,[])
ck('raw direct transport commands',links,[])
ck('single ordinary wrapper invocation',len(calls),1)
result=json.loads((R/'resume01_call.json').read_bytes())
ck('matches original command',calls[0][1].strip('"').strip("'"),result['cmd'])
print('commands and changes',report,'retained nonzero shell exits',failures)

ck('nonzero shell exits',failures,[])
print('BOUND OPERATIONS')
for k in ['1110','1112','1115','979','854','989']:
    p=T/catalog[k][0]
    for node in ast.walk(ast.parse(p.read_bytes())):
        if isinstance(node,ast.Call):
            last=getattr(node.func,'attr',getattr(node.func,'id',None))
            if last in {'run','Popen','system','remove','rmdir','unlink','rename','move','rmtree','write_text','write_bytes','exec','open','mkdir','write_new','read_file','from_log','load','accept'}:
                print('工具 C'+k,p.name,node.lineno,last)
print('BINDINGS by section. 1 scope, 2 command and terminal, 3 audit.')
for k,(p,h) in catalog.items():
    i=int(k)
    reason='工具' if i in {1110,1112,1115,989} else '背景' if i in {1104,1105,1122,1123} else '前提 第3节' if i in {1119,1120} else '前提 第2节' if i in {854,929,932,979,1114,1116,1117,1118} else '前提 第1节'
    print(reason,'C'+k,p)
print('前提 第1节 directory entries only records/claimed_g.json present, records/admin_g.json absent at intake per C1113. No new local missing receipt.')
print('前提 第2节 audit records by the sole receiver, no direct log reread; timestamps from authenticated admin record.')
v=json.loads((R/'admin_g_resume.json').read_bytes())
print('前提 第2节',v['start'],v['end'],'SSH ID',v['n'],'rc',v['rc'],'remote body is C932, original 241 script, no other command')
base=Path(catalog['854'][0]).parent/'ssh_log'/('%04d_%s'%(v['n'],v['host']))
for file,scope in [('request.txt','L1-'+str(len((D/'request28g_wf.sh').read_bytes().splitlines()))),('stdout.txt','L1'),('stderr.txt','empty'),('meta.json','all, eight fields, line range by wrapper formatting')]:
    print('前提 第2节',base/file,scope)
print('工具 原审计口自动追加 index.jsonl，仅本次编号，未打开合并索引。站端内部访问逐项见执行令原表与绑定工作程序，不转站内日志或指纹。')
for p in ('cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','records/resume01_scan.py','records/resume01_scan.txt','records/resume01_gate.txt'):
    print('工具',p)
print('Excluded after snapshot: serialize own session, scan, handoff and local document gate. Explicitly listed in handoff.')
print('RESULT: PASS')
