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
 "1641": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 "1714": [
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 "1939": [
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 "3202": [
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
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3700": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "3701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "3702": [
  "cl1329_keyan11/aux_nd_28k/zero_aux_29l.py",
  "2a1e9938d33b11ece31ae39f41abe377fc742c8d1e3280aa96a114d3168e57f8"
 ],
 "3703": [
  "cl1329_keyan11/aux_nd_28k/records/zero_aux_29l.txt",
  "d670d2753dad82d832aadc2555db2b64df4a3a53d3893d7af921d7978d514f2d"
 ],
 "3704": [
  "cl1329_keyan11/aux_29l/basis_l.py",
  "bc366cffa45bd8d7547cf8ca08a05a4a0429de0f43beb46659c30eb52e98158b"
 ],
 "3705": [
  "cl1329_keyan11/aux_29l/records/basis_l.txt",
  "aa2e1ff7cb0fa1d746acad77262fc79976d3adeedc554d7bdc1481d8be84dc0b"
 ],
 "3706": [
  "cl1329_keyan11/aux_29l/deps_l.py",
  "0eec4f79d333b54af7747047ea1f3db40d67b8181708a36af0bc7d80bdb8c688"
 ],
 "3707": [
  "cl1329_keyan11/aux_29l/records/deps_l.txt",
  "25aecbcc2be2e004920d2903f468aaebb4a8c3b00170cda0199f984be22b747a"
 ],
 "3708": [
  "cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio/adapter29l.py",
  "8c68e126edbcc8b00b3f0154b284409c3826c0f751add9de5c60c611ba4eab3a"
 ],
 "3709": [
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 "3710": [
  "cl1329_keyan11/aux_29l/request_nd29l.py",
  "5c5593129b7b9fae4065afed89ca83c469b807e61b261de5d90da07e4581cbb3"
 ],
 "3711": [
  "cl1329_keyan11/aux_29l/request_ab29l.py",
  "194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597"
 ],
 "3712": [
  "cl1329_keyan11/aux_29l/request_wf29l.py",
  "1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce"
 ],
 "3713": [
  "cl1329_keyan11/aux_29l/gate_l.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "3714": [
  "cl1329_keyan11/aux_29l/verify_l.py",
  "1bc05c4d464446aee90fc98dbd2021ea2f45cddf63e8c856736fa83b72d4a19c"
 ],
 "3715": [
  "cl1329_keyan11/aux_29l/PLAN_29L.md",
  "167526707c60e6884d3eec049443aaf25773cac4a8ea5ce1f2ec23522d2a784e"
 ],
 "3716": [
  "cl1329_keyan11/aux_29l/CLAIMS_PLAN_29L.txt",
  "7e686345df8dda8937a12325c29e65d0874ddccacb5a01372cd907842a784d69"
 ],
 "3717": [
  "cl1329_keyan11/aux_29l/records/gate_plan_l.txt",
  "611ae0c02486b267c796745afb25a91c2011bfe3508841f0a5d2d170fa49b629"
 ],
 "3718": [
  "cl1329_keyan11/aux_29l/records/verify_nd_l.txt",
  "6f5f02fa6a5f25794720ee919201d16f70d1af78ec01e84ddd3f1e6c14663cd2"
 ],
 "3719": [
  "cl1329_keyan11/aux_29l/records/verify_ab_l.txt",
  "fd38b30f44a969a5bfa44c7f7f68c7e5945c907905197cff45f9048b16fad0f7"
 ],
 "3720": [
  "cl1329_keyan11/aux_29l/records/verify_wf_l.txt",
  "b06fc96071cb306a67820cefb78438ab0b70eb0021200488ded0a3947f282047"
 ],
 "3721": [
  "cl1329_keyan11/aux_29l/records/session_l.json",
  "b9558aa123ee254b061aca833df65872b51e645defbf99159e18c85f1c251de2"
 ],
 "3722": [
  "cl1329_keyan11/aux_29l/audit_l.py",
  "0ecdd414f42f3ff83b6fb552da66da40daf0ae114aeb5270dc260f480b76dd5b"
 ],
 "3723": [
  "cl1329_keyan11/aux_29l/records/audit_l.txt",
  "196a7672a5818d7850e1dc6e30e6fab801eb1ed7d02e32da6b1a9b92fc35461f"
 ],
 "3724": [
  "cl1329_keyan11/aux_29l/records/premises_l.tsv",
  "578d96a9b7041df411c41497bb7af02f0859e09b83b536ae884c06b062c3e46e"
 ],
 "3725": [
  "cl1329_keyan11/aux_29l/HANDOFF_AUX_29L.md",
  "c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd"
 ],
 "3726": [
  "cl1329_keyan11/aux_29l/CLAIMS_HANDOFF_AUX_29L.txt",
  "701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0"
 ],
 "3727": [
  "cl1329_keyan11/aux_29l/records/gate_end_l.txt",
  "e4ee404fbc32498ace0064dc35cf3eec2c168f630f0cdba4965c07b2e8653e85"
 ],
 "3728": [
  "cl1329_keyan11/aux_29l_site/basis_site.py",
  "85d7d61a38f3f5d1224b0544002cf8ae82c656edea655f334143a1a59ac30d76"
 ],
 "3729": [
  "cl1329_keyan11/aux_29l_site/records/basis_site.txt",
  "f06385aefb8e6e6abb9ad3db080903902a1c22ed7a00910bb54304b757c61193"
 ],
 "3730": [
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ],
 "3731": [
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 "3732": [
  "cl1329_keyan11/four_tables_28g/pack_g_r2.py",
  "df52972dad9c5ca137992b4b9c5208797e799c66acd54e48736fbfeb071139c4"
 ],
 "3733": [
  "cl1329_keyan11/four_tables_28g/receive_g_resume.py",
  "4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01"
 ],
 "3734": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/ndp29l.py",
  "a3f8cb3b2a90dff9c7759de52388689495bfa5e2c39d781893c3fded33771c64"
 ],
 "3735": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/HANDOFF_NDP_29L.md",
  "dd69362835b334bdc7ca87dd97e35744130fefd5618a8056863bea70cff33a82"
 ],
 "3736": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/aux_29l/CLAIMS_HANDOFF_NDP_29L.txt",
  "ae9cda52f218001594aa811db9fe95b3d883b9009e694646fc83e63d1548d380"
 ],
 "3737": [
  "cl1329_keyan11/aux_29l_site/pre_site.py",
  "c2636df066e369c3f7413305d1938421672359a3a31c8f67c7de64908b125845"
 ],
 "3738": [
  "cl1329_keyan11/aux_29l_site/records/pre_site.txt",
  "f6ef50aff5fe88bb228728076144742738ebf9130c1729a994b941785184551d"
 ],
 "3739": [
  "cl1329_keyan11/aux_29l_site/site_nd.py",
  "cdea23a3874f09a256c5a354699335b8494ac876f2476198db22b5a704b5435a"
 ],
 "3740": [
  "cl1329_keyan11/aux_29l_site/assemble_nd.py",
  "094f162c5e87028748dcd156464d7a11e03c0ef6cb16216bb17fb53c8f0359c2"
 ],
 "3741": [
  "cl1329_keyan11/aux_29l_site/records/assemble_nd.txt",
  "95ba2953c98950e07e7c51f214b7c6ccef259bb2c7440343d247e3cc3a5f2c15"
 ],
 "3742": [
  "cl1329_keyan11/aux_29l_site/old_draw.py",
  "019c2de0b15346aac955d8850ade533d8d8c44fb93b6f2c3577f4485adca927f"
 ],
 "3743": [
  "cl1329_keyan11/aux_29l_site/request_nd_site.sh",
  "1099eeb2a46ed19b51f4a2be69f2c73707a52a352c5ca33bc078c3c836c4ba1c"
 ],
 "3744": [
  "cl1329_keyan11/aux_29l_site/receive_nd_site.py",
  "b857cb61fb982e614cae51d8aa713b09c784362484fa5251f667116538c2d193"
 ],
 "3745": [
  "cl1329_keyan11/aux_29l_site/pack_nd_site.py",
  "3cf7c783e83b9c7ee853a05c49f35d74c40176b298038651ffa2053298aaccca"
 ],
 "3746": [
  "cl1329_keyan11/aux_29l_site/verify_site.py",
  "76755b4f207a61aa6a02ea401d08413886eaa1f6f21fc45002e1e9dacaf1cbb1"
 ],
 "3747": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_SITE.md",
  "6b17ef29836dfd80af5e6a75dfb1e460aaf3f8e08ab3af2535f36c22a467522f"
 ],
 "3748": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_SITE.txt",
  "a5483ffd3bff38fa26c35fbbb02f95ec580b0979592c7c69a5fca694f69c3217"
 ],
 "3749": [
  "cl1329_keyan11/aux_29l_site/gate_site.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "3750": [
  "cl1329_keyan11/aux_29l_site/records/gate_plan_site.txt",
  "d94b5198c0ac783fb6ccadb90503d7eb4777a9a72dbdaf75e1ab42de1c68574a"
 ],
 "3751": [
  "cl1329_keyan11/aux_29l_site/records/verify_site.txt",
  "95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3"
 ],
 "3752": [
  "cl1329_keyan11/aux_29l_site/cold_nd.py",
  "33775fc00a1c214593f967b88ef1cc1e4045689e26284dd2217607b3d63613f8"
 ],
 "3753": [
  "cl1329_keyan11/aux_29l_site/records/cold_nd.txt",
  "3d42b6e0f5106224d59d622dd4d86f759f984879e13614834f6cf6477a39a91d"
 ],
 "3754": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "3755": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "3756": [
  "cl1329_keyan11/aux_29l_site/assemble_nd_v2.py",
  "43bea12df03504daa2a61ec5c6be99225590a59e7431a45be352c17517c80351"
 ],
 "3757": [
  "cl1329_keyan11/aux_29l_site/records/assemble_v2.txt",
  "b19923803879af439e8908d11d98b11bc89dda1cb329569d2c71544437040e64"
 ],
 "3758": [
  "cl1329_keyan11/aux_29l_site/records/site_v2.diff",
  "5231e575de8ea55e17380ba196645db42bdf8986b4755111a98de2755b610f9b"
 ],
 "3759": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 "3760": [
  "cl1329_keyan11/aux_29l_site/receive_nd_v2.py",
  "e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66"
 ],
 "3761": [
  "cl1329_keyan11/aux_29l_site/verify_site_v2.py",
  "f0960abebabd6c25854a79be3c90c107413ae9616bd6a4f30e65ffd542208035"
 ],
 "3762": [
  "cl1329_keyan11/aux_29l_site/PLAN_ND_DELTA.md",
  "2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255"
 ],
 "3763": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_PLAN_ND_DELTA.txt",
  "348e90de953a9ba9f5041d5074bf1b65160efa346ac60109eaa59690b9e1bb39"
 ],
 "3764": [
  "cl1329_keyan11/aux_29l_site/records/gate_delta.txt",
  "c66a297b603213fa52b219464ebc334f99507d8cf996e3d73eab360d166e4eec"
 ],
 "3765": [
  "cl1329_keyan11/aux_29l_site/records/verify_v2.txt",
  "3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f"
 ],
 "3766": [
  "cl1329_keyan11/aux_29l_site/records/session_site.json",
  "e8589dff9c521f8ba174b5d765632b9754229dca12fede8900bd8fea61f4f8c1"
 ],
 "3800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "5100": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md",
  "017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0"
 ],
 "5112": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 "5114": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json",
  "6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df"
 ],
 "5117": [
  "cl1329_keyan11/aux_nd_28k_pass/HANDOFF_ONE_PASS_K.md",
  "174de5cf03d9abcbec5c83a5b077b5554be10ee0222b1678413ad44925d6f483"
 ],
 "5119": [
  "cl1329_keyan11/aux_nd_28k/HANDOFF_AUX_K.md",
  "bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec"
 ],
 "5121": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py",
  "35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a"
 ],
 "5122": [
  "cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/records/synthetic29.txt",
  "3581e30f6f44fb8863fbddc95973194844fb4e06d9640c41221d9b4b1934f6ed"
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
 "5126": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "5127": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
rec=json.loads('\n'.join(raw(3766)))
ck('Codex own thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('revision turn',rec['turns'],['01a2bff0-9a16-77f2-b0cf-64cec7e8dad0'])
ck('collector pre post',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
ck('oldest page',rec['pages'][-1]['more'],None)
print('SOURCE',rec['source'],'turns',rec['turns'],'pages',len(rec['pages']))
items=[it for page in rec['pages'][::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('nonduplicate event ids',len(set(it['id'] for it in items)),len(items))
cmds=edits=0;changes=[]
bad=[];other=[];outside=[];opened=set()
rx=r'(?i)(?<![\w.-])(?:rm|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
base=T/'cl1329_keyan11/primary_29a'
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
            if not (path.is_relative_to(D) or path.is_relative_to(D.parent/'aux_29l') or path==D.parent/'aux_nd_28k'/'zero_aux_29l.py' ) or kind not in ('add','update'):outside.append(i)
            edits+=1
            print('file',i,it['id'],kind,path.relative_to(T))
ck('nonzero or incomplete shell commands',other,[])
ck('no draft edits',changes,[])
ck('destructive or remote matches',bad,[])
ck('other patch or unguarded output',outside,[])
print('events',len(items),'commands',cmds,'additions',edits-len(changes),'draft edits',len(changes))



print('unmatched tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}))
print('not covered: V8, runtime internals and nested processes, events after capture, other sessions')
out=['id\trole\tsource\tpath\tsha256']
for key,(p,h) in ref.items():
    i=int(key)
    if i in (3295,3296,3479,3702,3704,3706,3713,3714,3722,3728,3737,3740,3746,3749,3752,3756,3761):role='工具'
    elif i in (3202,3519,5112,5122,3745) or 3711<=i<=3724 or i==3708:role='背景'
    elif i in (3700,3701,3703,3705,3707,3800,5100,5114,3725,3726,3727,3729,3735,3736,3738):role='前提 S1'
    elif i in (3747,3748,3750,3751,3753,3762,3763,3764,3765):role='前提 S3'
    elif i==3766:role='前提 S4'
    else:role='前提 S2 S3 原程序与接入'
    origin='event' if Path(p).name in opened else 'bound/internal'
    out.append('\t'.join([key,role,origin,p,h]))
for p,role in [(Path(__file__),'工具'),(R/'audit_site.txt','前提 S4'),(R/'premises_site.tsv','前提 S4'),
               (D/'HANDOFF_ND_SITE_V2.md','背景 交付'),(D/'CLAIMS_HANDOFF_ND_SITE_V2.txt','工具'),(R/'gate_end_site.txt','工具')]:
    out.append('\t'.join(['tail',role,'after capture, administrative only',str(p.relative_to(T)),'see receipt']))
p=R/'premises_site.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
