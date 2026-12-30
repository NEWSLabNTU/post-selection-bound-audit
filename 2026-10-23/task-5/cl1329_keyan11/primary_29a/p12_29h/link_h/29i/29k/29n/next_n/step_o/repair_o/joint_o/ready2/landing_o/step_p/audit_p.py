from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[13]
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
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1227": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/issuer_candidate.py",
  "4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23"
 ],
 "1321": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/install_ready/observer.py",
  "68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b"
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
 "4700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "4701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ],
 "4702": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/zero_evt_p.py",
  "1ed759d93960da742aab3c172a36d093d560141ac30b5b8889515e2d9dadf371"
 ],
 "4703": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/records/zero_evt_p.txt",
  "3860f3234339c218a09417b304891df4e805a36eb0ac2176582fc9630b69ffb6"
 ],
 "4704": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/basis_p.py",
  "32a3f1d591954295d1fcff9fb07d2c78890c30a4e087c4aa6daf4570fbe3482b"
 ],
 "4705": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/basis_p.txt",
  "497b3652c523b0e2085250b99097c0a44000242258f4be311f68d6232779df85"
 ],
 "4706": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/ports_p.py",
  "0a542e32c63ed11a2af94f597ba490d80c14c992c61588da1089613c47977186"
 ],
 "4707": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/ports_p.txt",
  "c3537c4531bb6c5f38e7534eed8fec4487d0c1c75f2f554c6b05de3518094d0e"
 ],
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "4709": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/request_p.py",
  "f0a77f613305a73fc4785916765c4ac903cdbd5b8e760e53b782a70778698b14"
 ],
 "4710": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/check_p.py",
  "c0c597a819dc6e18c0c38f51985229f8fb1e27a96e5fd64e278d51eacac927c2"
 ],
 "4711": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/gate_p.py",
  "3511d79bb7949a58cb62d76905078d3c8e647fd746b68c73c6ed4b0743c9e854"
 ],
 "4712": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/PLAN_P.md",
  "b801c4fa7a2bde85d74e67035e1c48f5de4f39ea114be2aacfe0191a9447eb23"
 ],
 "4713": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/CLAIMS_PLAN_P.txt",
  "18cd64de315327fdfc7358f9f2bf7ea8fa5414e5bd1a7e817f136602cf15b5e2"
 ],
 "4714": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/gate_plan_p.txt",
  "bbb6358e9d5c4d7c8fe5be87b3c64c8ea1e628213dff524bb0780a1e90d7cb49"
 ],
 "4715": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/check_p.txt",
  "79bb5e564cfa57ba98469b8826f2ab00e559baeb1423b6c102c881b07ec6f21e"
 ],
 "4716": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/PORT_P.txt",
  "648e8832e55e544dd43348e86fadd4d8673aeec52230c1a009c9f8cf0e52b47e"
 ],
 "4717": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/session_p.json",
  "3351efbbaa7272324ec6856b2194bfd08b2a247ee9f95049574479c16c77c58f"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6340": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md",
  "a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"
 ],
 "6363": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/keeper_n.py",
  "a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6676": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "6696": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/HANDOFF_ND_READY2.md",
  "0983a3ae023033d7871246f6ca70226d66064eac10b703b57389f602a29eb412"
 ],
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
 ],
 "7004": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/HANDOFF_BOUND.md",
  "0f19a35ab0f14792c9e8fd3d235b429750eb93799f29f479ef8db67c72f6d440"
 ],
 "7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7014": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7015": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "7019": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ND_ORIGINAL_KIT_29O.md",
  "f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3"
 ],
 "7026": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/CLAIMS_HANDOFF_ND_KIT_r2.txt",
  "8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45"
 ],
 "7029": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/CLAIMS_HANDOFF_BOUND.txt",
  "36e3c296db5d76eb832846a07d4cb27b32eeeb8daa6efc8f448365ac2c233663"
 ],
 "7037": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt",
  "8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,re
rec=json.loads('\n'.join(raw(4717)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c1ff-7606-7702-b292-195cfca8f23f'])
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
ck('observed command nonzero list',rc,[])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))
ck('session events',len(items),34)
ck('first action','zero_evt_p.py' in items[0]['command'],True)
ck('last action','pages_j.js' in items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4702,4704,4706,4710,4711):role='工具'
    elif i in (27,1800,4700,4701,4703,4705,7012,7013,7014,7015,7019,7026,7029,7037):role='前提 R1'
    elif i in (4709,4712,4713,4714,4715):role='前提 R3'
    elif i==4717:role='前提 R4'
    elif i==6340:role='背景'
    else:role='前提 R2'
    put(k,role,'command or patch' if Path(path).name in opened else 'binding or software',path,h)
    raw(i)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release and C4703','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for i in range(9):
    toy=R/'toy'/('toy-%d.dat'%i)
    ck(toy.name,toy.read_bytes(),bytes([i]))
    put('toy','前提 R3','exclusive fixture created by C4710, retained',toy.relative_to(T),hashlib.sha256(bytes([i])).hexdigest())
print('Manual: C4710 created nine synthetic one-byte files. The deliberate absent name is a planned negative only. Two C4709 client processes, rc 0 and 7 as planned, C4715 lines 21-104. Not a shell failure.')
print('Manual: C4702/04/06 scoped ordinary inputs; C4710 imports C4708 and C1321, records business-free events; C4711 invokes C3295 and C3296 per claims. No missing expected PC file. No site read, observation, command or SSH log range.')
print('Manual: C3479 own Codex turn only. V8 text handling, collector readback, snapshot, scan, v6 receipt and handoff after snapshot. No real attempt.')
for name,kind in [('audit_p.py','工具'),('records/audit_p.txt','前提 R4'),('records/premises_p.tsv','前提 R4'),('HANDOFF_P.md','背景'),('CLAIMS_HANDOFF_P.txt','工具'),('records/gate_handoff_p.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_p.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
logs=raw(4715)
groups=['P1','P2','P3','P4']
ck('completed groups',[z for z in logs if re.fullmatch('P[1-4] PASS',z)],[g+' PASS' for g in groups])
ck('terminal',logs[-3:],[ 'RESULT: PASS', 'after observed '+ref['4710'][1]+' expected '+ref['4710'][1], 'exit observed 0 expected 0'])
counts=[sum(' observed ' in ln for ln in logs[logs.index(g)+1:logs.index(g+' PASS')]) for g in groups]
print('observations within groups incl client indices, excluding pins',counts,sum(counts))
print('RESULT: PASS')
