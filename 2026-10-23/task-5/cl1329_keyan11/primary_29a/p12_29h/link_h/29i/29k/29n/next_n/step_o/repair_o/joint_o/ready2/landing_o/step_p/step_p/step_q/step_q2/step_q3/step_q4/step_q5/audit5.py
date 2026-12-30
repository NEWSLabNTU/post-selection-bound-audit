from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[19]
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
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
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
 "5174": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/gate_q4.py",
  "7242b0cac6f1670ef1cb8acd85339c216b70bfcaa06447ca1eea1860314926e1"
 ],
 "5175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/verify_q4.py",
  "08f6147f1b39ecc121456d2e7296befa9e0bcde054c05390e697d9dcc6d3b143"
 ],
 "5181": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/audit4.py",
  "7a54f2ce173af08bbfa6882847d7822586252de33c1467d647de911339f0c5af"
 ],
 "5184": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/HANDOFF_Q4.md",
  "c9d22143b72f302f81621681873ec95c55d5d160ed2594c2b3b6d94539a9eb17"
 ],
 "5185": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_Q4.txt",
  "dbcef21392bfba60a21c6ce26cda88b56ba4218ba0a072ee02d89a3851ce1b8f"
 ],
 "5187": [
  "cl_mainline_coord_resume_20261226/takeover/P12_CALL_FIX_29Q5.md",
  "6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce"
 ],
 "5188": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CALL_FIX_29Q5.txt",
  "3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29"
 ],
 "5189": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/zero_q5.py",
  "6f7ad72917df8b7712db6b636d5fb05a7f7929754cdeb05091a3c37b3db9e054"
 ],
 "5190": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/records/zero_q5.txt",
  "e9bb0c8f891d6e2ea92241f280021e09d5c5efda4ba549e32fd70b6df603cc92"
 ],
 "5191": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/diagnose_q5.py",
  "fc68bde82ff7f147770945ec0efd68c36e2bfeb84c9684efbb12f37f657850f8"
 ],
 "5192": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/diagnose_q5.txt",
  "df05ccac39aa97ad6eea6597f9b0c4fb638aaee64fa67d8059cca984b32416ef"
 ],
 "5193": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/runtime_q5.py",
  "e73d881bc496972eb9b599cde2dbfdb15ca05e46a0cb7c4c734d714f6e412738"
 ],
 "5194": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/runtime_q5.txt",
  "a0a0189a1ecd6dea5cda33c0a44816cf86e4aaa9956da64de24ea96cb5791348"
 ],
 "5195": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/version_q5.py",
  "170ca132399fa17070470474769980d69d6881f8ba8e01cf3873c82685a0fc16"
 ],
 "5196": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/version_q5.txt",
  "4833d2793bb99a67bba2b79cfa7ff323481d0d6e3285213c05554b5bb6a2866b"
 ],
 "5197": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/shape_q5.py",
  "4e9e8bc2d99ca876dfef138d4b5d45cdc8c5560e521c30bb02116afa87d88056"
 ],
 "5198": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/shape_q5.txt",
  "b26b9eb6ab83daee2511285c71d0aa353b8104c69b2dbb64b13c82cb270711e5"
 ],
 "5199": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "5200": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CHANGE_Q5.txt",
  "699b30d81606fd80a859fd6fc9bf395fba32b645a4dfae78d9da5ce568833e2b"
 ],
 "5201": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/gate_q5.py",
  "03377065e97d1b3f21732a9e99849d1736b944f5a46c45879f342b83d2de821a"
 ],
 "5202": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/diff_q5.py",
  "06fdf67c3ed6c1823dd9d8ef5f09a9c1b0227aee64298cc1388901165c67fdaa"
 ],
 "5203": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/diff_q5.txt",
  "3c410501388e15238b4f0f56c4ee147b95a4e5166f6b6baf1f921c4cfde25aa5"
 ],
 "5204": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/issue_q5.diff",
  "c2a890563a1804e74dc4722b4acaf6750d672d2a95b597d4a46f4cc06c96d33e"
 ],
 "5205": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CALL_Q5.txt",
  "f6761839481eb9f4d87e71c12351f95b33791f9a15c6db47b7c2226eaf033b06"
 ],
 "5206": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/verify_q5.py",
  "f5f6a1fc16ee9851705e62530a730e90a8d1ab86e68b5a567d61daad13ec4ccc"
 ],
 "5207": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/PLAN_Q5.md",
  "855660a64222a793667b994fdc2ec7c61606f6738be0fd2610421a504b643608"
 ],
 "5208": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/CLAIMS_PLAN_Q5.txt",
  "1d511c3ba6c24ffe39bf7e5b7bf6ac4f8b350b0d86b0840651676eb37b1902af"
 ],
 "5209": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/gate_plan_q5.txt",
  "c5027b47adbdd773d633e6338a06bc37248fae9e319b31497e84a9ad79d85f2e"
 ],
 "5210": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/verify_q5.txt",
  "d8e21dfff274e7f0620cc277cfe61cfc1e6b4a51fb3d02519e275467889748a5"
 ],
 "5211": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/records/session5.json",
  "d5e2d467ac22022c4d54051a4b2f31fd8c2312ec99b2ccdbd08164df42cdfa99"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ],
 "7596": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.txt",
  "f5ec4a4660136c58e7a7f23ee513488fca85bbaf80b6274f6818baeb556323ef"
 ],
 "7619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "7628": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q_test.py",
  "91e7e44fff26dcfe6c3dfff6580e93cb6f92d7ec084459e02d7becf95a655ecf"
 ],
 "7670": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/HANDOFF_Q4.md",
  "c9d22143b72f302f81621681873ec95c55d5d160ed2594c2b3b6d94539a9eb17"
 ],
 "7671": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CLAIMS_HANDOFF_Q4.txt",
  "dbcef21392bfba60a21c6ce26cda88b56ba4218ba0a072ee02d89a3851ce1b8f"
 ],
 "7672": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/CALL_Q4.txt",
  "16545d1d1fba43d4a5818198f614fcd3534029bf300f60a47bcb35275e490d5b"
 ],
 "7673": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/issue_q4.py",
  "6b23774ce231c5e56b7938df918b4a5075b3dc145a120a1d7b80401d4a2b77d7"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,re
