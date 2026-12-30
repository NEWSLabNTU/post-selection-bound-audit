from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[16]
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
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "7306": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/issuer_q2.py",
  "352bd70ac54012129c383c59c02ef4422126de098c50cd16f7119e5af96ddef8"
 ],
 "7307": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/keeper_n.py",
  "8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a"
 ],
 "7309": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/control_q2.py",
  "2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef"
 ],
 "7310": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/owner_q2.py",
  "ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for k in ref:
    code=raw(k)
    print('BYTES',k,(T/ref[k][0]).stat().st_size)
    for i,line in enumerate(code,1):
        if k in ('7309','7310') or k=='1575' and i<90 or k=='1211' and ('runtime_n' in line or 'entry_n' in line) or k in ('7306','7307') and any(w in line for w in ('snapshot','from_parent','client','def lease','def counts','last=')):
            print(k,i,line)
print('RESULT: PASS')
