from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[14]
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
 "1227": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/issuer_candidate.py",
  "4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23"
 ],
 "1321": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/install_ready/observer.py",
  "68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b"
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
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "4715": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/check_p.txt",
  "79bb5e564cfa57ba98469b8826f2ab00e559baeb1423b6c102c881b07ec6f21e"
 ],
 "4716": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/PORT_P.txt",
  "648e8832e55e544dd43348e86fadd4d8673aeec52230c1a009c9f8cf0e52b47e"
 ],
 "4719": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/audit_p.txt",
  "dd09b20fa70a9f683913b79c02fcb4b969b20b7f97102426fe195a929e0fd892"
 ],
 "4721": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/HANDOFF_P.md",
  "35c3ba7633f03666add5d7914e476570b5b3d9c5f9df0e3acdfb7e255d79574e"
 ],
 "4722": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/CLAIMS_HANDOFF_P.txt",
  "e91060a749da5c0b4e447584743b41e762edf649e780a9d92803eb80b838be9f"
 ],
 "4724": [
  "cl_mainline_coord_resume_20261226/takeover/P12_OWNER_BRIDGES_29P.md",
  "15d6a2cce79f856bc4a62ce01a7e1d46edc5a45141c2f851db9a09cce0cd4fa6"
 ],
 "4725": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_OWNER_BRIDGES_29P.txt",
  "b6692fb2bcdb4d82bfa92328d0d2fe6741cac17a51800018a7cb9af2f9d18d38"
 ],
 "4726": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/zero_bridge.py",
  "78996796a4744a373d32999a3882193311439767e6020f3b00f68e32b2d5d88b"
 ],
 "4727": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/records/zero_bridge.txt",
  "5a2babde64a59fe6025fbc3280948ab91a3338daeabb1cb7b4be3814eceff79f"
 ],
 "4728": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/basis_bridge.py",
  "8dd911ffca0e9e683a29373a7dc3f9a00d1cf4503c840835295b43d819b2521f"
 ],
 "4729": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/basis_bridge.txt",
  "c6a98f414c812bbf075b608dd84567f4357d2d57cd17fb282895dcca7e1e8d76"
 ],
 "4730": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/bridge_p.py",
  "97c952ffd1d303495207507ab034809926de0112a5cd6a5f0f73bdf21ff91052"
 ],
 "4731": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/gate_bridge.py",
  "dbb70863c77a5971c9fb2b330b26f344bed1640a05f45a1878202d6040842d69"
 ],
 "4732": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/check_bridge.py",
  "248673306a219d0474906fab892215933c84c116c8b5bb15fd45b7576ee3cdb2"
 ],
 "4733": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/PLAN_BRIDGE.md",
  "15452e84abfb8e83a3915a94502962fb0c70ab14d978463b0f3a10e90c05df8e"
 ],
 "4734": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/CLAIMS_PLAN_BRIDGE.txt",
  "269764d560d6bb8ea0bcb1d5c8d7f897a2e145d38bc5da6a704f9a362b9c9505"
 ],
 "4735": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/gate_plan_bridge.txt",
  "052f74c0e8e227fe06a3e368f19394796585781774a1e7b066f5b3bd4b35a95c"
 ],
 "4736": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/check_bridge.txt",
  "e3ed9500d89a55c0325917b5534a57b90af7302771429f6ed9051d240f89bc27"
 ],
 "4737": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/diagnose_bridge.py",
  "a02d5165ecf45498b644daa4818cba41b316ae7bdb0e0243aeab317d24d36d77"
 ],
 "4738": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/diagnose_bridge.txt",
  "9999524e2ea73d1a779d3080a9c1b6273098bea87ac76762f1660d6dc448efeb"
 ],
 "4739": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/r2/REASON.txt",
  "c27025418c601deca67cd678962bcb160df52b16b06cf26d15d612f95cf895bb"
 ],
 "4740": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/r2/check_bridge_r2.py",
  "7f519b6478169a2e783e418981e51113d0a6ad528023ad03a6dd5dd7e465da96"
 ],
 "4741": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/r2/diff_r2.py",
  "1138e28a740dec37ddee0e25899a850acf02f9ae1e3cbed2033bef92e7b04626"
 ],
 "4742": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/r2/records/diff_r2.txt",
  "46c97396588c91ba69d5f8e40be8b9ab958407dbb931a876f1b3bab59156417e"
 ],
 "4743": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/r2/records/check_bridge_r2.txt",
  "649541a99e5dcb710186f02465a35810570a43b6d59457c6a13d30a154dbaf49"
 ],
 "4744": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/BRIDGE_PORT.txt",
  "1034254870b6c812c19a88f536ea0bb9e39b5663002d2cef41d80c9978f09841"
 ],
 "4745": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/records/session_bridge.json",
  "7770e7309a137caf9f5737550983fdf49a9a53544cd619c95797b06999732785"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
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
 "7001": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/HANDOFF_ND_KIT_r2.md",
  "239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663"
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
 "7025": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "7043": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
  "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
 ],
 "7057": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md",
  "dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"
 ],
 "7058": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt",
  "1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"
 ],
 "7104": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/OBSERVER_PORT_P.txt",
  "6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,re
