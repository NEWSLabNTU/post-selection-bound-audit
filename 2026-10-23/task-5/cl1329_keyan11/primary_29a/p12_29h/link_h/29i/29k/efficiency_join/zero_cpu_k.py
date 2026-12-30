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
 "3202": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3573": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 "3578": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/plane_29d.py",
  "686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2"
 ],
 "3579": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/reduce_29g.py",
  "b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f"
 ],
 "3580": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/paired_h.py",
  "eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2"
 ],
 "3600": [
  "cl_mainline_coord_resume_20261226/takeover/P12_CPU_PLAN_29K.md",
  "e8f50769d2b4f58bc16b031744bf06cb81ddfdd509961aa2f3edfeb50b8dcad8"
 ],
 "3601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_CPU_PLAN_29K.txt",
  "5651a9afc4cceac10e68cb2e8c9c0a55cf4771abaf111261297f71ed891d1f43"
 ],
 "3602": [
  "cl_mainline_coord_resume_20261226/takeover/p12_projection_k/plane_29d.py",
  "a8791fe865c4a3e27586d922af867e190723dbda6f94809a855957a72baf4c24"
 ],
 "3603": [
  "cl_mainline_coord_resume_20261226/takeover/p12_projection_k/HANDOFF_P12_PROJECTION_PC.md",
  "b99c09fe25ac955f831fdf9f1d80b8921e74bd6d18520dee071dd70ff57478b7"
 ],
 "3604": [
  "cl_mainline_coord_resume_20261226/takeover/p12_projection_k/CLAIMS_HANDOFF_P12_PROJECTION_PC.txt",
  "153f5e628cabf16bfb1d659d799f9660524c5692d2d45e0f683d1687ad01de5c"
 ],
 "3605": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/HANDOFF_JOIN_29K.md",
  "608376765ba165d097819e1a2f77039141b39a97b52ae65b0ba82dce69756710"
 ],
 "3606": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/CLAIMS_HANDOFF_JOIN_29K.txt",
  "058180febe7525ae1d716c95bb6f41d837d2d61764b801670d256169bb59f0c6"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for k in (3600,3202,3519,3603,3605,3602,3578,3579,3580,3573,3233,3248,3286):
    if k in (3600,3603,3605):
        p,h=ref[str(k)]
        s=pair(T/p,h,ref[str(k+1)][1])
        for j,line in enumerate(s,1):
            if line.startswith('```claims'):break
            print(k,j,line)
    else:s=raw(k)
print('RESULT: PASS')
