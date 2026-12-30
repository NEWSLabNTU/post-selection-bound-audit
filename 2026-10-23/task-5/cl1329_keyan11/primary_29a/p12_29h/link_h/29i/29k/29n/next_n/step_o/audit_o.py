from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[8]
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
 "4106": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4130": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py",
  "321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422"
 ],
 "4175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4400": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "4401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4407": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4408": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "4411": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "4412": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/ADDITION_SCOPE.txt",
  "6fcd24d5c7b64418e3d257494888c3ea8aa34aa2e6bec6257256ccb5dc91209a"
 ],
 "4415": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/OWNER_BOUNDARY.txt",
  "8fe76b20bd9ce1324542f6442bb4c9c1fb23285ab4183340ce3ee754c3ab4b11"
 ],
 "4416": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_n.py",
  "a8e4d379dee8c917ee2fa684c3c5a690344a0616f99153b336440d4d4b493ef4"
 ],
 "4417": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/RECEIPT_SCOPE.txt",
  "ffad8a9ad6ee12aafba6f894d4b9b48585e39f2386562ae336d2d0678b50770e"
 ],
 "4418": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "4419": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/verify_engine.py",
  "c42b4993bfa4b8ce1eff16dcc0e92c4c86972e9be2e1487cd751ac0ffbeb2b08"
 ],
 "4421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/PLAN_ENGINE.md",
  "7b1e926dd7e8b560cbc762ac544cbf63d058dec6f0f6f16173a00ec63b37cc8d"
 ],
 "4422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/CLAIMS_PLAN_ENGINE.txt",
  "4928a8e3239588a9ecb1cd6d38505dbd613f928e045b4eb68fc58c3a3238d4e3"
 ],
 "4424": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/verify_engine.txt",
  "687c9ab63d96e22595af4f43fecc592e172818d4b004e747dcc650da98333f31"
 ],
 "4430": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/diag_usage.py",
  "9d924cd016da1754cbddced339293e55bf67e0c992cfbea7be53d5c495d969c1"
 ],
 "4431": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/diag_usage.txt",
  "d63d12ad0235d4a339a46e35281d00d8540f2f7eb2885b5888aa6eac9c03391d"
 ],
 "4432": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/STOP_ENGINE.md",
  "8e495445ed03a96598c53bbe997347104198efe5d7bc1451714dbc8d5097e53c"
 ],
 "4433": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/CLAIMS_STOP_ENGINE.txt",
  "552ad224869fa58fc610d79b7aba49eaf3bd81088e94f66d89473a83a8845b80"
 ],
 "4450": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "4451": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "4455": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/basis_budget_n.txt",
  "bc9d8b3bbc3e8a35f405258a6c67762376398d1e29f30edc08dccb4b10ff5487"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4457": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/BUDGET_INCREMENT.txt",
  "383bf4a0b68998966a450434590f609d251f70ab855909aa34ffc9fa04f4a476"
 ],
 "4458": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "4459": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/verify_budget_entry.py",
  "31915aa0bc6914016f3b3ea78f39fbfc9f8cb5525bba669c779890dfd3971950"
 ],
 "4460": [
  "cl_mainline_coord_resume_20261226/takeover/ENGINE_29O_CG_DIRECTION_AND_KEEPER.md",
  "927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4"
 ],
 "4461": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt",
  "d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44"
 ],
 "4462": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/zero_29o.py",
  "cfd51699c1a7a0de2457a814fdd55031806065347451eeb26f53936f3d932b72"
 ],
 "4463": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/zero_29o.txt",
  "9b3880064f2cd0f2d3e9fc2602577d41fb5a1a0a177299423a5317ef16bb861b"
 ],
 "4464": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/SCOPE_O.txt",
  "509e51defc6af39dda8c948eb0f643416e5b477e937aacd4ee4d73768ac5b7ee"
 ],
 "4465": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/verify_engine_o.py",
  "4212979056567e49302b9071e97cabe87c407002f77b91344dbfc4d620ae2dec"
 ],
 "4466": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/gate_o.py",
  "506814ca7fb8750bb2302fcaac510eac227ae321f2380b0e5eda9700718f75d7"
 ],
 "4467": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/before_o.py",
  "a0ee6a742f6057bb2cca77d8bdf30a224b1f1f02c7680a4e906938e34e456ef1"
 ],
 "4468": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/before_o.txt",
  "87f094fd09baf63209fa8591ed91dbdeafda84480baeba96dfe9ca5e8dcc3644"
 ],
 "4469": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/changes_o.diff",
  "07a06571283adf9c6f61ed9d1c6eb0a5d2c6d37bc96286736039a14415de21f6"
 ],
 "4470": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/first_rejection.txt",
  "687c9ab63d96e22595af4f43fecc592e172818d4b004e747dcc650da98333f31"
 ],
 "4471": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/first_diagnostic.txt",
  "d63d12ad0235d4a339a46e35281d00d8540f2f7eb2885b5888aa6eac9c03391d"
 ],
 "4472": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/PLAN_29O.md",
  "0506947569dc799cceeedf8992b404bce7efdf3c8fd49841c643a98b50e4e4f6"
 ],
 "4473": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CLAIMS_PLAN_29O.txt",
  "a8ccae625253e7a63b7597eff1ff9e75f1dd7983cf52afdf7d0dcc6251ec7521"
 ],
 "4474": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/gate_plan_o.txt",
  "86036d9fbdef7979277049b17bc28c0940a921c5055e606560be63a43746a64a"
 ],
 "4475": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/verify_engine_o.txt",
  "8d07a445b9c8c1bcde492a9ab60601ff670b8f3787c9fd0ea8710d339a9d23f6"
 ],
 "4476": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/verify_budget_o.txt",
  "f92c2d626177b98a31b098387c47411d1c87f8102b3604bfca8180c744d12f83"
 ],
 "4477": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "4478": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/session_o.json",
  "a937a4a1199b358eb2c3fe2df71807a312f282735f0800fb30a5945b6e2af94a"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6140": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/HANDOFF_RUNTIME_N.md",
  "8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a"
 ],
 "6141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/CLAIMS_HANDOFF_RUNTIME_N.txt",
  "9e27405a405ea408f3c9a1d9fd199a3ca08c72f42f68153fc89fdfb43ba3e9cc"
 ],
 "6174": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/REQUEST_DENSE_BATCH_29N.json",
  "3a54cabb2e8a8c0616353948cffd577854caede98294778f03fbe5039b871d4d"
 ],
 "6195": [
  "cl_mainline_coord_resume_20261226/takeover/records/resource_and_schedule_29n.txt",
  "e96545e48b8e71af56864087b8fb9b2918d55db2108bf510900a6d3b052f0379"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4478)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c060-6f1e-7511-90cd-8ce1132e9ae6'])