rec=json.loads('\n'.join(raw(4745)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c207-9609-7c93-b4c2-f35c178cb0cc'])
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
ck('sole nonzero is first harness',[(('python -B -X utf8 check_bridge.py ' in items[i-1]['command']),exitcode) for i,exitcode in rc],[(True,1)])
ck('destructive or external matches',bad,[])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))
ck('session events',len(items),43)
ck('first action','zero_bridge.py' in items[0]['command'],True)
ck('last action','pages_j.js' in items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4726,4728,4731,4732,4737,4740,4741):role='工具'
    elif i in (7012,7013,7014,7057,7058,7025,7043,4724,4725,4721,4722,4727,4729):role='前提 R1'
    elif i in (4733,4734,4735,4736,4738,4739,4742,4743,4719):role='前提 R3'
    elif i==4745:role='前提 R4'
    elif i in (7001,4715):role='背景'
    else:role='前提 R2'
    put(k,role,'command or patch' if Path(path).name in opened else 'binding or software',path,h)
    raw(i)
for line in raw(7013):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release and C4727','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for i in range(9):
    toy=D.parent/'records'/'toy'/('toy-%d.dat'%i)
    put('toy','前提 R3','stat and nested open without reading' if i<2 else 'stat only',toy.relative_to(T),'C4719 synthetic fixture')
print('Manual: C4726 and C4728 read only named ordinary files. C4732 and C4740 reused C4708 and C1321 at local order boundary. C4737 printed the first tool fault only. C4741 verified three source lines. No earlier acceptance resumed.')
print('Manual: C4731 uses C3295 C3296 with pinned sources. C3479 self session only. V8 edits and filtered stored text, collector readback and snapshot, scan and document gate after cutoff. No missing expected PC files, site activity, observations or SSH log ranges.')
for name,kind in [('audit_bridge.py','工具'),('records/audit_bridge.txt','前提 R4'),('records/premises_bridge.tsv','前提 R4'),('HANDOFF_BRIDGE.md','背景'),('CLAIMS_HANDOFF_BRIDGE.txt','工具'),('records/gate_handoff_bridge.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_bridge.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
first=raw(4736)
logs=raw(4743)
groups=['Q1','Q2','Q3','Q4']
ck('first terminal',first[-1],'exit observed 1 expected 0')
ck('first cause',first[-3],'TypeError: take() takes 0 positional arguments but 2 were given')
ck('completed groups',[z for z in logs if re.fullmatch('Q[1-4] PASS',z)],[g+' PASS' for g in groups])
ck('terminal',logs[-3:],[ 'RESULT: PASS', 'after observed '+ref['4740'][1]+' expected '+ref['4740'][1], 'exit observed 0 expected 0'])
counts=[sum(' observed ' in ln for ln in logs[logs.index(g)+1:logs.index(g+' PASS')]) for g in groups]
print('observations within groups excluding pins',counts,sum(counts))
print('RESULT: PASS')
