from c15 import *
import ast,difflib
A15=T/'cl1315_wf_first'
H=P/'wf'
new={}
def edit(f,*edits):
 a=t(f)
 for x,y in edits:
    assert a.count(x)==1,x
    a=a.replace(x,y)
 g=H/f.name
 g.write_bytes(a.encode())
 new[f]=g
edit(q(20),('import numpy as np','from .descriptive import Describe\nimport numpy as np'),
 ('self.data=[];self.side=[]','self.data=[];self.side=[]\n        self.describe=Describe(self.ids,eps)'),
 ('loss=quant.J','loss=quant.J\n            self.describe.observe(m,f,y,o,quant)'))
edit(q(13),('    view=profile.wrap','    a.describe=actions.describe\n    view=profile.wrap'))
edit(Y/'r2/parent.py',('        self.arms=contrast.keep','        self.native_row=self.describe.finish(result)\n        self.arms=contrast.keep'),
 ('        return self.issuer.stage_private_once','        need(self.issuer.close_description(s,self.native_row) is True)\n        return self.issuer.stage_private_once'),
 ('    parts=[];workers={}', '    roster=issuer.qualified(m,roster)\n    parts=[];workers={}'),
 ('    comparisons=contrast.comparison','    need(issuer.publish_native(gates) is True)\n    comparisons=contrast.comparison'))
edit(RS/'bridge.py',("state['census']","state['structural_census']"))
edit(Y/'r2/use.py', ("    check(r2,z['r2'])","    need(z['r2']=='ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21')\n    check(r2,'"+h(A15/'same_pass.py')+"')"),
 (next(l for l in t(Y/'r2/use.py').splitlines() if 'r.eligibility' in l), "    need(len(set(r.ids))==5858 and r.eligibility is None and len(r.traces)==9 and len(r.population)==5867)"))
for x in ['adapter','native_provider','physical','receipts','__init__']:
 new[q(14).parent/(x+'.py')]=A15/(x+'.py')
new[T/'cl1311_keyan10/reading/r2/same_pass.py']=A15/'same_pass.py'
files=[]
for l in t(q(46)).splitlines():
 digest,path=l.split('\t');f=T/path
 assert h(f)==digest
 files.append(new.get(f,f))
assert set(new.values())<=set(files) and len(files)==67
files.extend([A15/'site_calls.py',A15/'native_link.py',H/'intake.py',H/'descriptive.py',H/'fields.py'])
def save(f,a):f.write_bytes(a.encode())
for f in files:
 if f.suffix=='.py':ast.parse(t(f))
save(H/'READS.tsv',''.join(h(f)+'\t'+f.relative_to(T).as_posix()+'\n' for f in files))
save(H/'delta.diff',''.join(''.join(difflib.unified_diff(t(f).splitlines(True),t(g).splitlines(True),str(f.relative_to(T)),str(g.relative_to(T)))) for f,g in new.items()))
print(len(files),h(H/'READS.tsv'))