ck('collector',rec['collector'],dict(before=ref['3479'][1],after=ref['3479'][1]))
p=rec['pages']
ck('oldest',p[-1]['more'],None)
ck('joins',all(x['more']==y['q']['itemCursor'] for x,y in zip(p,p[1:])),True)
ck('turn binding',all(x['tid']==rec['turns'][0] for x in p),True)
all_items=[it for page in p[::-1] for it in page['items'] if it['type'] in ('commandExecution','fileChange')]
ck('unique events',len(set(x['id'] for x in all_items)),len(all_items))
ranges=[[1,28]]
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

ck('scope up to collector',len(all_items),28)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4430,4462,4466,4467):role='工具'
    elif i in (13,27,1800,4038,5800,4400,4401,4432,4433,4450,4451,4460,4461,4463,4468):role='前提 R1'
    elif i in (4412,4415,4416,4417,4457,4130):role='背景'
    elif i==4478:role='前提 R4'
    elif i in (4419,4421,4422,4424,4431,4459,4464,4465,4469,4470,4471,4472,4473,4474,4475,4476):role='前提 R2'
    else:role='前提 R3'
    put(k,role,'event or patch' if Path(path).name in opened else 'bound software or premise',path,h)
    if i in (3295,3296,3479,4419,4459,4418,4458,4311) or 4460<=i<=4478:raw(i)
pair(T/ref['4472'][0],ref['4472'][1],ref['4473'][1])
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
for name in ('NDPNet','DenseTNT','exit'):
    for leaf in ('reserved','began','hold' if name=='exit' else 'end'):
        p=R/('pc_'+name)/(leaf+'.json')
        ck('artificial file '+name+'/'+leaf,p.is_file(),True)
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        put('fixture','前提 R2','PC artificial only',p.relative_to(T),h)
        print('fixture',p.relative_to(D),h)
for i in (4475,4476):
    lines=raw(i)
    ck('verification receipt '+str(i),lines[-3::2],['RESULT: PASS','exit observed 0 expected 0'])
    for j,l in enumerate(lines,1):
        if l.startswith(('artificial ','one parent,','failed exit ','only fixed failure','RESULT:','exit observed','one byte over joint','can still take','NDP budget','exact call','original admission','toy registered axis')):print(i,j,l)
for name,kind in [('audit_o.py','工具'),('records/audit_o.txt','前提 R4'),('records/premises_o.tsv','前提 R4'),('HANDOFF_29O.md','背景'),('CLAIMS_HANDOFF_29O.txt','工具'),('records/gate_handoff_o.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_o.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
print('RESULT: PASS')
