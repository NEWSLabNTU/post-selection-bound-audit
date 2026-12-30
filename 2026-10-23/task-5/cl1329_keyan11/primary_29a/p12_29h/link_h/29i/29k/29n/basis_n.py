from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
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
 "4100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "4101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "5556": [
  "cl_mainline_coord_resume_20261226/takeover/P12_NDP_DENSE_ADAPTERS_29M.md",
  "dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a"
 ],
 "5650": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/HANDOFF_NDP_P12_29M.md",
  "99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498"
 ],
 "5651": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/CLAIMS_HANDOFF_NDP_P12_29M.txt",
  "ad3eff1faa6b59c363361512c77392790bcbb11d11deed8ad89486b470ad15c9"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5803": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/HANDOFF_DENSE_P12_29M_INIT.md",
  "12e82dcce581ed1dabc4575c3a107718de4c62292fbf3e32867c6249cec97403"
 ],
 "5804": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/CLAIMS_HANDOFF_DENSE_P12_29M_INIT.txt",
  "d46b08c9f35c096aa37089ff33f307c8a6eedd4936ec3b1046a82071a33aae2f"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
v=pair(T/ref['4100'][0],ref['4100'][1],ref['4101'][1])
for i in (13,27,1800,4038,4513,5556,5650,5651,5800,5803,5804):
    j=str(i)
    line,=[l for l in v if l.startswith('C'+j+' | ')]
    _,kind,p,h=line.split(' | ')
    ck('binding '+j,(p[3:].replace(chr(92),'/'),h),tuple(ref[j]))
    if i in (5650,5803):pair(T/ref[j][0],h,ref[str(i+1)][1])
    else:raw(i)
print('RESULT: PASS')
