from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[11]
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
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4407": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4553": [
  "cl_mainline_coord_resume_20261226/takeover/P09_JOIN_P12_ADMISSION_29O.md",
  "941485d5b9cf1d1cd0bb1289a1d9fdc15f8cce89b130094b708f9514cb365005"
 ],
 "4564": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "4568": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/nd_control_basis.txt",
  "81830a884768358cf1ffd8311795101646645e45aefb2a843b8a564d9f8e193b"
 ],
 "4570": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "4571": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "4579": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/check_joint.txt",
  "8902fb0a3a1571bc10cf668df26e36b41597620493b4d55da567e33c6deba50f"
 ],
 "4580": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt",
  "5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953"
 ],
 "4583": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/audit_joint.txt",
  "a1ecccaf304f6027bae245296d03225e7f6acc4b23af15ca18facb1d51ef5119"
 ],
 "4585": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/HANDOFF_JOINT_O.md",
  "9a0735ca5418f250c501c47f8fb8660a6cbe20101b14b1adf940aaddb56292e0"
 ],
 "4586": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/CLAIMS_HANDOFF_JOINT_O.txt",
  "bbe0f2f2a7e522bce361a5e16a8b5ac6d5091f4a4478a912b621286faa9bd641"
 ],
 "4588": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "4589": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "4590": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/zero_live_o.py",
  "0ead7b14f3910b8a5f31e8934aec1d1c6067501a59563416e43437bf42ca10d8"
 ],
 "4591": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/zero_live_o.txt",
  "467d51c12ef41d1ec9048266fefdf4d0509e9815e46dfe4cfc16d7fb0c2cadbc"
 ],
 "4592": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/source_ready.py",
  "7f711cde65fb542bc48414ae1cb9bbc64bfcc87a00e076df6bf71a1f115f1eb0"
 ],
 "4593": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/source_ready.txt",
  "8d36e77e21bff3710836113cf51801a4fc35c68dbf2f8eac6b4b1220dd2d6e3f"
 ],
 "4594": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/SCOPE_READY2.txt",
  "6cf9abd2be4ed185d388126df51d271a4f86926f6dccf2bebdbf2a9f0d09c79c"
 ],
 "4595": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/loader_body.py",
  "34f8a31718e8c95ae59bb6e365dad4427f5a8f7e87f33642c7e8db7cf6dbf7bb"
 ],
 "4596": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/pack_ready.py",
  "692272f815019edf4474b559fcd2e36fae8bc165871f9642db1701175039bdc7"
 ],
 "4597": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/pack_ready.txt",
  "48fcea341640d1b370a4eec21faea27e05415e0ab8df66045145b3e611b0309c"
 ],
 "4598": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "4599": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/admin_charge.py",
  "c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047"
 ],
 "4600": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/check_ready.py",
  "28737386866c34fc71b4d0bcfc35116c04cd62b482fd2950c1a49ca6616ed553"
 ],
 "4601": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/gate_ready.py",
  "66b699e25c7cb40d6033e528004184a4a7b05444e62619fd5d53223678e94335"
 ],
 "4602": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/PLAN_READY2.md",
  "3a2519e482558c09883c7f88dc0301b979d4ee21c476d34cd78a7ad051c97cc3"
 ],
 "4603": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/CLAIMS_PLAN_READY2.txt",
  "f0aa8fe7889eb8c1ebb3905c761f4c61ed1fce1f1b4b89c9e084146bd1791e19"
 ],
 "4604": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/gate_plan_ready.txt",
  "67032511e5ba884fda89d41c99d20d4971b18f4b942dadda0f9683b84e6c05cb"
 ],
 "4605": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/check_ready.txt",
  "57d4e6c9ac3446b4639766823e8cd844e0605ca7570146ef3a4a0398066ea497"
 ],
 "4606": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/LOAD_AND_CHARGE.txt",
  "35f1bf07dd6d1cbfd602e56b137d3e55d1314d3070322946ef0ac0296e813986"
 ],
 "4607": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/session_ready.json",
  "71e74d5f631ed249f5bee2d58940f6150f935446694ed2e89251e2053ac79167"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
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
 "6304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "6425": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/HANDOFF_NDP_PREFLIGHT_29O.md",
  "7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6438": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/HANDOFF_P12_O.md",
  "aca54cdfcd05a8f5597c3fb4eac49e8707ec4835ad114ad6de20b4f419aaa679"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4607)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c08a-2532-73b2-b3b9-1fa3df187bda'])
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

ck('session events',len(all_items),37)
ck('first action','zero_live_o.py' in all_items[0]['command'],True)
ck('last action','pages_j.js' in all_items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4590,4592,4596,4600,4601):role='工具'
    elif i in (13,27,1800,4038,5800,4553,4585,4586,4588,4589,4591,4593,4564,4568):role='前提 R1'
    elif i in (4594,4602,4603,4604,4605):role='前提 R3'
    elif i==4607:role='前提 R4'
    elif i in (4579,4583,6438):role='背景'
    else:role='前提 R2'
    put(k,role,'command or patch' if Path(path).name in opened else 'binding or software',path,h)
    if i in (3295,3296,3479) or 4588<=i<=4606:raw(i)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release and C4591','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
print('Supplement: C4596 exclusively wrote C4598 using three pinned members. C4600 loaded the pinned image and C4599, used the original software guard on C4599 and did not invoke a business parent.')
print('Ordinary dependency reads per declared pins, Python AST, in-process software imports, v6 and paging. No missing expected PC file. No site observation, server commands or SSH log ranges.')
print('After snapshot: collector readback and save, scan and report gate only.')
for name,kind in [('audit_ready.py','工具'),('records/audit_ready.txt','前提 R4'),('records/premises_ready.tsv','前提 R4'),('HANDOFF_READY2.md','背景'),('CLAIMS_HANDOFF_READY2.txt','工具'),('records/gate_handoff_ready.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_ready.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
logs=raw(4605)
groups=['L'+str(n) for n in range(1,5)]
ck('completed groups',[z for z in logs if re.fullmatch('L[1-4] PASS',z)],[g+' PASS' for g in groups])
ck('terminal',logs[-3:],[ 'RESULT: PASS', 'after observed '+ref['4600'][1]+' expected '+ref['4600'][1], 'exit observed 0 expected 0'])
counts=[sum(' observed ' in ln and ' expected ' in ln and 'observed syntax' not in ln
            and not ln.startswith(('NDPNet observed ','DenseTNT observed ')) for ln in logs[logs.index(g)+1:logs.index(g+' PASS')]) for g in groups]
print('checks in L1-L4 only',counts,'sum',sum(counts),'excluding outer pins and detail prints')
print('RESULT: PASS')
