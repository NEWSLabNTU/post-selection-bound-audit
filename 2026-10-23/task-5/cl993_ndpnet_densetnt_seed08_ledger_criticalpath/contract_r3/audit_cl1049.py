from pathlib import Path
from hashlib import sha256
pairs=[('WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md','WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md',[7,11,61,71,73,84,101,102,103,104,107]),('R1_READER_SPEC_CANDIDATE_CL1043.md','R1_READER_SPEC_CANDIDATE_CL1049_R2.md',[9,11,12,13])]
L=[]
for x,y,exp in pairs:
 a=Path(x).read_text(encoding='utf8').splitlines(); b=Path(y).read_text(encoding='utf8').splitlines(); L.append(b)
 n=a.index(chr(96)*3+'claims'); assert b.index(chr(96)*3+'claims')==n
 obs=[i for i,(p,q) in enumerate(zip(a[:n],b[:n]),1) if p!=q]
 print(y,'observed',obs,'expected',exp); assert obs==exp
 claims=lambda z:{v.split(' | ',1)[0]:v for v in z[n+1:-1]}
 f,g=claims(a),claims(b)
 obs=sorted(k for k in f if f[k]!=g.get(k)); exp=['C320','C327','C328'] if len(L)==1 else []
 print('original bindings changed',obs,'expected',exp); assert obs==exp
checks=[
 ('G1',0,103,'Only a seed that passed'),('G2',0,104,'own authorized noise read succeeds'),('G3',0,103,'exact four T2 reading-subset products'),('G4',0,102,'never average a subset'),('G5',0,73,'suppresses every item 10 sentence'),('G6',0,61,'first matching state in A'),('G7',1,13,'\u53ea\u7528\u7b7e\u6536\u7684\u4e3b\u4ea7\u7269'),('G8',1,9,'\u4e0d\u68c0\u548c\u4e3a\u4e00'),('G9',1,12,'\u5404\u6838\u672c\u9636\u6bb5\u9002\u7528'),('G10',1,12,'\u7528\u5408\u540c K31 \u53e5\u5f0f'),('F3',0,107,'\u4e0d\u662f\u66f2\u7ebf\u5bf9\u5e94\u6570'),('F4',0,84,'not part of registered wording'),('F5',0,7,'This r3 candidate is verified with reviewer tools v6')]
for k,i,n,x in checks:
 line=L[i][n-1]; result=(x in line,x in line.replace(x,'[removed single clause]',1))
 print(k,'line',n,'observed',result,'expected (True, False)'); assert result==(True,False)
for k,x in [('C320',r'\u039b = \{(0\.1)'),('C327',r'187 | \[(\.025),'),('C328',r'187 | , (\.975)\]')]:
 line=next(l for l in L[0] if l.startswith(k+' | ')); result=(x in line,x in line.replace(x,'[wrong binding]',1))
 print(k,'observed',result,'expected (True, False)'); assert result==(True,False)
print('CL1049_TEXT_SCOPE_PASS')
