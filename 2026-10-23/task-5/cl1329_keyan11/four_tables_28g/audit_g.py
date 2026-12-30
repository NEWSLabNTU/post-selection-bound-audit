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

import re,json,ast,difflib,os,collections
catalog={
 "900": [
  "zero_g.py",
  "983c4eebae71951d7ea8fde592b501ce0873fa6184b2cb3b4fdd3dae6b7f9728"
 ],
 "901": [
  "records/zero_g.txt",
  "c2b2b671a10b4a0de7928b6b4347bb747fd56fcb03067fa405ba877b3832ca1b"
 ],
 "902": [
  "bind_g.py",
  "29864cf5cb3f5dace5bec7b24c20c8538b1eee75913ce35b5a1ddd2eb383f401"
 ],
 "903": [
  "records/bind_g.txt",
  "80734e66f479b1773727f10b3b96972edff69d62f62b52ff303414179e13740e"
 ],
 "904": [
  "index_g.py",
  "dabd9fc301d0b344a0d750245d4b9e83e8422d8e37982790420437249989eeed"
 ],
 "905": [
  "records/index_g.txt",
  "b47050a2663cf4f82fb999d8a3d9345da51ca1e63066187d74c51e7baa326d29"
 ],
 "906": [
  "bridge_g.py",
  "77ec3d2d53de9786bd6173608dde22a78d345fa4e1f869f8b6a158289a617465"
 ],
 "907": [
  "records/bridge_g.txt",
  "da9ec2c6eff73e99569d2f40b6c744be4beabb4895179e53d75ecc64cb5524ab"
 ],
 "908": [
  "pack_g.py",
  "1cf7dae85c5832c219b6dc7fc513cad1dffd7fd5a4ddf9d25c8b023d5e128905"
 ],
 "909": [
  "records/pack_g.txt",
  "adbd01c4d9ee8a373c687234a9a44200b3aeb35ac1dd3c4672b8b47102d581ba"
 ],
 "910": [
  "repair_zero.py",
  "5b5682ed889a8f3e26648d7bd18ade2ad3b28fd450d4d667b974462011a5a350"
 ],
 "911": [
  "records/repair_zero.txt",
  "56b8d06d505bcf806e8016c041e9bfa5be0ddba1403a9759daa32f4cdb5a58ae"
 ],
 "912": [
  "marker_observation_g.py",
  "d68edda03c27044126176fed8208d37cc9e86053a42b6e17174ed18bd420f7dd"
 ],
 "913": [
  "records/marker_observation_g.txt",
  "c3566d874ff15d296a2c4fed6e2cb4359210a761f972c6f88e3be97f6e676e73"
 ],
 "914": [
  "records/marker_change.diff",
  "4c5373ee2aa1933be388e482bde3cc4c01c1f1dcbc910b23b600eebc6b422f2e"
 ],
 "915": [
  "pack_g_r2.py",
  "df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4"
 ],
 "916": [
  "records/pack_g_r2.txt",
  "29c27af99e5c3d454d22f07e9479bed5e2a42a19b1ce558db076c52593210ac2"
 ],
 "917": [
  "request28g.sh",
  "1ba8f453f6fe57eba8bf329c4e786f0151756bcd76e52b51280f967fb8df3927"
 ],
 "918": [
  "old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "919": [
  "cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "920": [
  "additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 "921": [
  "job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "922": [
  "receive_g.py",
  "3ba1a504891319447b0759a20edd6ed5cd0abe0ccee18bea74176ccf8c6b399a"
 ],
 "923": [
  "synthetic_g.py",
  "76ced645d749d85b941e48d3553c533d7d2fb5ea916cb6f1b189d39b3bc4afb4"
 ],
 "924": [
  "check_g.py",
  "26679977358baee16e9518041b31966538b6c2d19b3846244d0df46408deb682"
 ],
 "925": [
  "gate_g.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "926": [
  "PLAN_G.md",
  "cd9434f7805d843fe2e5a9d1b7b8f7903fba3d23770bebde3e545c7200c2cba0"
 ],
 "927": [
  "wf_zero_g.py",
  "9c46ca3f5c71d7adc8650c29b784e6f28f5705d93186e1f9bfaaed9638aa12de"
 ],
 "928": [
  "records/wf_zero_g.txt",
  "9948aeb860cbfa6d4752956d2686ec1a6dea4c25211661f6dc65de82490e8d52"
 ],
 "929": [
  "job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "930": [
  "pack_g_wf.py",
  "1659e1f50ea4067ae5c5aa3aa4f81de9d89b257414b0364fae4160530993fd47"
 ],
 "931": [
  "records/pack_g_wf.txt",
  "a3c83975b8136be9c8ae632a699de2ad2dcc1ff9dd83f18e8f5a38a4bcebafec"
 ],
 "932": [
  "request28g_wf.sh",
  "ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f"
 ],
 "933": [
  "receive_g_wf.py",
  "7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695"
 ],
 "934": [
  "synthetic_g_wf.py",
  "5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c"
 ],
 "935": [
  "check_g_wf.py",
  "6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f"
 ],
 "936": [
  "PLAN_G_WF.md",
  "4bc17895e180fc64b7db4b83abcef3dfbd72811571365008a42ecd42ae100417"
 ],
 "937": [
  "CLAIMS_PLAN_G_WF.txt",
  "9e0944c5a6cc93b237be76ef3d62ed911c3b9c4c323ef1b683cbe1c3d8980168"
 ],
 "938": [
  "records/gate_plan_g_wf.txt",
  "0472b2d366df9710029069b1627590341c1d420c4f3cdcebf3a71a5b0fb88408"
 ],
 "939": [
  "records/check_g_wf.txt",
  "a04c1aabe71009f1fcf04457b2d609685da78525f3edac66cbcd1106a95e9e24"
 ],
 "944": [
  "records/session_g.json",
  "f7dc161236436caa1bf7f82dbd266c643ca331286e2f58f363e6dec7116a9a38"
 ],
 "947": [
  "decide_zero_g.py",
  "8285629dc8bd18196c05b3c926f77af94ce019a192be18e0132fde3947f8e2e0"
 ],
 "948": [
  "records/decide_zero_g.txt",
  "7561de330f0ecf46360367b33e31af52747331c6a45dc7fe28e66772d0ea5565"
 ],
 "949": [
  "plan_delta_g.py",
  "80fb8f7d6d0a0c18d50ed4e1242b17574355e9c59e67a7ade2e95ac659e54a3c"
 ],
 "952": [
  "PLAN_G_WF_HEADER.md",
  "4f8cd5bd3c3ac06fa6b2d2a4d5a2318d22b7f83b1b8a8275fbd93f3a2249af02"
 ],
 "953": [
  "CLAIMS_PLAN_G_WF_HEADER.txt",
  "7fc966a465582e912ded632f6d2673cdb10aa8ad98b6c81ec583637112e5f0ed"
 ],
 "954": [
  "records/gate_plan_g_wf_header.txt",
  "7c5350c112c76be532daf8e3965bfd26fb6ba9180617d142c4809ac5b605e30c"
 ],
 "955": [
  "records/plan_delta_g.txt",
  "e4ddd65434b1d4b5e2cc8b26099016a51f22cc4379eacfedbcaa6704d97b6070"
 ],
 "956": [
  "records/session_cursor_first_error_g.txt",
  "c666669ccbb3e9fe6cec6b1b6913de999abbb36ac380587fc4a4d60eee9cd0ad"
 ],
 "957": [
  "records/page_first_g.js",
  "259619d47d5611ad7278ac4c2880d194c1f7fc2faa1b7fe1ad3505944147af06"
 ],
 "958": [
  "records/page_structure_g.js",
  "855a261c2e54171de5f48d2cd4764864de6035a1bfb8ef3da1b3952f7954a544"
 ],
 "959": [
  "records/page_structure_g.json",
  "bd23826e82804effa7d4a6bf1873d2bbc3cc90dce09d89839b5bd3fe1d461044"
 ],
 "962": [
  "run_zero_g.py",
  "259b998948d290c290a53f194b41e09123621d2beaed907eea20618dd12421a7"
 ],
 "963": [
  "records/run_zero_g.txt",
  "fc0c222da47367974f1d4f0d00335c5593f2f8eb36ecff3a97880389364105ae"
 ],
 "964": [
  "before_once_g.py",
  "10547eb58448e091759d335ad611d8b9872146b79e3ffcb71e1cafab84a3dcee"
 ],
 "965": [
  "records/before_once_g.txt",
  "6a418159f3db173b4fa66f91aee8b147b6564a249dcb104ed5dc31cde5915f4a"
 ],
 "966": [
  "records/once_permission_refusal_g.txt",
  "6a1b3ad81ba77d01041dbe3a16ea0540ad104f13fc98d01eb20127299a0fd319"
 ],
 "967": [
  "default_zero_g.py",
  "b01b80ba4d25e0f8ce56083015bb2b3145305fc6ecedb3fbaf018d099071c979"
 ],
 "968": [
  "records/default_zero_g.txt",
  "bceece8b3be8987f431115af7fdfdb62824a4e94620685a56030ad9aa575ce2e"
 ],
 "969": [
  "records/ordinary_once_g.json",
  "67759cb9ebfdffa0dea0af5d4a7dcc674149278696a8dd84b718ad36befda6fe"
 ],
 "972": [
  "records/page_reason_g.txt",
  "8cc7f9d53303646ca25a181d100e684aa50505fa4b3a5ce196d64342d6f1e97b"
 ],
 "973": [
  "records/page_fixed_g.js",
  "7a6b77dc87c84109ac887f3b4e9d8800528baaa435a9ed7295a4041aac1dba4b"
 ]
}
external={
 "27": "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
 "730": "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
 "735": "cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
 "736": "cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt",
 "737": "cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
 "738": "cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt",
 "740": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
 "741": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
 "759": "cl1329_keyan11\\four_tables_28f\\table2.py",
 "772": "cl1329_keyan11\\four_tables_28f\\HANDOFF_T2_28F.md",
 "773": "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_T2_28F.txt",
 "795": "cl1329_keyan11\\four_tables_28f\\extensions.py",
 "806": "cl1329_keyan11\\four_tables_28f\\HANDOFF_MORE_28F.md",
 "807": "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_MORE_28F.txt",
 "830": "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_28g.json",
 "831": "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_THREE_WOMD_ORIGINAL_28G.md",
 "832": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt",
 "833": "cl_mainline_coord_resume_20261226\\takeover\\BRIDGE_AB_OLD_SUPPORT_28G.md",
 "834": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_BRIDGE_AB_OLD_SUPPORT_28G.txt",
 "835": "cl_mainline_coord_resume_20261226\\takeover\\REPAIR_PACK_COUNT_28G.md",
 "836": "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_REPAIR_PACK_COUNT_28G.txt",
 "850": "cl1329_keyan11/deep_1225/deep_02.py",
 "851": "cl1329_keyan11/deep_1225/sec4/deep_sec4_01.py",
 "852": "cl1329_keyan11/b2_1226/item4b_run01.template.sh",
 "853": "cl1329_keyan11/b2_1226/b2_k115_01.py",
 "854": "cl131_post_seed2_tools/phase_b/ssh_log.py",
 "855": "cl1329_keyan11/b2_1226/look_item4b_02.sh",
 "856": "cl1329_keyan11/four_tables_28f/gate_f.py",
 "857": "cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl243_core.py",
 "940": "cl_mainline_coord_resume_20261226/takeover/MATCH_WF_SEED_BEFORE_28G.md",
 "941": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MATCH_WF_SEED_BEFORE_28G.txt",
 "942": "cl1328_wf_origin/womd_schema_28g/HANDOFF_WF_SCORED_SCHEMA_28G.md",
 "943": "cl1328_wf_origin/womd_schema_28g/CLAIMS_HANDOFF_WF_SCORED_SCHEMA_28G.txt",
 "950": "cl_mainline_coord_resume_20261226/takeover/DECIDE_G_WF_PLAN_HEADER_28G.md",
 "951": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DECIDE_G_WF_PLAN_HEADER_28G.txt",
 "960": "cl_mainline_coord_resume_20261226/takeover/RUN_WOMD_THREE_ORIGINAL_28G_r3.md",
 "961": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RUN_WOMD_THREE_ORIGINAL_28G_r3.txt",
 "970": "cl_mainline_coord_resume_20261226/takeover/DEFAULT_PERMISSION_W28G_01.md",
 "971": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DEFAULT_PERMISSION_W28G_01.txt",
 "1800": "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
 "13152": "cl1329_keyan11\\b2_1226\\pc_fallback_same_windows_1226\\columns.py"
}
print('SOURCE: local Codex read_thread; latest 28G snapshot through original ordinary command and pagination setup; no foreign threads')
for c,(name,pin) in catalog.items():
    ck('C'+c+' '+name,hashlib.sha256((D/name).read_bytes()).hexdigest(),pin)
