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
 ],
 "1812": [
  "cl1329_keyan11/w15_review_28i/citations_15.py",
  "f207ac76594f9ffeb314316746dd3c3cc4b91652669c3984f5df312edad33a26"
 ],
 "1813": [
  "cl1329_keyan11/w15_review_28i/records/citations_15.txt",
  "2ef343bbe5a63d2a2141ff2cd77a4d0b1d8e2a913abb8134b1060c760a7ac870"
 ],
 "1814": [
  "cl1329_keyan11/w15_review_28i/records/session_15.json",
  "29e56664c543134884e7a598e8237772e945290d7b08f12a95df843275b95eb4"
 ],
 "1815": [
  "cl1329_keyan11/w15_review_28i/audit_15.py",
  "74a1460865db45a8d38c3214602944982d58e00bb870181e3aa5a84ad4bf27f4"
 ],
 "1816": [
  "cl1329_keyan11/w15_review_28i/records/audit_15.txt",
  "beb5b01fc1a4aeadd5b6ea388dc64f4f154e6bef25fd068c0a67f1131822138c"
 ],
 "1830": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_W15_VALUE_KIND_28I.md",
  "4ff399c1207e39664149a6d792714d487baa95bea4c21959cc1229ae6fbeebd0"
 ],
 "1831": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_W15_VALUE_KIND_28I.txt",
  "ca9abd31bbcf313df0b1207ebbfa9179c6b3e99b5b241a832e3db74976b65838"
 ],
 "1832": [
  "cl1329_keyan11/w15_review_28i/W15_REVIEW_28I.md",
  "171c9d9e07a09e4e46a07c255748f4997b717e8fd89931f5ffed3d5913558585"
 ],
 "1833": [
  "cl1329_keyan11/w15_review_28i/CLAIMS_W15_REVIEW_28I.txt",
  "8fec77f4fdcb1c4257199171f9d10f573c86e91b297a99daad95be372596da16"
 ],
 "1834": [
  "cl1329_keyan11/w15_review_28i/records/gate_15.txt",
  "8eb0fff95c72baabe8d0c3e4fa34faa85c274e95ab584d9807d483f1873f14e2"
 ],
 "1835": [
  "cl958_reviewer_tools_v6/r3/review_rules.py",
  "1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
print('\n'.join(doc(1830)))
print('\n'.join(doc(1800)))
raw(1804)
raw(1805)
draft=raw(1832)
refusal=raw(1833)
ck('prior retained',refusal[-1],'RESULT: REFUSE')
ck('prior binding',refusal[1],'draft sha256 after fill: '+ref['1832'][1])
for s in raw(1834):
    if 'UNKNOWN KIND' in s: print(s)
rules=raw(1835)
for i,x in enumerate(rules,1):
    if 'def ' in x or 'Kind:' in x:print(i,x)
print('RESULT: PASS')
