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
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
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
import re
v=pair(T/ref['4300'][0],ref['4300'][1],ref['4301'][1])
for k,(path,h) in ref.items():
    if int(k) in (4300,4301):continue
    if int(k) in (13,27,1800,4038) or 5000<int(k)<6100:
        row,=[s for s in v if s.startswith('C'+k+' | ')]
        _,kind,p,z=row.split(' | ')
        ck('dispatch '+k,[kind,p[3:].replace(chr(92),'/'),z],['sha',path,h])
    lines=raw(k)
    if int(k)==6045:pair(T/path,h,ref['6046'][1])
    if int(k) in (6044,6054,5012,6055,5800):
        for i,s in enumerate(lines,1):
            if int(k)==5012 and ' | ' in s and not re.search(r'\.(py|sh|md) ',s):continue
            if int(k)==6055 and not re.search(r'mem|rss|cpu|limit|cap|elapsed|wall|timeout|budget|MiB|GiB|thread|seconds',s,re.I):continue
            print('admin',k,i,s)
print('RESULT: PASS')
