"""28C. Compare public programme declarations only, not the referenced payloads.
No traversal, imports of others' code, log readers, actual input or output objects.
"""
from pathlib import Path
from hashlib import sha256
import re, json
pc=Path.cwd()
root=pc/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
A=root/'cl1308_dense_receive'
B=root/'cl1313_dense'
D=root/'cl1315_dense'
order=pc/'cl_mainline_coord_resume_20261226/takeover/AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md'

def need(prop,got,exp):
    print(prop, 'observed=',got,'expected=',exp,flush=True)
    if got!=exp:raise SystemExit(2)

def declarations(path):
    # Read the named public document, not targets of its claims.
    rows={}
    for n,raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(),1):
        fields=raw.split(" | ")
        if len(fields)==4 and fields[1]=="sha":
            rows[fields[0]]=(n,fields[2].replace("\\","/").split("/")[-1],fields[3])
    return rows

def ref(doc,claim,line,filename):
    n,leaf,pin=doc.get(claim,(None,None,None))
    need(claim+"."+filename+".reference",(n==line,leaf==filename,bool(re.fullmatch('[a-f0-9]{64}',pin or ''))),(True,True,True))
    return pin

def bound(path,pin,code):
    raw=path.read_bytes()
    need(code+'.bound',sha256(raw).hexdigest()==pin, True)
    return raw

def member(data,filename):
    vals=[v for k,v in data.items() if k.replace("\\","/").split("/")[-1]==filename]
    need(filename+'.single',len(vals)==1 and bool(re.fullmatch('[a-f0-9]{64}',vals[0])),True)
    return vals[0]

def link(name,*ids):
    # Only compare declared revisions. Report differences, do not infer that
    # either version ran. A different on-disk binding is checked above.
    print(name,'observed=',"same" if len(set(ids))==1 else "distinct",
          'expected=classify declarations, no execution verdict',flush=True)

r=declarations(order)
request=pc/'cl1307_keyan10/REQUEST_NEXT_CL1307_r2.md'
dot=pc/'cl1314_dot_takeover_20261217/PREFLIGHT_DT_B2_20261217.md'
status=D/'STATUS_CL1315_DENSE.md'
for doc,tag,ln in ((status,'C147',24),(request,'C295',43),(dot,'C296',44)):
    bound(doc,ref(r,tag,ln,doc.name),tag)
s=declarations(status)
q=declarations(request)
c=declarations(A/'HANDOFF_CL1308_r1.md')
d=declarations(B/'REPORT_CL1313_DENSE_r2.md')
ss=declarations(root/'dense_subset118/DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md')
zz=declarations(root/'dense_n2zero118/DELIVERY_CL1187_118_ZERO_N2_PACKAGE_20261214.md')
adm=declarations(D/'ADMISSION_CL1315_DENSE_r2.md')
beg=declarations(root/'cl1307_dense118/REVIEW_CL1307_118_r2.md')
man='MANIFEST.B1'
p8=ref(s,'C15',34,man)
p13=ref(s,'C19',38,man)
a=json.loads(bound(A/'B1_r2/package'/man,p8,'C15'))
b=json.loads(bound(B/'b1_conditional/package'/man,p13,'C19'))
link("V01.r2-declaration",p8,ref(c,'C09',34,man))
link("V02.conditional-declaration",p13,ref(d,'C23',42,man))
job='subset_job.sh'
link("V03.DD17-subset-script",ref(q,'C018',63,job),ref(ss,'C50',164,job),
     ref(beg,'C19',40,job),ref(d,'C39',58,job))
dd='n0_ledger_r4.py'
v4=ref(q,'C019',64,dd)
link("V04.DD01-old-main-vs-formal-declarations",v4,ref(ss,'C60',173,dd),
     ref(beg,'C18',39,dd),ref(adm,'C14',31,dd),member(a,dd),member(b,dd))
act='shared_actions.py'
link("V05.formal-enumerator",ref(q,'C021',66,act),ref(c,'C47',72,act),
     member(a,act),member(b,act))
v6=ref(ss,'C61',174,'n0_ledger_r6.py')
v7=ref(ss,'C62',175,'n0_ledger_r7.py')
link("V06.zero-N2-entry",v6,ref(zz,'C51',117,'n0_ledger_r6.py'))
link("V07.formal-r4-vs-positive-r7",v4,v7)
link("V08.zero-r6-vs-positive-r7",v6,v7)
link("V09.formal-r4-vs-zero-r6",v4,v6)
link("V10.formal-site",ref(q,'C017',62,'site118.py'),member(a,'site118.py'),member(b,'site118.py'))
print("ADMIN declarations only. No real execution, pairing or grant is inferred.")
