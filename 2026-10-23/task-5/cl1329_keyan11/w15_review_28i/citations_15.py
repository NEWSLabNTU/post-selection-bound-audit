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
 "1800": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_W15_REVIEW_28I.md",
  "dc3e498a16b13d036d094b4242c5270069a9462e7ac13e6431f317019c5a5a6d"
 ],
 "1801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_W15_REVIEW_28I.txt",
  "4b50d0a4ce6b20e0a836966d4afe8e515fbdf0b3952fafdc0dca100eb285e543"
 ],
 "1802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_28i_q3.txt",
  "777eda860d281b9c705f454a67a2ae19b9fd710b5a8bc9f2504e3b6a30993497"
 ],
 "1803": [
  "cl1329_keyan11/REPORT_TOTAL_KEYAN11_20261221.md",
  "90771f918118cf7be1aaa396a1963f2995a6ec4ea894ce9df1e5bad84ef39529"
 ],
 "1804": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1805": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "1806": [
  "cl1329_keyan11/w15_review_28i/zero_15.py",
  "8cf11c8cbb6bb8816780d54ca4cfa1e4236fb36eb6f280e45747d7b9a2f66883"
 ],
 "1807": [
  "cl1329_keyan11/w15_review_28i/records/zero_15.txt",
  "b7a4bcdcb3fb9e11b053a88bc487fc52b81150dee66a159c785adab58e8819bd"
 ],
 "1808": [
  "cl1329_keyan11/w15_review_28i/source_15.py",
  "04e408cc595bf0d4002c1c91369710c8587c69a7018bede7884b6850d148f9e7"
 ],
 "1809": [
  "cl1329_keyan11/w15_review_28i/records/source_15.txt",
  "ea5719a06dff6f403737db22675caacc5c3b72f9ccca09416f5025804890a36c"
 ],
 "1810": [
  "cl1329_keyan11/w15_review_28i/gate_i.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1811": [
  "cl1329_keyan11/w15_review_28i/pages_15.js",
  "b5a9a1ada681794c72086df745756bb4c4d90ac2c62db782987424b96c6042f8"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re
rows=raw(1803)
for i in [169,181,185,189,208,214,216,224,225,229,376,391,443,447,448,449,450,454,535,539,540,541,543,549,550,552]:
    print('report',i,rows[i-1])
for i,pattern,want in [(541,r'\s(1\.95)\s','1.95'),(447,r'\s(0\.7437)\s','0.7437'),
                        (550,r'\s(0\.201)\s','0.201'),(550,r'\s(255\.4)\s','255.4')]:
    ck('report line '+str(i),re.findall(pattern,rows[i-1]),[want])
print('RESULT: PASS')
