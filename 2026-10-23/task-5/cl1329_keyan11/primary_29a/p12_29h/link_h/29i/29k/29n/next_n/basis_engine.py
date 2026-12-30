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
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4317": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/verify_runtime.txt",
  "d80aa2ff1f60741790ea0e4bcb52ef1df1a4540eba52b8499caf6e5cd6670031"
 ],
 "4400": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "4401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "4402": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/zero_engine.py",
  "17021ec46eb6847a871274396d6285dfcdeec6325834e28f54754a09b24f5218"
 ],
 "4403": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/records/zero_engine.txt",
  "d4a32ad41979d048f80a03cb1366135fcc56438fddfcda2883829a0d87dcaa24"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4667": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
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
 "5806": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "5978": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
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
 "6071": [
  "cl_mainline_coord_resume_20261226/takeover/P12_JOINT_RUNTIME_29N.md",
  "d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"
 ],
 "6086": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/env02/records/accept.post",
  "a346f8a27829d4c894887b75daee1638e4d3ad2a97bb1290ef8104f7b7abe4cd"
 ],
 "6087": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/HANDOFF_F029_29M.md",
  "dd92ad30a369040fe1030e9f5993740f61a0734b37698134d33784cb24faeffd"
 ],
 "6088": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/CLAIMS_HANDOFF_F029_29M.txt",
  "0edd7bb814c20d0042f0840275de819d55a4e41421a4d05c3295aa220f6bddb8"
 ],
 "6137": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/HANDOFF_RUNTIME.md",
  "783912e2d5ac3926ae669cbcd544d015a16981f6af331976b061c116280513d9"
 ],
 "6138": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/CLAIMS_HANDOFF_RUNTIME.txt",
  "e662fb0130adfec5c2f4cabf70797c0c17b96bd88db8fb1c8abb5963806ca3d6"
 ],
 "6140": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/HANDOFF_RUNTIME_N.md",
  "8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a"
 ],
 "6141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/CLAIMS_HANDOFF_RUNTIME_N.txt",
  "9e27405a405ea408f3c9a1d9fd199a3ca08c72f42f68153fc89fdfb43ba3e9cc"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
v=pair(T/ref['4400'][0],ref['4400'][1],ref['4401'][1])
for k,(p,h) in ref.items():
    if int(k) in (4400,4401):continue
    if int(k) in (13,27,1800,4038,5012,5800,5806,5978,6071,6086,6087,6088,6137,6138,6140,6141):
        row,=[s for s in v if s.startswith('C'+k+' | ')]
        _,kind,path,z=row.split(' | ')
        ck('order binding '+k,[kind,path[3:].replace(chr(92),'/'),z],['sha',p,h])
    lines=pair(T/p,h,ref[str(int(k)+1)][1]) if int(k) in (6087,6137,6140,6045) else raw(k)
    if k in ('6140','6087','4513','4120','4774','4835'):
        for i,s in enumerate(lines,1):
            if k in ('6140','6087') and s.startswith('```claims'):break
            if k=='4120' and i<160:continue
            if k=='4774' and i<118:continue
            if k=='4835' and i<164:continue
            print('basis',k,i,s)
print('RESULT: PASS')
