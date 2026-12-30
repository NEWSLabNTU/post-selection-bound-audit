from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[10]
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
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "4544": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/verify_conversion.txt",
  "8c8a4c8a0047b88876c8c758e50d40494f0a26d6503f7cd513fcd398fc583a9f"
 ],
 "4545": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/USE_O.txt",
  "514da76d344f7c22f2d917e439a65ab21d1e8fdf638a099547aa51412398a3e5"
 ],
 "4550": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/HANDOFF_REPAIR_O.md",
  "4aab07d27a7a5af9f0dd838b059e2074310066d51de73b49f919953fd26d437c"
 ],
 "4551": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/CLAIMS_HANDOFF_REPAIR_O.txt",
  "1587099e31b63243324314d94ca5a3d4c98efd84f60252acec463f6e3444b9b8"
 ],
 "4553": [
  "cl_mainline_coord_resume_20261226/takeover/P09_JOIN_P12_ADMISSION_29O.md",
  "941485d5b9cf1d1cd0bb1289a1d9fdc15f8cce89b130094b708f9514cb365005"
 ],
 "4554": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_JOIN_P12_ADMISSION_29O.txt",
  "992c8d2e157851982a181418b91a7a8082ac34987cab62de03da721daf97c81a"
 ],
 "4555": [
  "cl_mainline_coord_resume_20261226/takeover/P12_EFFECTIVE_SPACE_29O.md",
  "2fdfe9997728743e55a8d17cfa358adf5c252551effb40b9ddb9331c22216ee8"
 ],
 "4556": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_EFFECTIVE_SPACE_29O.txt",
  "1e2ef38c1f808f47d06130a18de23dc527672c1d4a5c9616b36ab98b884047f2"
 ],
 "4557": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/zero_join_o.py",
  "bc23f3b4dd6f418a0fbfedda340a3105a826c6703035b81e036820d7c6a5be08"
 ],
 "4558": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/records/zero_join_o.txt",
  "45182e75293ecf54305a14945484958ebc763c837bb70567e05ee373768175ed"
 ],
 "4559": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/basis_joint.py",
  "8f89a7f5f08c788ef375fec6df5e81c9f3c8ab1179eea59366da6da5cdabc6b9"
 ],
 "4560": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/basis_joint.txt",
  "fa1a068fb82512c305a0cdbc2f4202300b7d3e043e8c285504121d8b4ffbb1fb"
 ],
 "4561": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/wire_basis.py",
  "4d973a312243bd44f12a62919c2efac13cb8b4e67fa164a9b48539b1dac84fc8"
 ],
 "4562": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/wire_basis.txt",
  "418d4201ae8b13b158cd93f96ef69be1da8f3fff16c0fa5b7cb203b2fca4b367"
 ],
 "4563": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "4564": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "4565": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/software.py",
  "cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82"
 ],
 "4566": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/control.py",
  "ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2"
 ],
 "4567": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/nd_control_basis.py",
  "546e42a2985284d40dcad20958a457d070ab24676d1a009f18cc19df165cf6d1"
 ],
 "4568": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/nd_control_basis.txt",
  "81830a884768358cf1ffd8311795101646645e45aefb2a843b8a564d9f8e193b"
 ],
 "4569": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SCOPE_JOINT_O.txt",
  "a001766c68bd411e20be332d67d2c0bf0f683110e254c9b39fb5cc76351ba4b8"
 ],
 "4570": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "4571": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "4572": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/shape_joint.py",
  "1b3e4328debc91d2241e756b710cf29db593f1f7a3f8e87c1b66b68a202cb9db"
 ],
 "4573": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/shape_joint.txt",
  "f4994bbbf90b0107153516e73becaac418f6a84e6817fdcc8bc71f96b32c2af9"
 ],
 "4574": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/check_joint.py",
  "c93e8312436554e9770949b840520be3ba375abb72a05e049a413120778eb7db"
 ],
 "4575": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/gate_joint.py",
  "659a113c8b062143f27ee16785d9bccf76363262dcd575352073d269577db52b"
 ],
 "4576": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PLAN_JOINT_O.md",
  "83d438caa9cadd37b922742f722fee14c32240f9541a300ff03b67152fb3709f"
 ],
 "4577": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/CLAIMS_PLAN_JOINT_O.txt",
  "da6989a7bb1e9b9c1bd132683b55d77d3d283abcc368bf9ef7c678202baf9397"
 ],
 "4578": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/gate_plan_joint.txt",
  "c44c328bc32b4d5807f68d1b8d9ee36d92a3680581d6a41de8a276abcbfa39da"
 ],
 "4579": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/check_joint.txt",
  "8902fb0a3a1571bc10cf668df26e36b41597620493b4d55da567e33c6deba50f"
 ],
 "4580": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt",
  "5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953"
 ],
 "4581": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/records/session_joint.json",
  "f6ba533569efc91bc29579fbeb21570ed979423fabb88b571a0f5cb86a769e4c"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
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
 "6340": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AUDIT_29O.md",
  "a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13"
 ],
 "6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "6425": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/HANDOFF_NDP_PREFLIGHT_29O.md",
  "7843a6dcd5cacbada595492b8ea180206c62ca3226816b88009df8c80e00cd71"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6435": [
  "cl_mainline_coord_resume_20261226/takeover/PACKAGE_CONTACT_29O.md",
  "e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca"
 ],
 "6438": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/HANDOFF_P12_O.md",
  "aca54cdfcd05a8f5597c3fb4eac49e8707ec4835ad114ad6de20b4f419aaa679"
 ],
 "6439": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/repair_o/CLAIMS_HANDOFF_P12_O.txt",
  "5e90348fdfdb8132907a37187dddfc2aa5bb36a550cca8f6025d181f878bd5a0"
 ],
 "6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "6481": [
  "cl_mainline_coord_resume_20261226/takeover/records/accept_cg_link_29o.txt",
  "6259826b338df1798fb447d3f46c5993193fffddb7be61adc3e8a267082f0ebc"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,json,re
