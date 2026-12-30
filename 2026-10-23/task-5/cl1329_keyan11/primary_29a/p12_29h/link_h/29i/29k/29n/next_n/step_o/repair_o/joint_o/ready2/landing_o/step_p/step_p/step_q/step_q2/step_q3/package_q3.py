from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[17]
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
 "5114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "5144": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5145": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "5146": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/CALL_Q3.txt",
  "7e687af5fea688d03a67d8744b424336a56956ec39d94eb1801a052f977e6b03"
 ],
 "5147": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/verify_q3.py",
  "4c566a990c303ef2a304f8e7ad79aa43b3d4caefea66792df5215f80a9801929"
 ],
 "5148": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/PLAN_Q3.md",
  "0b71b34003d54d50379aa66ad7e63b35762aa505be042a384faf71c100a47458"
 ],
 "5149": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/CLAIMS_PLAN_Q3.txt",
  "df9e43f6674f7cf84e5b39da93df061e474f6cab5c1f79d8fb51a731bc57d30f"
 ],
 "5151": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/records/verify_q3.txt",
  "026ed269cde40ee84e658872b85bc1cf463ea0cb7f983eb11f8362485c0fd014"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import zipfile,re
pair(T/ref['5148'][0],ref['5148'][1],ref['5149'][1])
rows=raw(5151)
end=ref['5147'][1]
ck('frozen',rows[0],'before observed '+end+' expected '+end)
ck('exit',rows[-3:],['RESULT: PASS','after observed '+end+' expected '+end,'exit observed 0 expected 0'])
ck('sections',[r[:3] for r in rows if re.match(r'^Q3\d ',r)],['Q31','Q32','Q33','Q34','Q35'])
ck('expected refusals',len([r for r in rows if re.search(r'observed (\w+Error) expected \1$',r)]),15)
note=raw(5146)
src={}
for k in ('5145','5144','5114'):
    path,h=ref[k]
    p=T/path
    ck('in call',note.count(p.name+' '+h),1)
    src[p.name]=p.read_bytes()
    ck('input '+p.name,hashlib.sha256(src[p.name]).hexdigest(),h)
out=D/'ONLY_CODE_Q3.zip'
ck('new slot',out.exists(),False)
with zipfile.ZipFile(out,'x',compression=zipfile.ZIP_STORED) as z:
    for name,body in src.items():
        z.writestr(zipfile.ZipInfo(name),body)
with zipfile.ZipFile(out,'r') as z:
    ck('only signed candidates',z.namelist(),['service_q3.py','worker_q3.py','deploy_q2.py'])
    for n,b in src.items():
        ck('length '+n,len(z.read(n)),len(b))
        ck('byte-for-byte '+n,z.read(n)==b,True)
print('total',sum(map(len,src.values())))
for file in [out,R/'offline_q3.journal',R/'piece_q3.dat']:
    print('artifact',file.name,hashlib.sha256(file.read_bytes()).hexdigest())
print('RESULT: PASS')
