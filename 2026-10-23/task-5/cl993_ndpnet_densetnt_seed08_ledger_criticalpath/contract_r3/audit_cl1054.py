from pathlib import Path
from hashlib import sha256
import json
spec=json.loads(r'''{"checks":[["H-1","M",119,"never waives a T3 or T4 access requirement","waives a T3 access requirement for other passers","A04 / review 24"],["H-2","M",73,"withhold both item 9 and item 10 interpretations","withhold only item 10 interpretations","A04 231 / review 32"],["H-3","M",103,"before any T3 access","after T3 access, before scoring","A04 557 / review 38"],["H-3","R",12,"\u5728\u6253\u5f00\u672c\u9897\u566a\u58f0\u8bfb\u53d6\u524d","\u5728\u8bc4\u5206\u524d\uff0c\u65e0\u987b\u5148\u6838\u8bbf\u95ee","Contract T3 / review 38"],["H-4","M",104,"it changes no other gate","it can bypass usability","Owner sequence / review 42"],["H-4","R",12,"\u4e0d\u514d\u5176\u4f59\u4efb\u4f55\u95e8","\u53ef\u4ee5\u514d\u5176\u5b83\u95e8","Contract T4 / review 42"],["H-5","M",102,"only for pairs of events that occurred","also for events that did not occur","Review 46"],["H-5","R",14,"\u4ec5\u5f53\u6bd4\u8f83\u7684\u53cc\u65b9\u90fd\u53d1\u751f\u65f6","\u4e5f\u628a\u672a\u6267\u884c\u6807\u6210\u665a\u4e8e","Contract T2 / review 46"],["H-6","R",11,"\u53e6\u5916\u8981\u6c42\u4e8b\u524d\u5165\u8d26\u7684\u51b3\u5b9a","\u4e8b\u524d\u540e\u5907\u53d6\u4ee3\u4ea7\u54c1\u9a8c\u6536","Contract E8 / review 50"],["H-6","R",13,"\u4e0d\u7b49\u7b2c\u4e09\u9897","\u4ecd\u7b49\u7b2c\u4e09\u9897","Contract E8 / review 50"],["H-7","M",103,"adaptations specified by this contract","verbatim owner registration","Review 54\u201357"],["H-8","M",1,"r3 candidate","r3 frozen","Review 59\u201363"],["H-8","R",1,"r3 companion candidate","r3 companion frozen","Review 59\u201363"],["H-9","M",76,"Before releasing a model\u2019s first main read","After releasing a model\u2019s first main read","Owner 23:29 / review 147"]],"M":[1,7,9,73,76,84,102,103,104,119],"R":[1,11,12,13,14]}''')
q=[('M','WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md','WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md'),('R','R1_READER_SPEC_CANDIDATE_CL1049_R2.md','R1_READER_SPEC_CANDIDATE_CL1054.md')]
D={}
for k,a,b in q:
 old=Path(a).read_text(encoding='utf8').splitlines()
 new=Path(b).read_text(encoding='utf8').splitlines()
 L=old.index(chr(96)*3+'claims'); assert new.index(chr(96)*3+'claims')==L
 seen=[i for i,(v,w) in enumerate(zip(old[:L],new[:L]),1) if v!=w]
 print(k,'changed lines observed',seen,'expected',spec[k]); assert seen==spec[k]
 assert not any('[C449]' in l for l in new[:L])
 D[k]=new
for h,k,n,good,bad,src in spec['checks']:
 v=D[k][n-1]; ok=good in v; rejected=good not in v.replace(good,bad,1)
 print(h,k,n,'observed',ok,rejected,'expected True True', 'source',src)
 assert ok and rejected
checks=[('H1 T3 unchanged exact set',103,'require the exact four T2 reading-subset products for each registered seed'),('H2 original T',73,'original T uses T1 records alone'),('H3 keys',103,'only saved, permitted keys and scalars'),('H4 gate',104,'its own nonempty, named, sealed curve scope'),('H8 no completed declaration',9,'The freeze record will identify'),('H9 scope',76,'not for freezing this text')]
for prop,n,w in checks:
 ok=w in D['M'][n-1];print(prop,'observed',ok,'expected True');assert ok
print('CL1054_SCOPE_AND_TEXT_PASS')
