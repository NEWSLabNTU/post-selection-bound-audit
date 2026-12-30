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
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4107": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py",
  "a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4178": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/verify_n_r3.txt",
  "2f9bb517990e8056c7372428a7c851333a7ab9d8aeb417f5420581ac13530110"
 ],
 "4300": [
  "cl_mainline_coord_resume_20261226/takeover/P12_JOINT_RUNTIME_29N.md",
  "d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"
 ],
 "4301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_JOINT_RUNTIME_29N.txt",
  "3213cd2605e72ea61c5117f7da9b4bf15c7edffe086a75249c78f29da1d4756c"
 ],
 "4302": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/zero_joint.py",
  "af009a40e74d5f448a0ac7f4c518400c76e7c46839cd9f82da132457fcca2f3b"
 ],
 "4303": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/records/zero_joint.txt",
  "1cafa15fbef7b59c478c779b4a21fdc5035cb4de6e4da99b2f6cdf88e33b51af"
 ],
 "4304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/basis_runtime.py",
  "d5ca51ddfc47109d22207c2b7c508d82e20342a5a903d4b46723660b4df34a94"
 ],
 "4305": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/basis_runtime.txt",
  "3a1fa5bc524fc20af3f30bbe62118a26f6a472b59e4f4e65e6ade867b5d2eee2"
 ],
 "4306": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/control_runtime.py",
  "f6837a07f4078d85da406f2c898400c018fc1a7165ce5873abdc61d9f3d3e445"
 ],
 "4307": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/control_runtime.txt",
  "c48c82db3f3d66f645df6f69662ec4903b6bb71a85b36213d3250c7382797c4a"
 ],
 "4308": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/sample_joint.sh",
  "0e86065964d0b49e7e5b35063a2ecc449ad1b44cc26c98c26d398945f43dbd1d"
 ],
 "4309": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/SOURCE_CHOICE.txt",
  "66b70a0aefdb8528131e07337391769dc3fcd7d3c1e9f9cba8f45866328f3806"
 ],
 "4310": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4312": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/verify_runtime.py",
  "cb15ab6780c95cc27bf8584f0c48e64307ee55c6655e741835803165e319cc71"
 ],
 "4313": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/gate_runtime.py",
  "685c357b4bbab27dea73b905914e567a241593f8819c375c024e48f176043f61"
 ],
 "4314": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/PLAN_RUNTIME.md",
  "25accb19fd99839195815e33185474b08aa7498536b495f43b3c9ac0b3de7880"
 ],
 "4315": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/CLAIMS_PLAN_RUNTIME.txt",
  "29d1ed79fe45d64a2ab27d3b6fa88f5251804982c649aefa0728e5b832f4ac1e"
 ],
 "4316": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/gate_plan_runtime.txt",
  "5ffad6361fe0de5e8097e4a1a2005a1846dfd17d49c1dc1becbb56ad464622b7"
 ],
 "4317": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/verify_runtime.txt",
  "d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031"
 ],
 "4318": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/session_runtime.json",
  "f4ae7327a26fb7108032e3d1f4a94552704c1cc8843a32e9ea9028f0bbf4582c"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4667": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "4710": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/launch_ab_29k.sh",
  "b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b"
 ],
 "4738": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r4/AB29K01/status.sh",
  "25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4777": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_FOREGROUND_29K_r2.md",
  "5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf"
 ],
 "4783": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4787": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "4793": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/HANDOFF_AB_DOMAIN_29K.md",
  "743aaf77a47fe24e0393b1ee5e5a341b906817520b452dc3e8a4a15c92403973"
 ],
 "4833": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/HANDOFF_WF_29K_r2.md",
  "83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "4836": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/status.sh",
  "9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a"
 ],
 "4856": [
  "cl_mainline_coord_resume_20261226/takeover/P12_WF_FRONT_29K.md",
  "935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19"
 ],
 "4919": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/HANDOFF_COST_29K.md",
  "eea8174b9a155a9f5753aa18a5344b0339b35cd4f9ed2f662199fcc8af333045"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5806": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "5927": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "5978": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "6019": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md",
  "30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"
 ],
 "6044": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/REQUEST_P12_DENSE_29N_R3.json",
  "d522a3933d77409869edd3532dff279e826abf901c5b14f224d5c2dbdf7f231c"
 ],
 "6045": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/HANDOFF_FIT.md",
  "d691f179286ea36126153b45deb2762e5e49140736ea48f28345b57035595696"
 ],
 "6046": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_join/CLAIMS_HANDOFF_FIT.txt",
  "d66b9073b191d7418172456db7f06fc89a9493efffc0008183659906e1437086"
 ],
 "6054": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/RUN_REQUEST.md",
  "7aaa6cd9256561af1c218f62b34accbe0b8de72fe39da4743e11374d05315659"
 ],
 "6055": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/records/first.txt",
  "8fcdc42a9e18d0761775c32e08952165fdf3810d0d7c51d67284e482ff1b2463"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4318)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c044-7443-7713-9f21-20b49aa2898b'])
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
print('literal scan incl local wrapper text read',bad)
ck('local read only',all_items[14]['command'].split(' -Command ',1)[-1].strip(chr(34)),"Get-Content -LiteralPath 'cl131_post_seed2_tools/phase_b/ssh_log.py' -Encoding UTF8 -TotalCount 75")
ck('literal matches incl wrapper name in source read',bad,[(15,['ssh_log.py'])])
ck('other patch or unguarded output',other,[])
print('unmapped tokens',sorted(opened-{Path(x[0]).name for x in ref.values()}-{'SKILL.md'}))
print('not covered: V8 and program internals, nested processes, post-capture tail; see manual supplement. No other sessions.')
out=['id\trole\tsource\tpath\tsha_or_ref']
def put(k,role,origin,path,h):
    out.append('\t'.join((str(k),role,origin,str(path),str(h))))

for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4302,4304,4306,4313):role='工具'
    elif i in (13,27,1800,4038,5800,5806,5927,5978,6019,4300,4301,4303,4305):role='前提 R1'
    elif i in (4308,4309,4783,4787,4793,4833,4738,4836,6055):role='背景'
    elif i==4318:role='前提 R4'
    elif i in (4312,4314,4315,4316,4317):role='前提 R3'
    else:role='前提 R2'
    put(k,role,'event or patch' if Path(path).name in opened else 'bound software or premise',path,h)
for i in (4302,4303,4304,4305,4306,4307,4308,4309,4310,4311,4312,4313,4314,4315,4316,4317,3479,3295,3296):
    raw(i)
pair(T/ref['4314'][0],ref['4314'][1],ref['4315'][1])
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for name,kind in [('audit_runtime.py','工具'),('records/audit_runtime.txt','前提 R4'),('records/premises_runtime.tsv','前提 R4'),('HANDOFF_RUNTIME.md','背景'),('CLAIMS_HANDOFF_RUNTIME.txt','工具'),('records/gate_runtime.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_runtime.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
