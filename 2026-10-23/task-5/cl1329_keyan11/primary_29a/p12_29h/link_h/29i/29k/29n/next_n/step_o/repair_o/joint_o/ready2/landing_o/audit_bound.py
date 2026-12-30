from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[12]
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
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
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
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "4579": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/check_joint.txt",
  "8902fb0a3a1571bc10cf668df26e36b41597620493b4d55da567e33c6deba50f"
 ],
 "4598": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "4599": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/admin_charge.py",
  "c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047"
 ],
 "4605": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/check_ready.txt",
  "57d4e6c9ac3446b4639766823e8cd844e0605ca7570146ef3a4a0398066ea497"
 ],
 "4612": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/CLAIMS_HANDOFF_READY2.txt",
  "645d4985ca44335db4fcb25643350e55db198e49d3b140bd60f0f2f8ec8f6626"
 ],
 "4614": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "4615": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
  "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
 ],
 "4616": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/zero_bound_o.py",
  "cfff5602f2cbe3f966c1ba5eae01a0000e27d2b2f8fdca0ef7c68c1f8817a26f"
 ],
 "4617": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/zero_bound_o.txt",
  "2c29ad050f8446404154f24d3b36949520c2bba7a6c892b263d2d036fa8d5ff5"
 ],
 "4618": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/basis_bound.py",
  "7bfd09d7c2da9df7e87ac86f819725d92a4225f76a835aa02bf274b89898dfda"
 ],
 "4619": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/records/basis_bound.txt",
  "e7220f6ccce3d9c6d8f167eab42d3c3870250cfee3026afc6b4c941c1258c095"
 ],
 "4620": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/reserve_o.py",
  "d04b4fddff03aaf9127b42379cfff1c5306652e894babef2c782f9c3459fa328"
 ],
 "4621": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/gate_bound.py",
  "32d507d71571ba3ef562b26a19c7ef266784129b67b385abde09a74dcde90c32"
 ],
 "4622": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/check_bound.py",
  "760d077e1c1ba8b1fbf4b4183b2968b39d43496a37e1296949c490a29dfd659f"
 ],
 "4623": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/PLAN_BOUND.md",
  "78454ddd1a5d8eadcc32a3447ff8c36f01c5c75b3cc9733081348eff1174154b"
 ],
 "4624": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/CLAIMS_PLAN_BOUND.txt",
  "e9364d238ca874d5329a6b10ee1c8d5760f0c39aa86872345f7caf35940576ce"
 ],
 "4625": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/records/gate_plan_bound.txt",
  "9e26404764a4e55a9e3ea8796e27d53ba1f1207c13d55a4e9d049bae4e79b75d"
 ],
 "4626": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/records/check_bound.txt",
  "a21ee26ff5484b05b96c96ab77163a4af0b48a4810761ee9f822aae1dfbd5604"
 ],
 "4627": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/ALLOCATION_O.txt",
  "8cec0c203180113e8a1c6424280cebe5e1e97e44cc9f06429ae08965a1398df3"
 ],
 "4628": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/records/session_bound.json",
  "6a7d95d4e9fb6d66d6c3dedc05fd514bc092b22b4e32263cddceaa1fa0245ff7"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "6576": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md",
  "4ab1c7ed5b9ef71bf105f1671d161e000d73976750daf3d46a449b436967730e"
 ],
 "6614": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "6615": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt",
  "5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953"
 ],
 "6677": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/LOAD_AND_CHARGE.txt",
  "35f1bf07dd6d1cbfd602e56b137d3e55d1314d3070322946ef0ac0296e813986"
 ],
 "6688": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/HANDOFF_READY2.md",
  "6043648ac2f9b28a8b279b97b836729cf8b12a2ed64fb9e3097c9b2963da69e1"
 ],
 "6693": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_home_12852.txt",
  "32c6b18b23da24f72c5e68cbd6863ac39553cfd9b0cdea5897ac36442f81078c"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4628)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c095-f196-7fb3-a424-2ed14c21db8b'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
all_items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in all_items)),len(all_items))
ranges=[[1,0]]
print('source',rec['source'],'pages',len(p),'scope (1-based inclusive)',ranges)
rx=r'(?i)(?<![\w.-])(?:rm|unlink|del|erase|rmdir|rd|mv|ren|kill|format|scp|sftp|ssh|netsh|ssh_log\.py|sudo|curl|wget|rsync|robocopy|taskkill|wsl|Start-Job|Copy-Item|Set-Acl|Set-Item|Stop-Job|Clear-Item|Remove-ItemProperty|Remove-Item|Rename-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|Invoke-WebRequest|Invoke-RestMethod|Invoke-Command|git\s+(?:clean|reset|push|checkout|restore))(?![\w.-])'
opened=set()
rc=[]; other=[]; bad=[]; edits=cmds=0
for i,it in enumerate(all_items,1):
    if not any(start<=i<=(stop or len(all_items)) for start,stop in ranges):continue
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
ck('observed prior raw nonzero commands by index',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))

ck('session events',len(all_items),27)
ck('first action','zero_bound_o.py' in all_items[0]['command'],True)
ck('last action','pages_j.js' in all_items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4616,4618,4621,4622):role='工具'
    elif i in (13,27,1800,4038,5800,4614,4615,4617,4619,4612,6688):role='前提 R1'
    elif i in (4623,4624,4625,4626):role='前提 R3'
    elif i==4628:role='前提 R4'
    elif i in (6693,4579,4605):role='背景'
    else:role='前提 R2'
    put(k,role,'command or patch' if Path(path).name in opened else 'binding or software',path,h)
    raw(i)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release and C4617','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
print('Supplement: C4616 and C4618 read only named ordinary material. C6693 field projection, no source transport or new reading at site.')
print('C4622 imports C4620 C4599 C6614 and through the latter C4535 C6443 C6282 C6281 C6294. Software pins in this register. No real frame or controller.')
print('V8 edited new files and selected lines from stored local output. C4621 calls C3295 and C3296 using ordinary claims paths. No expected local file missing. No site commands, observations or SSH ranges.')
print('After capture: collector readback, snapshot storage, original scan, handoff, v6 receipt and their hashes. No issue operation.')
for name,kind in [('audit_bound.py','工具'),('records/audit_bound.txt','前提 R4'),('records/premises_bound.tsv','前提 R4'),('HANDOFF_BOUND.md','背景'),('CLAIMS_HANDOFF_BOUND.txt','工具'),('records/gate_handoff_bound.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_bound.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
logs=raw(4626)
groups=['B1','B2','B3']
ck('completed groups',[z for z in logs if re.fullmatch('B[1-3] PASS',z)],[g+' PASS' for g in groups])
ck('terminal',logs[-3:],[ 'RESULT: PASS', 'after observed '+ref['4622'][1]+' expected '+ref['4622'][1], 'exit observed 0 expected 0'])
counts=[sum(' observed ' in ln and ' expected ' in ln for ln in logs[logs.index(g)+1:logs.index(g+' PASS')]) for g in groups]
ck('frozen calls in B1-B3 excluding outer pins',counts,[6,9,4])
print('RESULT: PASS')
