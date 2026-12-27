"""Source checks and negative primitives. No administrative or real-mode input."""
import ast
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
base=Path(__file__).resolve().parent
def need(v):
    if not v: raise ValueError('check failed')
def constants(path):
    values={}
    for s in ast.parse(path.read_bytes()).body:
        if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name):
            try:values[s.targets[0].id]=ast.literal_eval(s.value)
            except (TypeError,ValueError):pass
    return values
p=base/'operator_inputs.py'
t=ast.parse(p.read_bytes())
need({k.name for n in ast.walk(t) if isinstance(n,(ast.Import,ast.ImportFrom))
      for k in n.names}=={'json','re','sha256'})
need(not any(isinstance(n,ast.Name) and n.id in {'open','eval','exec','__import__','compile'} for n in ast.walk(t)))
spec=spec_from_file_location('operator_inputs',p)
m=module_from_spec(spec)
spec.loader.exec_module(m)
fd=constants(base.parent/'cl1307_hp_fd_r2/patches/hp07_fd.py')
pc=constants(base.parent/'cl1312_keyan10/hp/pc_link_r2.py')
o=constants(base.parent/'cl1312_hp_origin/origin_outer.py')
need(m.BINARY==dict(python=fd['PYHASH'],bwrap=fd['BWRAP'],**{'nvidia-smi':fd['SMI']}))
need(m.GPU==fd['GPU'] and m.PLAN==pc['PLAN'])
need(all(o[k]==pc[k] for k in ('RUN','GRANT','MANIFEST')))
need(set(m.PRIOR)|{'pc_prelog'}==o['EVIDENCE'])
print('PASS static pins, operator evidence keys and original manifest alignment')
def rejects(f,*args):
    try:f(*args)
    except (ValueError,KeyError):return
    raise ValueError('unexpected acceptance')
for bad in (None,True,0,-1,1.1,'ESRCH','max'):
    rejects(m.pos,bad)
for bad in (None,'','0'*64,'z'*64):rejects(m.digest,bad)
rejects(m.effective_limits,{})
rejects(m.exclusion,(),{})
rejects(m.exact_flags,{'writers_excluded':False},'writers_excluded')
rejects(m.exact_flags,{},'existing_writable_handles_excluded')
print('PASS rejection of invalid byte and digest primitives, absent limits, missing or denied exclusions')
print('No authority, positive ticket, real plan, guest import, entry or launch exercised.')
