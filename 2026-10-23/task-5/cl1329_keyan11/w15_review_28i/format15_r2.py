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
 ],
 "1836": [
  "cl1329_keyan11/w15_review_28i/zero15_r2.py",
  "eb60ade52308f5ba04e6fcf5834472eb5989dcc28be9238b9cafb7c00e78155e"
 ],
 "1837": [
  "cl1329_keyan11/w15_review_28i/records/zero15_r2.txt",
  "39982631db367481fa7b59ca8e1c272e7fdcf85ad8013c884b5f15c6ed253007"
 ],
 "1838": [
  "cl1329_keyan11/w15_review_28i/W15_REVIEW_28I_r2.md",
  "90408b4bfd791567d7c0375b1af64eb5ce79a4f1e64b53b5a420af323e88affe"
 ],
 "1839": [
  "cl958_reviewer_tools_v6/r3/commit_gate.py",
  "784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,re,difflib
from collections import Counter
raw(1835)
raw(1839)
sys.path.insert(0,str((T/ref['1835'][0]).parent))
from review_rules import header, sentences, EXEMPT, PROSE_LITERAL, TOKEN, C_TAG, KINDS
source=raw(1803)
old=raw(1832)
new=raw(1838)
refused=raw(1833)
o=old.index(chr(96)*3+'claims')
n=new.index(chr(96)*3+'claims')
prose='\n'.join(new[:n])
ck('prior failure IDs',[s.split()[0] for s in refused if "UNKNOWN KIND 'value'" in s],['C1820','C1821','C1822','C1823'])
ck('prior types',header('\n'.join(old[:o])),[])
ck('new header',header(prose),['disclosure'])
ck('allowed','disclosure' in KINDS,True)
ck('literal header and action',new[3:5],['Action: none','Kind: disclosure'])
ck('only a note before claims',new[n-2].startswith('**修订说明。** '),True)
ck('same substantive body including tags',(new[:4]+new[5:n-2])==old[:o],True)
ck('preserved original declarations',new[n+1:n+len(old)-o-1]==old[o+1:-1],True)
for s in difflib.unified_diff(old,new,'W15_REVIEW_28I.md','W15_REVIEW_28I_r2.md',n=0,lineterm=''):
    print('diff',s)
def fields(s):
    return [x.strip() for x in s.split('|')]
defs=[fields(s) for s in new[n+1:-1]]
ids=[v[0] for v in defs]
ck('duplicates',len(ids)-len(set(ids)),0)
ck('all declarations used',sorted(set(ids)-set(C_TAG.findall(prose))),[])
ck('undeclared references',sorted(set(C_TAG.findall(prose))-set(ids)),[])
for k,kind,*tail in defs:
    if kind=='sha':
        p,h=ref[k[1:]]
        ck(k+' path+SHA',(tail==['T5\\'+p.replace('/','\\'),h]),True)
values={v[0]:v[2:] for v in defs if v[1]=='value'}
plan={'C1820':(11,541,'N1 08',7),'C1821':(19,447,'N2 06',4),
      'C1822':(21,550,'S0 行加替换行最大值',1),'C1823':(21,550,'S0 行加替换行最大值',5)}
ck('original four',sorted(values),sorted(plan))
for tag,(loc,row,key,column) in plan.items():
    path,nn,pattern,lit,direction,scope=values[tag]
    ck(tag+' same source',path,'T5\\'+ref['1803'][0].replace('/','\\'))
    ck(tag+' original line and mode',(int(nn),direction,scope),(row,'exact','single'))
    rex=re.compile(pattern)
    ck(tag+' capture count',rex.groups,1)
    ck(tag+' one exact string',rex.findall(source[row-1]),[lit])
    cells=fields(source[row-1].strip().strip('|'))
    ck(tag+' row and exact cell',(cells[0],cells[column]),(key,lit))
uses=Counter()
for index,line in enumerate(new[:n],1):
    for part in sentences(line):
        tags=set(C_TAG.findall(part))&set(values)
        numeric=EXEMPT.sub(' ',part)
        real=[s for s in PROSE_LITERAL.findall(numeric) if '.' in s or '%' in s or '％' in s or s.endswith('零')]
        if real or tags:
            ck('L'+str(index)+' literal set',real,[values[t][3] for t in sorted(tags)])
            ck('L'+str(index)+' tags per sentence',len(tags),1)
            for t in tags:
                uses[t]+=1
                ck(t+' location',index,plan[t][0])
                ck(t+' exact typography',part.count(' '+values[t][3]+' 毫米 ['+t+']'),1)
                ck(t+' token',sum(m.group()==values[t][3] for m in TOKEN.finditer(numeric)),1)
                ck(t+' same report and existing evidence',{'C1803','C1813'}<=set(C_TAG.findall(part)),True)
ck('value use counts',dict(uses),{k:1 for k in plan})
print('Integer/context crosswalk: IDs and all prose identical to the first document. Original report line numbers only.')
for loc,rows in {9:[376,391],11:[428,448,449,450,541,552],13:[167,177,180,214,229,428],15:[177,180,428],17:[376,391],19:[169,217,227,443,447,454],21:[214,224,543,550,552],25:[167,185,187,189,209,210,376,391]}.items():
    print('L',loc,'references',rows)
    ck('L'+str(loc)+' report anchor','[C1803]' in new[loc-1],True)
    ck('report lines exist L'+str(loc),all(source[j-1].strip() for j in rows),True)
ck('unrun N2 cited by owner and dispatch','07、08 未跑' in new[18] and '[C1802]' in new[18] and '[C1800]' in new[18],True)
print('Scope: types, same text, tag use, four literal sources and units. No new research or raw-data verification.')
print('RESULT: PASS')
