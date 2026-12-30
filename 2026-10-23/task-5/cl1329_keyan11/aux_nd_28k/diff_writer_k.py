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
import difflib
x=read(R/'writer_k.js.txt','7749f178044c52f9baa50e1660abf5fbac65bc8af6d20ce2ff46d3f77df39b02')
y=read(D/'writer_k_e1.js','20f1a7932aac7eb6244a59cb1fb69f06a7b7879957a81ab19bcf4d1398c3f790')
print(*difflib.unified_diff(x,y,'records/writer_k.js.txt','writer_k_e1.js',n=0,lineterm=''),sep='\n')
ck('length',len(y),len(x))
ck('changed',[i for i,(a,b) in enumerate(zip(x,y),1) if a!=b],[2,24])
ck('name',y[1],x[1].replace('"scope_k.py"','"scope_k_e1.py"'))
ck('same character',y[23],x[23][:266]+r'\x60'+x[23][288:])
print('RESULT: PASS')