raw=json.loads((R/'session_g.json').read_bytes())
ck('thread',raw['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',raw['turns'],["01a2bb92-0e95-7a30-bb8d-1f2aaeed686d","01a2bb90-7d44-7e93-8a2c-39d00ccddc15","01a2bb8d-3645-7ab0-8856-94af01bf6f29","01a2bb86-8070-74e3-b15a-7177393d50dc","01a2bb7f-8aef-73f1-94a2-8b79face6bf2"])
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
print('PAGINATION DELTA')
for x in difflib.unified_diff((R/'page_first_g.js').read_text('utf8').splitlines(),(R/'page_fixed_g.js').read_text('utf8').splitlines(),fromfile='page_first_g.js',tofile='page_fixed_g.js',lineterm=''):print(x)
print('RAW EXECUTION SCAN: full command lines in session_g.json, output omitted; scope local commandExecution/fileChange only')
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
    if 'receive_g_wf.py W28G-01' in plain:calls.append((i,plain))
    if x['exitCode']!=0:failures.append((i,x['exitCode']))
    print(i,'工具',x['id'],'rc',x['exitCode'],plain)
ck('destructive commands or deletes',bad,[])
ck('raw direct transport commands',links,[])
ck('single ordinary wrapper invocation',len(calls),1)
result=json.loads((R/'ordinary_once_g.json').read_bytes())
ck('matches original command',calls[0][1].strip('"').strip("'"),result['cmd'])
print('commands and changes',report,'retained nonzero shell exits',failures)
print('separately preserved: pre-command permission refusal, pagination JS error; no claim of station status')
print('receipt artifacts local file names only (administrative inventory, no new readback)')
for name in ['claimed_g.json','admin_g.json']:print('entry',name,'present',os.path.lexists(R/name))
print('process observation',result['final'])
print('PYTHON DIRECT ACTION SITES, static statements only')
for c,(name,h) in catalog.items():
    if not name.endswith('.py'):continue
    source=(D/name).read_bytes()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node,ast.Call):
            last=getattr(node.func,'attr',getattr(node.func,'id',None))
            if last in {'run','Popen','system','remove','rmdir','unlink','rename','move','rmtree','write_text','write_bytes','exec','open'}:
                print('工具','C'+c,name,node.lineno,last)
