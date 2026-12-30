from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[9]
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
 "4451": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ND_AND_ADMISSION_29O.md",
  "b66844944ecf7ecda859e0f6bbb09dff5cfb5a39027e583facd1620907164243"
 ],
 "4501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_ND_AND_ADMISSION_29O.txt",
  "dfa728a0007b6c92ee4a1b2e513e30c6e5916024af54d2ceb114e4e57cb29abd"
 ],
 "4503": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/zero_admit_o.txt",
  "ee232d6155fd252e9bc7caa87e3ff618fab8fa4f61ef4d8e38b5db6b71cb8aa0"
 ],
 "4505": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/basis_a.txt",
  "1f5bb0f88421ed278d6390be7d0d85c805e1d63ccb0f2443ce928330b868023c"
 ],
 "4506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/ADMIT_SCOPE.txt",
  "5549b5335629e1a0a5cc0c5189a5e0986ee62b75f07aa3a3887c0f2b7e4b4daa"
 ],
 "4507": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/admission_o.py",
  "a08f1e2988ab38b8cdad2d01934a92d59b0ab0c7781fa46ee97a3b51f8ce2ea4"
 ],
 "4508": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_a_first.txt",
  "0c6a793b6b6e675d3909cf941a857777fd0ffc265d1bc97743a338b67280d0bb"
 ],
 "4509": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_a_source.txt",
  "7369006fb52f0850377cd2e5c0cc2aec0e856c3fbb4757081928ec92de467e26"
 ],
 "4510": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/writer_diag_a.py",
  "5c260c3b5363472d2f9ab355e558b1afcd5d86254ba1fb193e8431b3959d96ea"
 ],
 "4511": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_diag_a.txt",
  "997bc77517349c6553dec36fd40e7e38fe51a53aeb09791f46b071b9fe947d8d"
 ],
 "4518": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/STOP_ADMIT_O.md",
  "d873a0abcb7b0e23483f3351624ea026233cdfc87677e25b57b9f5d9fd7d4a73"
 ],
 "4519": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/CLAIMS_STOP_ADMIT_O.txt",
  "098173bea291be3df4a86880f0a88db7ce4b68d69ada0f78a6c942ed4cc147d1"
 ],
 "4521": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PREP_ENGINEERING_REPAIR_29O.md",
  "59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665"
 ],
 "4522": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt",
  "35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0"
 ],
 "4523": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/zero_repair_a.py",
  "9193549fe8898342b015fd0e3e98cc877bf5431e5cceabc773c0148191338ab1"
 ],
 "4524": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/zero_repair_a.txt",
  "26708e59d00ca1c12af4c6459a01c9cd450fa59af1b351835de553fa6eabe112"
 ],
 "4525": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/REPAIR_SCOPE.txt",
  "5b2e9fb60b2b23155e97cc96e470567ce616bd6d396ea30ba07ea8f24aa4087e"
 ],
 "4526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/writer_repair_o.js",
  "61d10b2a1fd91030c0453968f3971e4ab1d1b1ae1c6ac6e36fa3dd5e7a712491"
 ],
 "4527": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/before_repair_o.py",
  "e66c21578ab647258af3c7195ebbd6d88a93a1b226bf2c2fabbaac986915101c"
 ],
 "4528": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/BINDING_NOTE.txt",
  "1be1da7baf87bd4b716726bb240b53e244947a5f2c6873d2d59f431e6296f53f"
 ],
 "4529": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/check_writer_o.py",
  "729b1e4dbc76529b1b9cc5c22592d42c8f20e724e81dbbe8abf247266440015b"
 ],
 "4530": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/check_writer_o.txt",
  "76bea4f2548b28bb6f23de1f1ce476992d3e97454054b7947b45adc682e0aaae"
 ],
 "4531": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/writer.diff",
  "ed91a344d2dd8f1eecd68a03560f37daa6fab9cb51a6beb326f09c53160a70e2"
 ],
 "4532": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/first.txt",
  "0c6a793b6b6e675d3909cf941a857777fd0ffc265d1bc97743a338b67280d0bb"
 ],
 "4533": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/diagnostic.txt",
  "997bc77517349c6553dec36fd40e7e38fe51a53aeb09791f46b071b9fe947d8d"
 ],
 "4534": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/PRECHECK_SCOPE.txt",
  "28e9842afdbeb3f66c8f24ea15d43661676bfd712febe1cc00853b5af37c86c4"
 ],
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "4536": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/gate_repair_o.py",
  "ddf9ca77b563e0ff4523d47812b271df42a9e06daff59ddba0c19e8b749b0f74"
 ],
 "4537": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/pin_repair.py",
  "01bd9ba6d39e3a17c4f7e529b3b01ed22a0650e0ef712977ada3e6b258338d1a"
 ],
 "4538": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/candidate.diff",
  "b06a08dc7437eba622a8456f6f5ee73eb1cca9d2ba0349def0be3d791a539888"
 ],
 "4539": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/pin_repair.txt",
  "4de3309d402fcb3e27ea06899c69f0080c5bcb1be3b82cd381730964e0b12b3a"
 ],
 "4540": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/verify_conversion.py",
  "7f2d8d530bfa735857f38f262a7f0edc294185189efb4eece562fc46411a61d0"
 ],
 "4541": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/PLAN_REPAIR_O.md",
  "8c9baf9f49c7de88244d75445838676b83c1fd7e161f655c7f212cadf832d1b0"
 ],
 "4542": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/CLAIMS_PLAN_REPAIR_O.txt",
  "07e109c6f969d7d41406da7102becc376816e18e0b3d17a003d5a18d518dcb42"
 ],
 "4543": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/gate_plan_repair_o.txt",
  "1fa3615617ec75994aa18047f870b88b051a79b0d05459eac4685e122681f460"
 ],
 "4544": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/verify_conversion.txt",
  "8c8a4c8a0047b88876c8c758e50d40494f0a26d6503f7cd513fcd398fc583a9f"
 ],
 "4545": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/USE_O.txt",
  "514da76d344f7c22f2d917e439a65ab21d1e8fdf638a099547aa51412398a3e5"
 ],
 "4546": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/session_r.json",
  "1a6fda4bb1592cbdd43fdebc6ccfdee9c22f1e701b2d153637e5d9511e16ed1c"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "6248": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "6249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/CLAIMS_HANDOFF_NDP_NEXT_N.txt",
  "0ab8b4b780a63f10caf78b01afb3c68dee5ea6ff35d5bb7acf6b91d4701b72ed"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "6252": [
  "cl_mainline_coord_resume_20261226/takeover/ENGINE_29O_CG_DIRECTION_AND_KEEPER.md",
  "927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4"
 ],
 "6253": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt",
  "d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6301": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/HANDOFF_DENSE_29N.md",
  "73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce"
 ],
 "6304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6306": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/render_n.py",
  "0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790"
 ],
 "6307": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/REQUEST_DENSE_ENTRY_29N.json",
  "4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "6309": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/HANDOFF_29O.md",
  "e9439793c4b294e3d5443de28a8f14d11136f5ac52ee20b5613920ab17203136"
 ],
 "6310": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CLAIMS_HANDOFF_29O.txt",
  "05df29e3462ce265cd2bff1d779ce4c47abd1286d83008a4b4d93d0438a5d4da"
 ],
 "6330": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "6331": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4546)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c06f-c832-7511-bd8b-8a90f03d05c4'])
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

