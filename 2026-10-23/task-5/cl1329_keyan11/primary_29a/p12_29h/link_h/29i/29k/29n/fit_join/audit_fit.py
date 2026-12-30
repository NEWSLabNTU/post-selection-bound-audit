from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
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
 "4100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "4101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "4103": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/zero_primary_n.txt",
  "785e65e17c37a60f4fcf053c3e676eb33fae400534f7433a934f9b7ff612578e"
 ],
 "4105": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/basis_n.txt",
  "662f9efea36ef367e99bb5093faa04fae31b84b47262d8af9c0a5cf5c02dee35"
 ],
 "4106": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "4107": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "4110": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4130": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py",
  "321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422"
 ],
 "4150": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "4161": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/PLAN_N.md",
  "a970146ed82042988ef45e6b5b29d268b8ac76e1b8000cd21500c41029399990"
 ],
 "4162": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/CLAIMS_PLAN_N.txt",
  "627045bdca24e6c648ae6b07f230e8ecb4284ac9a385bfc9e2e1a646b2aea226"
 ],
 "4164": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/verify_n.txt",
  "9cc4737979e4ba29987dfb82e6e7e2a47edd023b3d5799e9641cfada8a3e2072"
 ],
 "4166": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/diag_toy_n.txt",
  "f11e98811facd38a92f7b5385398ff42db1564fadc02eadfaa9b530ed8f34af7"
 ],
 "4167": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/repair_n.txt",
  "c028315a429562d8fe29e9f3508ba5d2f68f1dcf3674f0745ab371f1eff1d81c"
 ],
 "4168": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/toy_n_r2.py",
  "ae2fabfb99c1cabb240aa1515cd33d85a8ca73780f14478a816b8a316d4be7ce"
 ],
 "4169": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/verify_n_r2.py",
  "520b9f7892051d67dc0874a841a17b77efc98346c3c254c3755620f40954594a"
 ],
 "4170": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/changes.diff",
  "12b830ef4df34d0ff3eff579534def6e98a811dd7f2cca20fd37934d6454e062"
 ],
 "4171": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/verify_n_r2.txt",
  "8da5d99366e9dc1fe6cfbb9bc76a5c52c4fe5470a286e0fc0662fb7d098ae3ad"
 ],
 "4172": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/diag_grid_n.py",
  "58710db564a43690447e604639ae64cfde7e1703d2b237ce30fc783d633b5036"
 ],
 "4173": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/diag_grid_n.txt",
  "b9a84bc493f57cc0e4933858ca93bc2a81cc8198a74085ada692c2a6f2f4674c"
 ],
 "4174": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/repair_grid_n.txt",
  "e8e8ede45f42a2dca7e8e1c40bb616353333ba2ddd471001762cfd277c1024f3"
 ],
 "4175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4176": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/verify_n_r3.py",
  "bfa08c9c076e727c9cbfce5cfdce87b6b141309a2b4312dbc15ac4d99525f3c0"
 ],
 "4177": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/grid.diff",
  "dd8d73a090df3d47d31f21e02d03d2c6643068da08c874c37772f1c2d9e45dba"
 ],
 "4178": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/verify_n_r3.txt",
  "2f9bb517990e8056c7372428a7c851333a7ab9d8aeb417f5420581ac13530110"
 ],
 "4195": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/HANDOFF_N.md",
  "5be4d2114dc0aa28350137d4f227256a6ba45dc917ceae6aeb5e5fe0f3c91779"
 ],
 "4196": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/CLAIMS_HANDOFF_N.txt",
  "071219b0beba7387d256b7fc686eb120e71fbeeaaa82ad7c24154944b741df5d"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "4201": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt",
  "4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"
 ],
 "4202": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/zero_fit_n.py",
  "a003018e69e8db0158d6dbf4a339d6a080caac381cd3ae1df5db9004f4dc35d4"
 ],
 "4203": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/zero_fit_n.txt",
  "d9f4b3dfcfd1b4f73a59fba908f179c022703ac3c482d609ee0d090c7a148cf4"
 ],
 "4204": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/static_fit.py",
  "1461862f4bb4e8210b5e00715629377656007c809fa2fddf437fb8278a6f2654"
 ],
 "4205": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/records/static_fit.txt",
  "36864d29a604f3d6ba778f64952aed9b3d19bc27792564fb6cd294eb7328277d"
 ],
 "4206": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/gate_fit.py",
  "685c357b4bbab27dea73b905914e567a241593f8819c375c024e48f176043f61"
 ],
 "4207": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/records/session_fit.json",
  "69b30252b81e64116ba1acd8cd28374ddf4fa6071390fb3bef215f894bc74316"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "5927": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4207)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c015-e40d-7282-b469-f53b7c7a4e0b'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
all_items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in all_items)),len(all_items))
ranges=[[390,0]]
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

order=raw(4200)
for their,ours in ((5806,4100),(5922,4150),(5927,5927),(5960,4175),(5961,4178),(5964,4177)):
    row,=[s for s in order if s.startswith('C'+str(their)+' | ')]
    _,kind,p,h=row.split(' | ')
    ck('dispatch '+str(their),[kind,p[3:].replace(chr(92),'/'),h],['sha']+ref[str(ours)])
for i in (4202,4203,4204,4205,4206,3479,3295,3296):raw(i)
for line in raw(5927):
    if '科研（11）' in line:print('cross reference for own role',line)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4202,4204,4206,4172,4169,4176):role='工具'
    elif i in (27,1800,4038,4100,4101,4103,4105,4195,4196,4200,4201,4203,5927):role='前提 F1'
    elif i in (4164,4166,4167,4170,4171,4173,4174,4177):role='背景'
    elif i==4207:role='前提 F3'
    else:role='前提 F2'
    put(k,role,'event or patch' if Path(path).name in opened else 'bound software or premise',path,h)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 F1','release','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for name,kind in [('audit_fit.py','工具'),('records/audit_fit.txt','前提 F3'),('records/premises_fit.tsv','前提 F3'),('HANDOFF_FIT.md','背景'),('CLAIMS_HANDOFF_FIT.txt','工具'),('records/gate_fit.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_fit.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
