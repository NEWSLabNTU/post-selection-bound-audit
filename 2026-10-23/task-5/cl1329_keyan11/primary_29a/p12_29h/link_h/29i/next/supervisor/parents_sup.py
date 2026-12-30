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
 "3228": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "3307": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "3382": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py",
  "d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065"
 ],
 "3383": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/rebuild_s0_29i.py",
  "79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3"
 ],
 "3384": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/adapters.py",
  "3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481"
 ],
 "3385": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_parent_s0_29i.py",
  "bdac8bcf33b0d79e572e8c4e695100b876ac469686a0f57d08f7fb911a002100"
 ],
 "3386": [
  "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/features.py",
  "3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"
 ],
 "3387": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_parent_29i.py",
  "35503c677dbbabbc54726e10d77cf5123ea57123d1c08bb005e67f26131a3d7f"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

for n in (3382,3383,3384,3385,3386,3387,3228,3307):
    for j,s in enumerate(raw(n),1):
        if n in (3385,3387) or (n in (3382,3383) and (s.startswith(('import ','from ','class ','def ')) or 'version' in s)) or (n==3228 and (s.startswith('def ') or 'downstream' in s)) or (n==3307 and 25<=j<=34):
            print(n,j,s)
print('RESULT: PASS')
