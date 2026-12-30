from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
R=D/'records'
ref={
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "4140": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py",
  "520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e"
 ],
 "4157": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/fit_n_final.py",
  "966450f9ad7fb272a13ad4eaf6d69b4081f7f83d6148c1c05d6ebe00f6172b30"
 ],
 "4171": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/records/verify_n_r2.txt",
  "8da5d99366e9dc1fe6cfbb9bc76a5c52c4fe5470a286e0fc0662fb7d098ae3ad"
 ]
}
for k,i,j in [(4171,-13,None),(4157,49,74),(4140,0,10),(4140,196,211),(4038,9,10),(4100,9,10)]:
    p=T/ref[str(k)][0]
    print(p.name,i,j)
    for x in p.read_text(encoding='utf-8-sig').splitlines()[i:j]:
        print(x if k!=4038 else x[:145])