ck('session events',len(all_items),46)
ck('scope, first item','zero_repair_a.py' in all_items[0]['command'],True)
ck('last event','pages_j.js' in all_items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4510,4523,4526,4529,4536,4537,4540):role='工具'
    elif i in (13,27,1800,4038,5800,6252,6253,6309,6310,4500,4501,4503,4505,4507,4508,4509,4511,4518,4519,4521,4522,4524,4525,4528,4530,4531,4532,4533,4534,4538,4539):role='前提 R1'
    elif i in (4506,4541,4542,4543,4544):role='前提 R3'
    elif i==4546:role='前提 R4'
    elif i in (5922,6249,6331,4451,4527):role='背景'
    else:role='前提 R2'
    put(k,role,'command or patch' if Path(path).name in opened else 'binding or in-process evidence',path,h)
    if i in (3295,3296,3479) or 4521<=i<=4545:raw(i)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release and C4524','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
print('Manual: previous V8 write stopped before files (C4508, C4511). New C4526 wrote C4534/4535 only. Pre-run draft C4527 not executed (C4528).')
print('Manual: no expected missing local file. Earlier refused generation retained. No site reads or commands, SSH entries or server observation.')
print('Manual: ordinary Python reads through declared pins, v6 reads per claims, pages_j.js reads only this turn. Capture ends before final collector hash, session save, scanner and report gate.')
for name,kind in [('audit_repair.py','工具'),('records/audit_repair.txt','前提 R4'),('records/premises_repair.tsv','前提 R4'),('HANDOFF_REPAIR_O.md','背景'),('CLAIMS_HANDOFF_REPAIR_O.txt','工具'),('records/gate_handoff_repair_o.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_repair.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
logs=raw(4544)
groups=['Q'+str(n) for n in range(1,6)]
ck('completed groups',[z for z in logs if re.fullmatch('Q[1-5] PASS',z)],[g+' PASS' for g in groups])
ck('terminal',logs[-3:],[ 'RESULT: PASS', 'after observed '+ref['4540'][1]+' expected '+ref['4540'][1], 'exit observed 0 expected 0'])
counts=[sum(' observed ' in ln and ' expected ' in ln for ln in logs[logs.index(g)+1:logs.index(g+' PASS')]) for g in groups]
print('observations within Q groups only',counts,'sum',sum(counts),'excluding outer pins')
print('RESULT: PASS')
