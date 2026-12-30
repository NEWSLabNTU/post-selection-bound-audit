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
import ast,re,html
files=[
 [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_REGISTER_20261228_r3.md",
  "7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r10.html",
  "8983347b742589d4fb9d4f8861f4a0d3115f4c12239586dc64501379b175b565"
 ]
]
def contents(i):
    p,h=files[i]
    b=(T/p).read_bytes()
    ck(p,hashlib.sha256(b).hexdigest(),h)
    return b
code=contents(0).decode('utf-8-sig')
contents(1)  # administrative registration, digest only
doc=contents(2).decode('utf-8-sig')
ids=('A09','A10','A11','A24','A25','A26','A27')
print('scope',ids)
def allowed(t):
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]*>',' ',t))).strip()
for key in ids:
    hits=[]
    for m in re.finditer(r'(?is)<tr\b[^>]*>\s*<t[dh]\b[^>]*>(?:\s|<[^>]*>)*'+key+r'(?!\d).*?</tr>',doc):
        hits.append((doc.count('\n',0,m.start())+1,allowed(m[0])))
    if not hits:
        for m in re.finditer(r"""(?:[\[\{]\s*(?:(?:['"]?(?:id|code|key)['"]?)\s*:\s*)?['"]|^|\|\s*)"""+key+r'(?!\d)',doc,re.M):
            t=re.split(r'(?:\r?\n|</tr>|</article>|[A-Z]\d\d\b)',doc[m.end():],maxsplit=1)[0]
            hits.append((doc.count('\n',0,m.start())+1,key+' '+allowed(t)[:480]))
    print(key,'row count observed',len(hits),'expected locate named row only')
    for line,t in hits[:3]:print('row',key,line,t[:700])
tree=ast.parse(code)
print('code lines',len(code.splitlines()))
for f in ast.walk(tree):
    if isinstance(f,(ast.FunctionDef,ast.ClassDef)):
        if not re.search(r'dense|mtr',f.name,re.I):print('function',f.lineno,f.end_lineno,f.name)
print('RESULT: PASS')
