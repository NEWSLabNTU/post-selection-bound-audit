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
 "3318": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/gate_next.py",
  "2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16"
 ],
 "3365": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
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
 ],
 "3390": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py",
  "1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad"
 ],
 "3391": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/gate_sup.py",
  "2fe436de7dfc992158ec960021830ce28fcb53cc73cc80a092533d5ec27c5382"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

import csv,difflib
rows=list(csv.DictReader(raw(3365),delimiter='\t'))
def add(role,n):
    p,h=ref[str(n)]
    raw(n)
    rows.append(dict(role=role,id=str(n),source=p,sha256=h))
add('supervisor',3390)
for i in range(3382,3388):add('ab_owner_reference',i)
ck('unique files',len(set(row['source'] for row in rows)),len(rows))
dest=R/'runtime_sup.tsv'
with dest.open('x',encoding='utf-8',newline='') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow(('cell','role','id','source','sha256'))
    for row in rows:
        n=int(row['id'])
        role=row['role']
        which='both' if role in ('common','supervisor','wf_pinned_common') else 'Wayformer' if role=='wf_owner' else 'AutoBot'
        out.writerow((which,role,n,row['source'],row['sha256']))
        print(n,which,role)
diff=R/'added_sup.diff'
with diff.open('x',encoding='utf-8',newline='\n') as f:
    for a,b in ((None,3390),(3318,3391)):
        for line in difflib.unified_diff(raw(a) if a else [],raw(b),ref[str(a)][0] if a else '/dev/null',ref[str(b)][0],lineterm=''):
            print(line,file=f)
for p in (dest,diff):print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')