rec=json.loads('\n'.join(raw(5211)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c257-3112-7950-bf90-d5a427029e48'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in items)),len(items))
print('source',rec['source'],'pages',len(p),'scope 1 to',len(items))
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(items,1):
    if it['type']=='fileChange':
        for change in it['changes']:
            edits+=1
            name=Path(change['path'])
            kind=change['kind']['type']
            if kind!='add' or it['status']!='completed' or not any(name==T/path for path,_ in ref.values()):other.append((i,kind))
            print('patch',i,it['id'],kind,it['status'],name.relative_to(T))
            opened.add(name.name)
        continue
    cmds+=1
    cmd=it['command'].split(' -Command ',1)[-1]
    matches=re.findall(rx,cmd)
    if matches:bad.append((i,matches))
    if it['exitCode']!=0 or it['status']!='completed':rc.append([i,it['exitCode']])
    if 'Out-File' in cmd and ('-NoClobber' not in cmd or 'records/' not in cmd):other.append((i,'output'))
    hits=sorted(set(re.findall(r'[\w./-]+\.(?:txt|py|md|js|json|sh|tsv|diff)\b',cmd)))
    opened.update(Path(z).name for z in hits)
    print('cmd',i,it['id'],it['exitCode'],hits,matches)
print('scanner totals',cmds,'commands',edits,'additions','expected local only')
print('nonzero indices',rc)
ck('nonzero',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))
ck('session events',len(items),46)
ck('first action','zero_q5.py' in items[0]['command'],True)
ck('last action','pages_j.js' in items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,5174,5181,5189,5191,5193,5195,5197,5201,5202):role='工具'
    elif i in (7012,7013,5184,5185,5187,5188,5190,7670,7671):role='前提 R1'
    elif i in (5192,5198,5175,7673,5199,5200,5203,5204):role='前提 R2'
    elif i in (5205,7672):role='前提 R3'
    elif i in (5211,):role='前提 R5'
    elif i in (5194,7596):role='背景'
    else:role='前提 R4'
    put(k,role,'command or patch' if Path(path).name in opened else 'bound source, output, template or retained excerpt',path,h)
for line in raw(7013):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release C7013 and zero C5190','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
notes={}
for i,j in ((5190,5189),(5192,5191),(5194,5193),(5196,5195),(5198,5197),(5203,5202),(5209,5201),(5210,5206)):
    data=raw(i)
    ck('finished '+str(i),data[-2:],['after observed '+ref[str(j)][1]+' expected '+ref[str(j)][1],'exit observed 0 expected 0'])
    ck('original PASS '+str(i),'RESULT: PASS' in data,True)
    if i in (5198,5210):
        for line in data:
            if line.startswith(('ordinary or bound dependency ','bound dependency ')):
                notes.setdefault(line.split('dependency ',1)[1],[]).append('C'+str(i))
ck('negative cases',sum(l.startswith('refuse ') and l.endswith('observed q4-binding expected q4-binding') for l in data),30)
ck('sections',[l[:3] for l in data if re.match(r'^Q5\d ',l)],['Q51','Q52','Q53'])
pair(T/ref['5207'][0],ref['5207'][1],ref['5208'][1])
for name,refs in notes.items():
    role='工具' if name.endswith('.pyc') else ('前提 R2 R4' if 'C5198' in refs else '前提 R4')
    origin='module loader candidate' if name.endswith('.pyc') else 'local open event'
    if 'ssh_log' in name:origin='prior administrative input only, supplier whole-file pin L1-EOF or empty'
    put('bound',role,origin,name,','.join(refs))
put('directory','工具','New-Item',R.relative_to(T),'new records only')
put('python','工具','C5192 C5194',r'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe','local writing and document review')
put('launcher','工具','C5194',r'C:\Windows\py.EXE','-0p')
put('python','工具','C5196',next(l[12:] for l in raw(5196) if l.startswith('interpreter ')),'load_workspace_dependencies, isolated -IB')
print('file-level dependencies',len(notes))
print('Scope: Codex current turn from zero_q5 through collector retrieval. Source C3479, scanner derived from C5181. No remote command, new SSH ranges, station observation or expected missing local file. The pinned program itself reads previously bound local administrative files; no separate log retrieval.')
print('Manual supplement: V8 retained templates, output excerpts, hashes and Add File edits. C5201 calls C3295 and C3296 with cited material and adjacent receipts. C5198 and C5210 record local open events including loader attempts; these do not assert cache existence. Interpreter internals are not delivery premises. Desk clock and allocator echo are synthetic; no debit, install or parent run. Duplicate Q4 administrative IDs designate the same two files.')
print('Tail after capture: collector post-hash, snapshot, audit, premises, delivery and document receipt, listed below.')
for name,kind in [('audit5.py','工具'),('records/audit5.txt','前提 R5'),('records/premises5.tsv','前提 R5'),('HANDOFF_Q5.md','背景'),('CLAIMS_HANDOFF_Q5.txt','工具'),('records/gate_handoff_q5.txt','工具')]:
    put('tail',kind,'manual local tail after session snapshot',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises5.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
