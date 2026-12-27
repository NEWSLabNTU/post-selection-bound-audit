from c22 import *
import ast,difflib
out=P/'b3/r2'
base=dt18/'AB.sha256'
assert h(base)=='fc962dd7c3194900d7c6e072e4841e6e88b11c4c49b71ea3cbf60f694a392cb1'
tree={}
diff=[]
def change(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
def overlay(name,src,body):
 ast.parse(body,feature_version=(3,10))
 path=out/name
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
 diff.extend(difflib.unified_diff(t(src).splitlines(True),body.splitlines(True),fromfile=str(src.relative_to(T)),tofile=name))
 return h(path)
for row in t(base).splitlines():
 d,n=row.split('  ')
 f=b22.parent/n
 assert h(f)==d and n not in tree
 a=t(f)
 if n=='bridge/controller.py':
    a=change(a,'need(Source(origin.Origin(cap), s, pipe).transfer() is True)','from .open22 import open_local\n                need(open_local(cap,s,pipe).transfer() is True)')
 elif n=='bridge/admission.py':
    a=change(a,"PINS={'B1_start':START_B1,", "from .anchors22 import MANIFEST\nfrom .lineage22 import OWNER, REQUEST\nPINS={'linked':MANIFEST,'linked_owner':OWNER,'linked_request':REQUEST,'B1_start':START_B1,")
 elif n=='bridge/transfer.py':
    a=change(a,"source_identity(self.footer['source'],self.s)","from .anchors22 import validate_family, verify_anchor\n        pin=self.cap.p['B1_closes']\n        validate_family(self.footer['source']['lineage'],pin)\n        verify_anchor(self.footer['source'],self.s,pin)")
 elif n=='bridge/reader.py':
    a=change(a,"source_identity(meta['source'],s)","from .anchors22 import validate_family, verify_anchor\n        pin=self.cap.p['B1_closes']\n        validate_family(meta['source']['lineage'],pin)\n        verify_anchor(meta['source'],s,pin)")
 elif n=='registry_ab.py':
    a=change(a,"c=e['closes'][k]","c=e['closes'][k]\n            need(c['family']==plan['B1_closes'] and c['outer_rc']==int(k=='20261006'))\n            need(c['outer_exit']==hashlib.sha256((str(c['outer_rc'])+'\\n').encode()).hexdigest())")
    if 'import hashlib' not in a:a=change(a,'class Registry:', 'import hashlib\nclass Registry:')
 tree[n]=d if a==t(f) else overlay('AB/'+n,f,a)
assert len(tree)==28
for f in [P/'plan07.py',*(P/'b3'/x for x in ('anchors22.py','lineage22.py','source22.py','open22.py'))]:
 n='bridge/'+f.name
 assert n not in tree
 ast.parse(t(f),feature_version=(3,10))
 tree[n]=h(f)
manifest=out/'AB.sha256'
with manifest.open('x',encoding='ascii',newline='\n') as f:
 for n,d in tree.items():f.write(d+'  '+n+'\n')
inp=dd/'cl1319_dense/AB_inputs19_r2.py'
site=dd/'cl1320_dense/site20.py'
assert h(inp)=='1a9140b52bc147f1d99b66e8d879b9750ad9a219143d504c47bd166385dc43c4' and h(site)=='bd0cb1a04ee1db2d16e7f748142436137104af2ab2e11d710a9fd2c929c9db90'
a=change(change(t(inp),h(base),h(manifest)),'len(files)==28','len(files)==33')
a=change(a,"for k,v in closes.items():","for k,v in closes.items():\n        need(v['family']==approved['B1_closes'] and v['outer_rc']==int(k=='20261006'))")
inputhash=overlay('AB_inputs22.py',inp,a)
a=change(change(t(site),h(inp),inputhash),'import AB_inputs19_r2 as inputs','import AB_inputs22 as inputs')
start=a.index('def anchor_pin(');end=a.index('@contextmanager',start)
a=a[:start]+"""def anchor_pin(g,ticket_bytes,start,end,records,verified,expected):
    # Independently certified evidence from the actual 06, 07 and 08 closes.
    from bridge.open22 import project
    local_role(A)
    return ident(project(g,verified,ticket_bytes,start,end,records,expected))

"""+a[end:]
a=change(a,'AB_inputs19_r2 and','AB_inputs22 and')
sitehash=overlay('site22.py',site,a)
with (out/'local.diff').open('x',encoding='utf8',newline='\n') as f:f.writelines(diff)
print('PC only. 23 retained, five changed, five new. No import, deployment or issue.')
print('AB.sha256',h(manifest),'AB_inputs22.py',inputhash,'site22.py',sitehash)
