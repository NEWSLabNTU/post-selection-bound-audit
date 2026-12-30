from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[1]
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
import json,re
ref={
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "3295": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ],
 "3296": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ],
 "3479": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29j/pages_j.js",
  "ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d"
 ],
 "3734": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/ndp29l.py",
  "a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64"
 ],
 "3749": [
  "cl1329_keyan11/aux_29l_site/gate_site.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "3772": [
  "cl_mainline_coord_resume_20261226/takeover/EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "3773": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt",
  "1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6"
 ],
 "3774": [
  "cl1329_keyan11/aux_29l_site/zero_nd01_r5.py",
  "bb15c1edcef3c34e576f8b804a84b0a108b89d7a238c1a8c8c79e4f213d06645"
 ],
 "3775": [
  "cl1329_keyan11/aux_29l_site/records/zero_nd01_r5.txt",
  "c1b87bce3906f02248900606a190e68651fa1c9681f78faf800baaca3cd7ccda"
 ],
 "3776": [
  "cl1329_keyan11/aux_29l_site/before_nd01.py",
  "be5e4328b8f22cad3cbf481b3fc86ce25efe7213c894ee164d62a284bf261754"
 ],
 "3777": [
  "cl1329_keyan11/aux_29l_site/records/before_nd01.txt",
  "981a1694b35e6340be753063cbfdfc2f38647de25736f0ba04804a4177ba2dfa"
 ],
 "3778": [
  "cl1329_keyan11/aux_29l_site/number_nd01.py",
  "1ecafa191ed151eb223d16bfd82b5681644a7654db258dd93bfdb866dc94e836"
 ],
 "3779": [
  "cl1329_keyan11/aux_29l_site/records/number_nd01.txt",
  "6ba70847a01a39a1c2034196c48c0aed1d304f362cefc5e174e2acad6d2a84a1"
 ],
 "3780": [
  "cl1329_keyan11/aux_29l_site/records/console_nd01.txt",
  "e4b8425941c18a78580209eeb27931a0a470aa3ca299e8131f6866a0ba4b7f91"
 ],
 "3781": [
  "cl1329_keyan11/aux_29l_site/records/after_nd01.py",
  "c7ea58fbccdbbdef5e7c56ec3f1dd87cb9dbc9d1d411b8e7b5ca166213807a39"
 ],
 "3782": [
  "cl1329_keyan11/aux_29l_site/records/proof_nd01.py",
  "7dac8431928831a697572d7c3841f1477f2b10d001248d678bc8832ffc6622b6"
 ],
 "3783": [
  "cl1329_keyan11/aux_29l_site/records/after_nd01.txt",
  "eb2f360bca4b796e85b758aad01e4de32b20b8ddf3ae0e261ef7b9d44b090e21"
 ],
 "3784": [
  "cl1329_keyan11/aux_29l_site/records/claimed_nd_site.json",
  "48eb2670f416dde87b5aeefe4f985c771d786d94ca88dcc18ae3478ba97771b9"
 ],
 "3785": [
  "cl1329_keyan11/aux_29l_site/records/admin_nd_site.json",
  "40d11ed4862c6221f5a7aa641f00ac65d98bcd70e390d8806d209ee80f34480c"
 ],
 "3786": [
  "cl1329_keyan11/aux_29l_site/records/session_nd01.json",
  "1199ecc2f369d6e06a58e98513d6d1d19a3390d8625fd3d13342d071adb9f95a"
 ],
 "3790": [
  "cl1329_keyan11/aux_29l_site/records/gate_nd01.py",
  "6a7b5b417156eb0465e73d256662b274e86764424e638c412478554111daf1b8"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5123": [
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 "5124": [
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 "5125": [
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5250": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "5251": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "5252": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "5254": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md",
  "f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec"
 ],
 "5263": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt",
  "6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c"
 ],
 "5315": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/HANDOFF_NDP_29L.md",
  "dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82"
 ],
 "5320": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "5410": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5412": [
  "cl1329_keyan11/aux_29l_site/assemble_nd_v2.py",
  "43bea12df03504daa2a61ec5c6be99225590a59e7431a45be352c17517c80351"
 ],
 "5413": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "5415": [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 "5416": [
  "cl1329_keyan11/aux_29l_site/records/assemble_v2.txt",
  "b19923803879af439e8908d11d98b11bc89dda1cb329569d2c71544437040e64"
 ],
 "5418": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_SITE.md",
  "6b17ef29836dfd80af5e6a75dfb1e460aaf3f8e08ab3af2535f36c22a467522f"
 ],
 "5419": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_SITE.txt",
  "a5483ffd3bff38fa26c35fbbb02f95ec580b0979592c7c69a5fca694f69c3217"
 ],
 "5420": [
  "cl1329_keyan11/aux_29l_site/records/verify_site.txt",
  "95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3"
 ],
 "5421": [
  "cl1329_keyan11/aux_29l_site/records/cold_nd.txt",
  "3d42b6e0f5106224d59d622dd4d86f759f984879e13614834f6cf6477a39a91d"
 ],
 "5424": [
  "cl_mainline_coord_resume_20261226/takeover/verify_nd_site_29l.py",
  "404ebb0c69fbccc288989f41437c59ee91696a87afc338abd5202ce111977b7a"
 ],
 "5425": [
  "cl_mainline_coord_resume_20261226/takeover/records/verify_nd_site_29l.txt",
  "46c3db5ada5354babbdead698d1e6c14b145ee9d121d2031a60c9a318a5932a1"
 ],
 "5435": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_DELTA.md",
  "2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255"
 ],
 "5436": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_DELTA.txt",
  "348e90de953a9ba9f5041d5074bf1b65160efa346ac60109eaa59690b9e1bb39"
 ],
 "5437": [
  "cl1329_keyan11/aux_29l_site/verify_site_v2.py",
  "f0960abebabd6c25854a79be3c90c107413ae9616bd6a4f30e65ffd542208035"
 ],
 "5438": [
  "cl1329_keyan11/aux_29l_site/records/verify_v2.txt",
  "3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f"
 ],
 "5439": [
  "cl_mainline_coord_resume_20261226/takeover/nd_29l_limits.py",
  "4de4953b593b9c6973a3fb07cc603768d4ee53ca6efe3737c2f1b0eb4747c228"
 ],
 "5440": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_29l_limits.txt",
  "71bd7aa3de920517a3d861efa0b7e36a23c9ee9413b9fbc8b559e4549e8621bc"
 ],
 "5445": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "5446": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 "5447": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ],
 "5449": [
  "cl_mainline_coord_resume_20261226/takeover/nd_receipt_source_29l.py",
  "7bd7757710346cb27aafaaa79815dac9072c6f4be8ba61667b61903aeda957fc"
 ],
 "5450": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_receipt_source_29l.txt",
  "762fe0136f1710a94a62761d0dbb477bb5f0ea2a7f78618283a3ae8aea0e5500"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
