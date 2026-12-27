"""Regenerate only the review projections. No issuer, no credentials, no deployment."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
root=identify('B19').parents[1]
x=identify('Y13')
m=doc('B21')
orig=ast.literal_eval(ast.parse(x.read_text('utf8')).body[0].value)
ind=ast.literal_eval(next(t.value for t in ast.parse(identify('Y14').read_text('utf8')).body if isinstance(t,ast.Assign) and t.targets[0].id=='CODE_FILES'))
assert list(ind)==[s.split()[1] for s in m]
changes=[('system','field','previous','draft','rule')]
a='/home/thsxw/cl788/wf1206/'
b='/home/thsxw/cl788/wf1302b/'
for k in ['B23','B24','B25']:
    rec=json.loads(identify(k).read_bytes())
    seed=rec['system']
    d=orig[seed]
    assert d=={j:v for j,v in rec.items() if j!='code'}
    for obj,f in ((d,'run_root'),(d['labels'],'release_path'),(d['labels'],'unlock_path')):
        new=once(obj[f],a,b)
        changes.append((seed,f,obj[f],new,'review path only'))
        obj[f]=new
    changes.append((seed,'unlock_sha256',d['labels']['unlock_sha256'],'UNBOUND','must come from an accepted exact grant; never copy authorization implicitly'))
    d['labels']['unlock_sha256']='UNBOUND'
source=x.read_text('utf8')
draft='EXPECTED = '+repr(orig)+'\n' + source.split('\n',1)[1]
put('site/b/cl449/realbind.py',draft)
ast.parse(draft)
put('site/realbind.local.diff',delta(source,draft,'cl449/realbind.py'))
table('site/realbind_fields.tsv',changes)
rows=[('line','component','old_sha256','source','draft_sha256','status')]
manifest=[]
for i,l in enumerate(m,1):
    h,name=l.split()
    p=identify('B06') if i==5 else root/name
    assert h==sha(p)
    for k in ['B23','B24','B25']:
        assert json.loads(identify(k).read_bytes())['code'][name]==h
    new=E/'site/b'/name
    val=sha(new) if new.exists() else h
    manifest.append(f'{val}  {name}\n')
    rows.append((i,name,h,str(p),val,'draft, regenerate on final unlock' if i==7 else ('changed' if val!=h else 'same, reverify on placement')))
assert len(rows)==44
assert [v[0] for v in rows[1:] if v[2]!=v[4]]==[5,7,43]
table('site/CODE43_r2.tsv',rows)
put('site/MANIFEST_REVIEW_ONLY.txt',''.join(manifest))
print('43 members, changed 5,7,43. Draft only',sha(E/'site/MANIFEST_REVIEW_ONLY.txt'))
