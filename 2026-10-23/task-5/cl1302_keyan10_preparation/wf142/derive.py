"""Build a separate r3 delta. Only AST and sources. Never run a target."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
wd=E/'wf142'
r2=D/'wf142/r2'
names={}
for r in csv.DictReader(doc('G11'),delimiter='\t'):
    n=r['draft']; p=r2/n
    assert sha(identify(r['source']))==r['before'] and sha(p)==r['after']
    names[n]=p
a='host142/apply_session.py'
names[a]=None
deps=[('deploy_below_code','existing_reference','sha256','scope')]
needed=[]
for l in doc('B21'):
    h,f=l.split()
    if (f.startswith('frozen/cl259/') and not f.endswith('cl245_core.py')) or '/cl162/' in f or f in ('cl449/__init__.py','cl449/inputs.py'):
        p=identify('B19').parents[1]/f
        assert sha(p)==h
        target=f.split('cl162v12/')[-1].split('cl259/')[-1]
        deps.append((target,'B21 / '+f,h,'interface only, verify local inventory and imports'))
        needed.append(target)
for k in ('F50','Z14','Z13','Z12'):
    p=identify(k)
    deps.append((p.name,k,sha(p),'existing definition, rebind for host'))
    needed.append(p.name)
needed+=['bridge.py','apply_session.py']
def phase(s):
    cut=s.index('def verified_for_apply')
    s=s[:cut]+'''def run(stage,inventory_sha,permit_sha):
    need(stage in ORDER)
    return _run(stage,inventory_sha,permit_sha,None)


def _run(stage,inventory_sha,permit_sha,authority):
'''+s.split('def run(stage,inventory_sha,permit_sha):\n')[1]
    s=once(s,"    need(HERE==ROOT/'code' and stage in ORDER)",'''    app=stage=='apply'
    need(not STARTED and HERE==ROOT/'code')
    need((app and authority is not None) or (stage in ORDER and authority is None))
    for suffix in ['access','stop','done']:
        need(not os.path.lexists(ROOT/(stage+'.'+suffix+'.json')))''')
    s=once(s,"    need(required<=set(cfg['sources']))","    required.update("+repr(sorted(set(needed)))+")\n    need(required<=set(cfg['sources']))")
    s=once(s,"if stage in ORDER[:3]:","if app or stage in ORDER[:3]:")
    s=once(s,"    prior=check_chain(ctx,ORDER[:ORDER.index(stage)])\n    if stage in ORDER[2:]:","""    # A single-use process holds this descriptor through commit/STOP and exits.
    for suffix in ['access','stop','done']:
        need(not os.path.lexists(ROOT/(stage+'.'+suffix+'.json')))
    if app:
        from apply_session import consume,application
        token=consume(authority,ctx,inventory_sha,permit_sha)
    prior=check_chain(ctx,ORDER if app else ORDER[:ORDER.index(stage)])
    if app or stage in ORDER[2:]:""")
    s=once(s,"    ctx.save(stage+'.access',dict(inventory=inventory_sha,permit=permit_sha,phase=stage))","""    access=dict(inventory=inventory_sha,permit=permit_sha,phase=stage)
    if app:access['grant']=token
    ctx.save(stage+'.access',access)""")
    s=once(s,"    if stage=='build':","""    if app:
        result=application(ctx,prior,authority,token)
    elif stage=='build':""")
    return s
def bridge(s):
    return s[:s.index('def apply_private')]+'''def apply_private(system,*,handoff_ctx):
    # In-process only. Verification and construction live in apply_session.
    from apply_session import _Handoff
    need(type(handoff_ctx) is _Handoff)
    batch,windows,ledger,blob,receipt=handoff_ctx.take(system)
    need(receipt['system']==system)
'''+s[s.index('    arrays,identity,_=load('):]
changed={'host142/phase.py':phase,'apply/bridge.py':bridge}
files=[('file','r2_sha256','r3_sha256','delta','ast')]
st=[('file','function','lines','checks','not_runtime')]
di=''
all_sources={}
for n,p in names.items():
    before=p.read_text('utf8') if p else ''
    after=changed[n](before) if n in changed else before if p else (wd/'r3'/n).read_text('utf8')
    tree=ast.parse(after)
    all_sources[n]=after
    if p:put('wf142/r3/'+n,after if n in changed else p.read_bytes())
    q=wd/'r3'/n
    files.append((n,sha(p) if p else 'new',sha(q),'new' if not p else 'modified' if n in changed else 'identical','parsed'))
    if n in changed or not p:di+=delta(before,after,n)
    for f in ast.walk(tree):
        if isinstance(f,(ast.FunctionDef,ast.AsyncFunctionDef)):
            checks=sum(isinstance(node,ast.Call) and getattr(node.func,'id','') in ('need','require','verified') for node in ast.walk(f))
            st.append((n,f.name,f'{f.lineno}-{f.end_lineno}',checks,'syntax and source only'))
    if n not in changed and p:assert sha(p)==sha(q)
    if n.startswith(('code/','host142/','apply/')):
        deps.append((q.name,'r3 / '+n,sha(q),'flat overlay, review only'))
base=identify('F48').parents[1]
ct=[('scope','file','sha256','apply_private definitions and calls','handoff_ctx references')]
for label,ps in [('CL1206.apply',sorted((base/'apply').glob('*.py'))),('host142r2',sorted((base/'host142r2').glob('*.py'))),('r2',list(names.values())[:-1]),('r3',[wd/'r3'/n for n in names])]:
    for p in ps:
        s=p.read_text('utf8');tree=ast.parse(s);found=[]
        for node in ast.walk(tree):
            if isinstance(node,ast.FunctionDef) and node.name=='apply_private':found.append('def@'+str(node.lineno))
            if isinstance(node,ast.Call) and getattr(node.func,'id',getattr(node.func,'attr',''))=='apply_private':found.append('call@'+str(node.lineno))
        ct.append((label,str(p.relative_to(T)),sha(p),','.join(found) or '-',','.join(str(i) for i,l in enumerate(s.splitlines(),1) if 'handoff_ctx' in l) or '-'))
assert len(set(r[0] for r in deps[1:]))==len(deps)-1
for n,terms in [('host142/phase.py',['flock(lock','token=consume(','prior=check_chain(ctx,ORDER if','ctx.save(stage+\'.access\'','result=application(','ctx.save(stage+\'.done\'']),(a,['checked=phase.reopen','fits=checked_fits','batch,windows=inputs','h=_Handoff','private,displacement=apply_private','ack=sink.stage_pair','receipt=sink.finish_staging']),('apply/bridge.py',['handoff_ctx.take','_=load(blob','return apply_system'])]:
    positions=[all_sources[n].index(v) for v in terms]
    assert positions==sorted(positions)
put('wf142/CHANGES.diff',di)
for name,rows in [('FILES',files),('STATIC',st),('CALLS',ct),('MODULES',deps)]:
    table('wf142/'+name+'.tsv',rows)
print(len(files)-1,len(ct)-1,len(deps)-1,len(di))
