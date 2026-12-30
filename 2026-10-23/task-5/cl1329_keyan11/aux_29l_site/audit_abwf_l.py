from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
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
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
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
 "3709": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "3711": [
  "cl1329_keyan11/aux_29l/request_ab29l.py",
  "194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597"
 ],
 "3712": [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 "3719": [
  "cl1329_keyan11/aux_29l/records/verify_ab_l.txt",
  "fd38b30f44a969a5bfa44c7f7f68c7e5945c907905197cff45f9048b16fad0f7"
 ],
 "3720": [
  "cl1329_keyan11/aux_29l/records/verify_wf_l.txt",
  "b06fc96071cb306a67820cefb78438ab0b70eb0021200488ded0a3947f282047"
 ],
 "3725": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "3726": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "3749": [
  "cl1329_keyan11/aux_29l_site/gate_site.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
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
 "3791": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "3792": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
 ],
 "3793": [
  "cl1329_keyan11/aux_29l_site/records/gate_end_nd01.txt",
  "154e5bbbb0cd7aff04861d26ad58273e5e55b701bab9c9de0e8c1b5794c2bacb"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "3900": [
  "cl1329_keyan11/aux_29l_site/zero_abwf_l.py",
  "f4f3a80862fff7c728b09d7066d128adbc55d7d3ea905d7499041095a8af7ade"
 ],
 "3901": [
  "cl1329_keyan11/aux_29l_site/records/zero_abwf_l.txt",
  "53715beabf2e9bedf1f396077fbe816dc5ddcb36016a3c4bc7e1b8f4d47f2ae6"
 ],
 "3902": [
  "cl1329_keyan11/aux_29l_site/credentials_l.py",
  "72f078decbf6cf6369a880b27475b8e1ea37717369a8be5e22251daf70dba7c5"
 ],
 "3903": [
  "cl1329_keyan11/aux_29l_site/records/credentials_l.txt",
  "355f4a9f08792d7f69b86e29cad4bc095c3774697168c37a7d3bb3e7851cf818"
 ],
 "3904": [
  "cl1329_keyan11/aux_29l_site/bind_abwf_l.py",
  "ae370bc55c267a6de277f73e2d237b0273152fd7230a96ef8b479ca6e1ed4950"
 ],
 "3905": [
  "cl1329_keyan11/aux_29l_site/verify_abwf_l.py",
  "799492d77e19f7ae3ef0e6d0a55134025610d13c47194042482357007759745b"
 ],
 "3906": [
  "cl1329_keyan11/aux_29l_site/PLAN_ABWF_PC.md",
  "232da984b992628cd2211ad64dfde16eab2543f53756649cf0c8e2c1196fca4a"
 ],
 "3907": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ABWF_PC.txt",
  "8c82a7a3390ca41d7b93fa3d5cfbad8e598ec70996a5de314779c48c0e40e8d8"
 ],
 "3908": [
  "cl1329_keyan11/aux_29l_site/records/gate_plan_abwf.txt",
  "a999d66f12f3e1d1f8cf6877bbf62bbf01e63e49406cc7097aa53178d7e1eaa4"
 ],
 "3909": [
  "cl1329_keyan11/aux_29l_site/records/verify_abwf_l.txt",
  "2dfb2d4a04136becb91361bcbf7680e6b4dbd51f6fde6367e643584537fefe52"
 ],
 "3910": [
  "cl1329_keyan11/aux_29l_site/raw_abwf_leaf.py",
  "620f0a9ed34ce5160a510ff9378f66554cd7b4ea4a1d73d62edaee10db02d887"
 ],
 "3911": [
  "cl1329_keyan11/aux_29l_site/records/raw_abwf_leaf.txt",
  "72ec3b429ad74deed45100845568209239da15fd1e508db9f4a4437a8a8da75e"
 ],
 "3912": [
  "cl1329_keyan11/aux_29l_site/leaf/WHY_LEAF.md",
  "aec1a04469d515840cefdfc588cc9b57398eae49261f3dd7623af7a09abf870b"
 ],
 "3913": [
  "cl1329_keyan11/aux_29l_site/make_leaf_l.py",
  "d377152b1cb38f6d6d88b7629f297113658203eb9afc9f37f516c8cee6667cb0"
 ],
 "3914": [
  "cl1329_keyan11/aux_29l_site/records/make_leaf_l.txt",
  "01564bcfab1e9b48fd53b37217f1c6db15694a71295ee77899362a4c7e995a87"
 ],
 "3915": [
  "cl1329_keyan11/aux_29l_site/leaf/verify_leaf_l.py",
  "d3f4cddbed74c2e00ede0244fe298e467cc1a3ab87092d4435f6ab49a66a43df"
 ],
 "3916": [
  "cl1329_keyan11/aux_29l_site/records/leaf/parser.diff",
  "cc3470b24c592334cd1bc4051c70cc2c80838c1df4c64515f66664aa82dfd92f"
 ],
 "3917": [
  "cl1329_keyan11/aux_29l_site/records/leaf/verify_leaf_l.txt",
  "5b20805632e2621bf02df242e459c99a36500187f3d580369a69dc50703baf43"
 ],
 "3918": [
  "cl1329_keyan11/aux_29l_site/records/session_abwf_l.json",
  "379b4a61ca10f360b1d33d2670a4bc9a9fba7909bd073005b3bfbc28893e2bde"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5160": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5411": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "5414": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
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
 "5435": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_DELTA.md",
  "2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255"
 ],
 "5436": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_DELTA.txt",
  "348e90de953a9ba9f5041d5074bf1b65160efa346ac60109eaa59690b9e1bb39"
 ],
 "5438": [
  "cl1329_keyan11/aux_29l_site/records/verify_v2.txt",
  "3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f"
 ],
 "5446": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_ND_SITE_V2.md",
  "5a61fa48b463b0b36b7fdd9b2759171f98c031559ebde120681dd8c0c12576c8"
 ],
 "5447": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_ND_SITE_V2.txt",
  "39c1910da1ffec76a143478a98e6496569b4d8fb7d6129a4b05a4637b2f670f7"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
