from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3462": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/accept16.py",
  "2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484"
 ],
 "3463": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "3464": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/oracle16.py",
  "e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791"
 ],
 "3466": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/first16.txt",
  "6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f"
 ],
 "3467": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/launch16.txt",
  "daa5de7064d4ecf093bb109d4a666eab453e53a3edcfb9a3f8fe0e151c798bc7"
 ],
 "3468": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/PLAN_R16.tsv",
  "bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097"
 ],
 "3469": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/readback16_28b.txt",
  "bf97588ec15aa017fbd13ad2d5ec4273097d477994b2e5a068d7f68d54e65174"
 ],
 "3470": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/records/run28c.txt",
  "69761f61972aa408da1c8c846af898808087271c1db57c5dda2e50ced82ab729"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

for i in (3466,3467,3468,3469,3470):
    lines=raw(i)
    print('extent',i,len(lines))
    for j,s in enumerate(lines,1):
        if i==3468 or j<6 or j>len(lines)-6 or s.startswith(('P ','RESULT:','chains observed','plan ')):
            print(i,j,s[:1100])
    if i==3468:
        for k in (3248,3286,3462,3463,3464):
            p,h=ref[str(k)]
            ck('frozen '+Path(p).name,any(Path(p).name+'='+h in x for x in lines),True)
print('RESULT: PASS')
