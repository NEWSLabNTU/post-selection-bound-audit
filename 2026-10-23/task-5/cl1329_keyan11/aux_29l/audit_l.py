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
rec=json.loads('\n'.join(raw(3721)))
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
        if it['exitCode']!=0 or it['status']!='completed':other.append((re.findall(r'python -B -X utf8 ([a-z_]+\.py)',cmd),it['status'],it['exitCode']))
        if "Out-File" in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):outside.append(i)
        hits=re.findall(r"[\w./-]+\.(?:txt|py|md|js|json)\b",cmd)
        opened.update(Path(x).name for x in hits)
        print('command',i,it['id'],it['exitCode'],sorted(set(hits)),matches)
    else:
        for ch in it['changes']:
            path=Path(ch['path'])
            kind=ch['kind']['type']
            opened.add(path.name)
            if kind!='add':changes.append((kind,path.name,ch['kind'].get('move_path')))
            if not (path.is_relative_to(D) or path==D.parent/'aux_nd_28k'/'zero_aux_29l.py' ) or kind not in ('add','update'):outside.append(i)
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
    if i in (3295,3296,3479,3702,3704,3706,3713,3714):role='工具'
    elif i in (3202,3519,5112,5122):role='背景'
    elif i in (3700,3701,3703,3705,3707,3800,5100,5114,3715,3716,3717):role='前提 L1'
    elif i in (3718,3719,3720):role='前提 L3'
    elif i==3721:role='前提 L4'
    else:role='前提 L2 L3 原程序与接入'
    origin='event' if Path(p).name in opened else 'bound/internal'
    out.append('\t'.join([key,role,origin,p,h]))
for p,role in [(Path(__file__),'工具'),(R/'audit_l.txt','前提 L4'),(R/'premises_l.tsv','前提 L4'),
               (D/'HANDOFF_AUX_29L.md','交付'),(D/'CLAIMS_HANDOFF_AUX_29L.txt','工具'),(R/'gate_end_l.txt','工具')]:
    out.append('\t'.join(['tail',role,'after capture, administrative only',str(p.relative_to(T)),'see receipt']))
p=R/'premises_l.tsv'
with p.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