rec=json.loads('\n'.join(raw(3918)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('revision turn',rec['turns'],['01a2c00d-ce27-7992-aacd-c9efc5624fcd'])
ck('collector pre post',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
ck('oldest page',rec['pages'][-1]['more'],None)
print('SOURCE',rec['source'],'turns',rec['turns'],'pages',len(rec['pages']))
items=[it for page in rec['pages'][::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('nonduplicate event ids',len(set(it['id'] for it in items)),len(items))
cmds=edits=0;changes=[]
bad=[];other=[];outside=[];opened=set()
rx=r'(?i)(?<![\w.-])(?:rm|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'

for i,it in enumerate(items,1):
    if it['type']=='commandExecution':
        cmds+=1
        cmd=it['command'].split(' -Command ',1)[-1]
        matches=re.findall(rx,cmd)
        if matches:bad.append((i,matches))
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
            if not path.is_relative_to(D) or kind!='add':outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete, recorded E leaf only',other,[(['verify_abwf_l.py'],'failed',1)])
ck('no draft edits',changes,[])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))



print('unmatched tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}))
print('not covered: V8, runtime internals and nested processes, events after capture, other sessions')
out=['id\trole\tsource\tpath\tsha256']
for key,(p,h) in ref.items():
    i=int(key)
    if i in (3295,3296,3479,3749,3900,3902,3910,3913):role='工具'
    elif i in (3783,3784,3785,3791,3792,3793,27,1800,3800,5114,5160,5161,3901,3903):role='前提 P1'
    elif i in (3904,5414,3895):role='前提 P2 P3'
    elif i in (3709,3711,3712,3725,3726,5411,5446,5447):role='前提 P2'
    elif 3905<=i<=3917:role='前提 P3'
    elif i==3918:role='前提 P4'
    else:role='背景'
    origin='event' if Path(p).name in opened else 'prior authorized reference or tool I/O'
    out.append('\t'.join([key,role,origin,p,h]))
for line in raw(27):
    if not line:continue
    name,h=line.split()
    if name in ('research-core','research-analysis'):
        out.append('\t'.join(['07','前提 P1','verified in zero','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h]))
for p,role in [(Path(__file__),'工具'),(R/'audit_abwf_l.txt','前提 P4'),(R/'premises_abwf_l.tsv','前提 P4'),
               (D/'HANDOFF_ABWF_PC.md','背景'),(D/'CLAIMS_HANDOFF_ABWF_PC.txt','工具'),(R/'gate_end_abwf.txt','工具')]:
    out.append('\t'.join(['tail',role,'after capture, PC only',str(p.relative_to(T)),'see receipt']))
p=R/'premises_abwf_l.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
