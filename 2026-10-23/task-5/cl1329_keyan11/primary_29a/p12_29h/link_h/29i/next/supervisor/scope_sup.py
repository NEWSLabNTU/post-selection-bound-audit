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
 "3307": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "3325": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/wait_next.txt",
  "2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322"
 ],
 "3365": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "3379": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_LIVE_AND_S0_29I.md",
  "7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

for n in (3379,3307):
    for j,s in enumerate(raw(n),1):
        if n==3307 and not (s.startswith(('def ','class ','import ','from ','    def '))):continue
        if n==3379 and ' | sha | ' in s and '.py |' not in s:continue
        print(n,j,s)
import csv,ast,platform,importlib.metadata as meta
print('python',platform.python_version(),{s:meta.version(s) for s in ('numpy','scipy','psutil')})
rows=list(csv.DictReader(raw(3365),delimiter='\t'))
print('roles',[(k,sum(r['role']==k for r in rows)) for k in dict.fromkeys(r['role'] for r in rows)])
for row in rows:
    ck('source only '+row['id'],Path(row['source']).suffix,'.py')
    lines=read(T/row['source'],row['sha256'])
    obj=ast.parse('\n'.join(lines))
    if row['role']=='ab_pure':continue
    print(row['id'],'import groups',sorted({(x.module or '.') if isinstance(x,ast.ImportFrom) else a.name for x in ast.walk(obj) if isinstance(x,(ast.Import,ast.ImportFrom)) for a in x.names}))
    for fn in obj.body:
        if isinstance(fn,(ast.FunctionDef,ast.ClassDef)) and any(t in fn.name.lower() for t in ('wait','supervis','custod','worker','child','launch','spawn')):
            print('boundary',row['id'],fn.name,fn.lineno)
for s in raw(3325):
    if s.startswith(('worker true exit','terminal before wait','changed exit')):print(s)
print('RESULT: PASS')