rec=json.loads('\n'.join(raw(4581)))
ck('self thread',rec['id'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
ck('turns',rec['turns'],['01a2c07b-17b4-7d02-b64f-f689faa56bd2'])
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

ck('session events',len(all_items),45)
ck('first action','zero_join_o.py' in all_items[0]['command'],True)
ck('last action','pages_j.js' in all_items[-1]['command'],True)
for k,(path,h) in ref.items():
    i=int(k)
    if i in (3295,3296,3479,4557,4559,4561,4567,4572,4574,4575):role='工具'
    elif i in (13,27,1800,4038,4550,4551,4553,4554,4555,4556,4558,4560,4544,6481):role='前提 R1'
    elif i in (4569,4576,4577,4578,4579):role='前提 R3'
    elif i==4581:role='前提 R4'
    elif i in (4513,6439):role='背景'
    else:role='前提 R2'
    put(k,role,'command or patch' if Path(path).name in opened else 'binding or software',path,h)
    if i in (3295,3296,3479) or 4557<=i<=4580:raw(i)
for line in raw(27):
    if line.strip():
        name,h=line.split()
        if name in ('research-core','research-analysis'):
            put('07','前提 R1','release and C4558','C:/Users/12254/.codex/skills/'+name+'/SKILL.md',h)
print('Supplement: ordinary dependency reads per declared pins, parsing source as text or Python AST, old API pure calls, document claims and page collector. No original job or data.')
print('No missing expected PC file. Three parent pins absent from C4564 bill, checked by C4568. No deployment inspection or observation of site files.')
print('No SSH commands, log lines or site observation. Post-capture: collector readback, snapshot, audit and receipt only.')
for name,kind in [('audit_joint.py','工具'),('records/audit_joint.txt','前提 R4'),('records/premises_joint.tsv','前提 R4'),('HANDOFF_JOINT_O.md','背景'),('CLAIMS_HANDOFF_JOINT_O.txt','工具'),('records/gate_handoff_joint.txt','工具')]:
    put('tail',kind,'local only after capture',(D/name).relative_to(T),'see handoff or receipt')
q=R/'premises_joint.tsv'
with q.open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
print('premises',len(out)-1,hashlib.sha256(q.read_bytes()).hexdigest())
logs=raw(4579)
groups=['J'+str(n) for n in range(1,6)]
ck('completed groups',[z for z in logs if re.fullmatch('J[1-5] PASS',z)],[g+' PASS' for g in groups])
ck('terminal',logs[-3:],[ 'RESULT: PASS', 'after observed '+ref['4574'][1]+' expected '+ref['4574'][1], 'exit observed 0 expected 0'])
counts=[sum(' observed ' in ln and ' expected ' in ln for ln in logs[logs.index(g)+1:logs.index(g+' PASS')]) for g in groups]
print('observations within J groups only',counts,'sum',sum(counts),'excluding outer pins')
print('RESULT: PASS')
