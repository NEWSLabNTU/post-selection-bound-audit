from pathlib import Path
import hashlib,sys
t=Path("cl_mainline_coord_resume_20261226/takeover")
d=Path(__file__).resolve().parent
base=Path(__file__).stem
o=(d/'records'/(base+'.txt')).open('x',encoding='utf8')
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,file=o,flush=True)
    if a!=b: raise SystemExit(2)
def src(path,h):
    data=path.read_bytes()
    ck(path.name,hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
docname='DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md'
paper=t/docname
pt=src(paper,'5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde')
items={}
for raw in pt.splitlines():
    if ' | sha | T5\\' not in raw: continue
    i,tag,p,h=raw.split(' | ')
    items[i]=Path(p[3:]),h
ck('claim identifiers',sorted(items),sorted('C13 C1800 C1812 C1813 C1814 C1815 C1816 C1817 C1818 C1819 C1922 C1923 C1996 C1997 C2003 C2310 C2311 C2591 C2592 C27 C2700'.split()))
for i,(p,h) in items.items():
    ck(i,hashlib.sha256(p.read_bytes()).hexdigest(),h)
for i in (1812,1814,1816,1818,1922,1996,2310,2591):
    a=items['C'+str(i)]
    b=items['C'+str(i+1)][0]
    r=b.read_text('utf-8-sig')
    ck(str(i)+' status',r.strip().splitlines()[-1],'RESULT: PASS')
    ck(str(i)+' paired',a[1] in r.lower(),True)
g=Path('cl958_reviewer_tools_v6/r3')
for name,h in [('README_v6.md','71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9'),('gate_all.py','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505'),('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb')]:
    ck(name,hashlib.sha256((g/name).read_bytes()).hexdigest(),h)
print('21 named references, 8 document pairs, four named tool references')
