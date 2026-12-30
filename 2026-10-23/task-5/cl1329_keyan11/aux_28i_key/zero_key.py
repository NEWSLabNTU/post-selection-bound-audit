from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "1700": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PAIRING_AND_KEY_28I_R2.md",
  "51a33c3dcd6e2d7031215df697a885a1aad270d94292f06e1f76c10a806d5746"
 ],
 "1701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PAIRING_AND_KEY_28I_R2.txt",
  "00e8f56a17aa680fb45d52da075b522e43e70ad300896c1cfcdca9ea49e02c65"
 ],
 "1702": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_28I.md",
  "545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7"
 ],
 "1703": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_28I.txt",
  "6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c"
 ],
 "1704": [
  "cl1329_keyan11/aux_28i/HANDOFF_AUX_I.md",
  "5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479"
 ],
 "1705": [
  "cl1329_keyan11/aux_28i/CLAIMS_HANDOFF_AUX_I.txt",
  "45efb737a9262cf8b95aeb7c77241ba0fc62a7b1f1ae9826bf675caeb00b1e0f"
 ],
 "1706": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1707": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_aux_28i.json",
  "86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311"
 ],
 "1708": [
  "cl1329_keyan11/aux_28i/PLAN_AUX_I.md",
  "2ac7051c5b03c18ff8d2dbee9ca5e351b430672c6dc1dfcda0faaf42eab965e9"
 ],
 "1709": [
  "cl1329_keyan11/aux_28i/CLAIMS_PLAN_AUX_I.txt",
  "e8af02573be5e384d12d5b272c1c0a0079bcc554a76f588974f55730a3f71c80"
 ],
 "1710": [
  "cl1329_keyan11/aux_28i/records/verify_i.txt",
  "7f42468237739b2167180be50415fccf9a016e51933e0b6831b68a52fe49866b"
 ],
 "1711": [
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
new=doc(1700)
for i,line in enumerate(new,1):
    if i<=5 or '科研（11）' in line or '复合键' in line or 'aux_28i_key' in line or line.startswith('C313'):print('order',i,line)
for k in [1702,1704,1708]:
    data=doc(k)
    for i,line in enumerate(data,1):
        if 'A25' in line or 'GProof' in line or 'prior_g' in line:print(k,i,line)
for k in [1706,1707,1710,1711]:
    data=raw(k)
    if k==1710:ck('historical test only',data[-3],'RESULT: PASS')
    if k==1711:
        for i,line in enumerate(data,1):
            if i<=65 or 124<=i<=186:print(k,i,line)
print('RESULT: PASS')