rec=json.loads('\n'.join(raw(3786)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('execution turn',rec['turns'],['01a2c006-c00f-7363-832e-8813747cb532'])
ck('collector pre post',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
ck('oldest page',rec['pages'][-1]['more'],None)
print('SOURCE',rec['source'],'turns',rec['turns'],'pages',len(rec['pages']))
items=[it for page in rec['pages'][::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('nonduplicate event ids',len(set(it['id'] for it in items)),len(items))
cmds=edits=0;changes=[]
bad=[];other=[];outside=[];opened=set()
rx=r'(?i)(?<![\w.-])(?:rm|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
authorized=json.loads('\n'.join(raw(3780)))['cmd']
starts=[]
software=[]
read_only="Get-Content -LiteralPath 'cl131_post_seed2_tools/phase_b/ssh_log.py' -Raw -Encoding UTF8"
for i,it in enumerate(items,1):
    if it['type']=='commandExecution':
        cmds+=1
        cmd=it['command'].split(' -Command ',1)[-1]
        matches=re.findall(rx,cmd)
        simple=cmd.strip(chr(34)+chr(39))
        if simple==read_only:software.append(i)
        elif matches:bad.append((i,matches))
        if "receive_nd_v2.py" in simple and re.search(r'\bpython\b',simple):
            starts.append(simple)
            print('authorized receiver invocation',i,simple)
        if it['exitCode']!=0 or it['status']!='completed':other.append((re.findall(r'python -I?B -X utf8 ([a-z_]+\.py)',cmd),it['status'],it['exitCode']))
        if "Out-File" in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):outside.append(i)
        hits=re.findall(r"[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b",cmd)
        opened.update(Path(x).name for x in hits)
        print('command',i,it['id'],it['exitCode'],sorted(set(hits)),matches)
    else:
        for ch in it['changes']:
            path=Path(ch['path'])
            kind=ch['kind']['type']
            opened.add(path.name)
            if kind!='add':changes.append((kind,path.name,ch['kind'].get('move_path')))
            if not path.is_relative_to(D) or kind!='add' or it['status']!='completed':outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('no draft edits',changes,[])
ck('authorized invocation count and bytes',starts,[authorized])
ck('wrapper software read only',len(software),1)
ck('other destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))




skills={l.split()[0]:l.split()[1] for l in raw(27) if l.strip()}
print('unmatched tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8, runtime internals and nested processes, events after capture, other sessions')
lines=raw(3783)
logranges={a:b for l in lines for a,b in re.findall(r'^range (\S+) (\S+) bytes \d+$',l)}
ck('same order four local records',all(x in logranges for x in ('request.txt','stdout.txt','stderr.txt','meta.json')),True)
out=['id\trole\tsource\tpath\tsha256_or_reference']
def add(key,role,origin,p,h):
    out.append('\t'.join([key,role,origin,p,h]))
for key,(p,h) in ref.items():
    i=int(key)
    if i in (3295,3296,3479,3749,3774,3776,3778,3782,3790,5424,5437,5439,5449):role='工具'
    elif i in (3781,5252,5315,5320,5254):role='背景'
    elif i in (13,27,1800,3772,3773,3775,3777,3800,5100,5114,5160,5161,5262,5263,5445,5450):role='前提 N1'
    elif i in (3779,3780,3783,3784,3785):role='前提 N3'
    elif i==3786:role='前提 N4'
    elif i in (3895,5410,5411,5413,5414):role='前提 N2 N3'
    else:role='前提 N2'
    origin='event' if Path(p).name in opened else 'bound/internal or audit tool'
    if i in (3784,3785):origin='receiver 1-1'
    if i==3781:origin='unrun directory draft'
    add(key,role,origin,p,h)
for name in ('research-core','research-analysis'):
    add('07','前提 N1','event','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',skills[name])
folder=Path(ref['3895'][0]).parent/'ssh_log'
for name in ('request.txt','stdout.txt','stderr.txt','meta.json'):
    add('12808','前提 N3','2026-12-29 12:21:51 to 12:23:53 +08:00 lines '+logranges[name],str(folder/'12808_10.4.42.241'/name),'C3783')
add('12808','背景','wrapper appends one line only, global line unknown, index not read',str(folder/'index.jsonl'),'C3895')
for no,name in [(19,'28G receipt inputs only'),(20,'seed 1 meta'),(21,'seed 1 actions'),(22,'seed 2 meta'),(23,'seed 2 actions'),(24,'seed 3 meta'),(25,'seed 3 actions'),(28,'domain summary'),(29,'domain receipt')]:
    add('12808','前提 N3','delegated worker only, no export',name,'C3772 C5410 C5413')
for p,role in [(Path(__file__),'工具'),(R/'audit_nd01.txt','前提 N4'),(R/'premises_nd01.tsv','前提 N4'),
               (R/'HANDOFF_ND01.md','背景 交付'),(R/'CLAIMS_HANDOFF_ND01.txt','工具'),(R/'gate_end_nd01.txt','工具')]:
    add('tail',role,'after capture, administrative only',str(p.relative_to(T)),'see receipt')
p=R/'premises_nd01.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
