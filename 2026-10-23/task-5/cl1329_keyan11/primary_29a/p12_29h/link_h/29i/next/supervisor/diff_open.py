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
 "3390": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py",
  "1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad"
 ],
 "3394": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_sup.tsv",
  "d6e513fd80cc0ad9fb77eceb40d0908b17ece22d3dd0531c4e8c7fd40d2c7a22"
 ],
 "3403": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/standin_sup.py",
  "f88c3d965875be22c141ce0bb0fded1b7fc73fd79a4a4816ab6998d6af34fd5b"
 ],
 "3409": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/audit_child.py",
  "140be58b6d9c200181addf94e0b60dd782b417c756464dceb30be81300dec9b9"
 ],
 "3415": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/editor_first.txt",
  "a018573e2712470745379d12e0ce68633f62926dbfcbe2d4eafc32008018204e"
 ],
 "3419": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/editor_fixed.js",
  "bdfb5ba86c41def66b647fb27d5c4639ef3e8f3a1ca1c692eeda4ff2e800de21"
 ],
 "3420": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "3421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/audit_child_open.py",
  "cb1a88ac50e50c72c55866711e74c5606f11b3a724ef45a109c504eff7eaf3c1"
 ],
 "3422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/standin_sup_open.py",
  "b653a4d3584690a610ffafef45229c375c1bdcb41fb194d3df4af2e4ac6e90e1"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)

import difflib
p=R/'open_order.diff'
with p.open('x',encoding='utf-8',newline='\n') as f:
    for a,b in ((3390,3420),(3409,3421),(3403,3422),(3415,3419)):
        x,y=raw(a),raw(b)
        if a==3415:x,y=x[7:8],y[1:2]
        for l in difflib.unified_diff(x,y,ref[str(a)][0],ref[str(b)][0],lineterm=''):
            print(l,file=f)
            if l.startswith(('+','-')):print(l)
        if a==3390:
            target=x.copy()
            target.insert(target.index('    report = {}'),"    admin = os.fdopen(fd, 'wb')")
            target[target.index("    with os.fdopen(fd, 'wb') as stream:")]="    with admin as stream:"
            ck('only stream order',target==y,True)
        if a in (3409,3403):
            ck('only module substitution',[s.replace('import supervise_p12 as s','import supervise_p12_open as s') for s in x]==y,True)
rows=raw(3394)
old='\t'.join(('both','supervisor','3390',*ref['3390']))
ck('old row',rows.count(old),1)
rows[rows.index(old)]='\t'.join(('both','supervisor','3420',*ref['3420']))
q=R/'runtime_open.tsv'
with q.open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(rows)+'\n')
for path in (p,q):print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
print('RESULT: PASS')
