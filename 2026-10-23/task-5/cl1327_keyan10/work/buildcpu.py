from base27 import *
B=Y/'firstC'
E=N/'cpu'
F=F/'r3'
assert h(B/'MANIFEST.json')=='e8d43667a95d8e499791fed5c1c856e7c66bf5c760ff1e31c190e8b8b2ea8c88'
m=json.loads(t(B/'MANIFEST.json'))
app={k:(B/k).read_bytes() for k in m}
assert {k:sha(v) for k,v in app.items()}==m
wb=zipfile.ZipFile(B/'wf24/WF21_tree.zip')
tree={n:wb.read(n) for n in wb.namelist()}
plan=json.loads(app['wf24/WF21.json'])
assert len(tree)==81 and plan['code']=={k:sha(v) for k,v in tree.items()}
delta=[]
def revise(k,b):
 old=tree[k].decode()
 ast.parse(b)
 delta.append(diff(old,b,k))
 tree[k]=b.encode()
k='wf16/descriptive.py'
s=change(tree[k].decode(),"return dict(status='ok',S0=mean([a[0] for a in self.rows]),S_ADE_native=mean(chosen))","""empty=sum(len(a)==1 for a in self.rows)
            abstain=sum(len(a)>1 and not on for a,on in zip(self.rows,act))
            return dict(status='ok',S0=mean([a[0] for a in self.rows]),S_ADE_native=mean(chosen),
                        support=[int(empty),int(abstain),int(sum(bool(on) for on in act))])""")
s=change(s,"    return {'columns':","""    # Aggregate counts only. Missing description does not change usability.
    support=[[s,records[s].get('support')] for s in SEEDS]
    return {'support':support,'columns':""")
revise(k,s)
k='wf16/supervisor.py'
s=change(tree[k].decode(),"    record(root,'commit.json',dict(start=cfg['start']","""    import resource
    extra['hwm_kib_at_commit']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    record(root,'commit.json',dict(start=cfg['start']""")
revise(k,s)
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w') as out:
 for k,v in sorted(tree.items()):
  it=zipfile.ZipInfo(k);it.create_system=3;it.external_attr=0o100600<<16
  out.writestr(it,v,compress_type=zipfile.ZIP_DEFLATED)
zipdata=buf.getvalue()
assert zipfile.ZipFile(io.BytesIO(zipdata)).testzip() is None
plan['code']={k:sha(v) for k,v in tree.items()}
code=plan['plan_code']=sha(wire(plan['code']))
static=json.loads(app['wf24/WF21_static.json'])
prior=static['code']
static.update(bytes=len(zipdata),code=code,zip_sha256=sha(zipdata))
draft=json.loads(app['wf24/WF_AB_DRAFT.json'])
draft['A'].update(code=code,zip_sha256=sha(zipdata))
draft['B']['p7_evidence']=sha(wire(static))
draft['provenance'].update(O_layout=[layout,h(F/'LAYOUT.json')],tree='/home/thsxw/WF-MAIN-CL1313-a01.entry27',extension=h(J),planning=sha(wire(plan)))
app.update({'wf24/'+k:v for k,v in {'WF_AB_DRAFT.json':wire(draft),'WF21.json':wire(plan),'WF21_static.json':wire(static),'WF21_tree.zip':zipdata}.items()})
for n in ('control24','hook24','site24','cpu23'):
 k='wf24/'+n+'.py'
 old=app[k].decode()
 s=t(F/'control24.py') if n=='control24' else old
 s=s.replace('WF_CPU_CL1326','WF_CPU_CL1327').replace("MAIN+'.entry26'","MAIN+'.entry27'").replace(prior,code)
 for v in ['WF_AB_DRAFT.json','WF21.json','WF21_tree.zip','WF21_static.json']:
  s=s.replace(m['wf24/'+v],sha(app['wf24/'+v]))
 if n=='site24':
  s=change(s,"def cpu_unused():","""def cpu_unused():
    vacant([HOME/'WF_CPU_CL1326'/'state'/k for k in ('CPU.event','CPU.registration.json','CPU.claim','CPU.HOLD')])""")
  s=change(s,"else:need(b['memory']>=7144328420)","else:need(b['memory']>=20*2**30 and b['reserve']>=4*2**30)")
 ast.parse(s)
 delta.append(diff(old,s,n))
 app[k]=s.encode()
for k,v in app.items():put(E/k,v)
put(E/'delta.diff',''.join(delta))
put(E/'MANIFEST.json',wire({k:sha(v) for k,v in app.items()}))
print(code,h(E/'MANIFEST.json'),h(E/'delta.diff'))
