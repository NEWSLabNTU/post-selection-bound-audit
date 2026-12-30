from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[22]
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
 "5304": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/FILES.json",
  "4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952"
 ],
 "5305": [
  "cl1329_keyan11/ndp_s5_port/l241/build241.py",
  "b2b4948338e0e07d5a076a8097fe338601b7c4dcf6a8a2c71f8e3e561e931272"
 ],
 "5306": [
  "cl1329_keyan11/ndp_s5_port/l241/build_p01_run01.txt",
  "e8201f2325ebbb89a1e56f738406b75d8019a7da068a80138935453a5caa4417"
 ],
 "5307": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_SHA256SUMS.txt",
  "f6cdd5a0548677d56e652eaf97fd1da0ceb2278e14b8d53302d2ecdca83ebbb9"
 ],
 "5308": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh",
  "b2ca7d557d96c5af2b7490803a0bb90bc42bb1553f5236c61f62be030860e20d"
 ],
 "5309": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_call01.txt",
  "0f309b09eec89045f183dc234eae0125d0d1a369e88ebb96193df1cb8ec4d76d"
 ],
 "5310": [
  "cl1329_keyan11/ndp_s5_port/l241/p01b_call01.txt",
  "ab0c23262fa2565ce6c08f8bbdb76d7036880801071d2f924abf90d1065e86ef"
 ],
 "5311": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01b.sh",
  "4e86e2ff17cf38f997b8ce7889876a4b8c349145005a1c8c3ad0e6eda4aead02"
 ],
 "5314": [
  "cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md",
  "1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399"
 ],
 "5315": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt",
  "68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69"
 ],
 "7888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "7896": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/parent30.py",
  "25388e06669a5d84ef07cfba561617f8709fddd9a3a433f4f1178def9cb39da4"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
li=verified(5314,5315)
for n,s in enumerate(li,1):
    if ' | sha | ' in s:
        k,_,p,h=s.split(' | ')
        name=p.replace('\\','/').split('/')[-1]
        q=p[3:].replace('\\','/')
        print('cite',n,k,name)
        for c,(path,pin) in ref.items():
            if q==path:ck('held identity '+c,pin==h,True)
    elif ' | ' not in s: print('order',n,re.sub(r'(?i)(?:[a-z]:[\\/]|/(?:root|mnt|data|home|srv|opt|tmp)/)\S+|\b[a-f0-9]{32,}\b|(?:[\w.\-]+[\\/]){2,}[\w./\\\-]+','<held>',s))
print('RESULT: PASS')