print('BINDINGS: 第1条 依据和修订, 第2条 验收和口径, 第3条 权限和现场, 第4条 审计。卷内输入表只引已核脚本和已存记录。')
for k,p in external.items():
    n=int(k)
    use='工具' if n in (27,856,1800) else '背景' if n in (735,736,740,741,772,773,806,807,852,853,855,857,13152) else '前提 第3条' if n in (854,960,961,970,971) else '前提 第1条' if n in (830,831,832,833,834,835,836,940,941,942,943,950,951) else '前提 第2条'
    print(use,'C'+k,p)
for k,(p,h) in catalog.items():
    n=int(k)
    if n in (956,957,958,959,972,973,944):use='前提 第4条'
    elif n in (962,963,964,965,966,967,968,969,933):use='前提 第3条'
    elif n in (905,907,918,919,920,929,931,932,934,935,939,952,953,954):use='前提 第2条'
    elif n in (901,903,908,909,911,913,914,915,916,917,928,936,937,938,948,955):use='前提 第1条'
    elif n in (921,922,923,924,926):use='背景'
    else:use='工具'
    print(use,'C'+k,p)
for f in ('research-core/SKILL.md','research-analysis/SKILL.md','cl635_skills_release_active/ENVIRONMENT.md','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','audit_g.py','records/audit_g.txt'):print('工具',f)
print('前提 第2条 b2_1226/look_item4b_02_done.txt approved three-model line subset only via C904/C905; old_columns.sha C915/C930; not reopened')
print('前提 第3条 receipt and wrapper C933 and source C854; command body C932 L1-51. No SSH number verified by receiver. No lookup of new station or wrapper logs.')
print('UNSCANNED after snapshot: session_g.json, audit_g.py, its execution/output, handoff and gate, identified in handoff. Bound internals from existing files, no shell history outside this conversation.')
print('SYNTHETIC EVIDENCE, stored output only')
lines=(R/'check_g_wf.txt').read_text('utf8').splitlines()
for family,n in [('I4_Q',36),('I4_RAND',36),('I4_ABSPLIT',8),('I4_TERCILE',36)]:
    ck(family+' synthetic keys',sum(s.startswith(family+' ') for s in lines),n)
neg=[s for s in lines if re.search(r" observed \('(?:PermissionError|Stop|ValueError)',",s)]
ck('synthesized exact refusal matches',sum(s.split(' observed ')[1].split(' expected ')[0]==s.split(' expected ')[-1] for s in neg),len(neg))
ck('stored exit',lines[-1],'exit observed 0 expected 0')
print('RESULT: PASS')
