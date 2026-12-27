"""Static PC checks. No import of an adapter, no execution of parsed code."""
import ast
import hashlib
from pathlib import Path
here = Path(__file__).resolve().parent
root = here.parent
tree = {}
def parse(path):
    raw=path.read_bytes()
    tree[path.stem.removesuffix('_r2').removesuffix('_r5')]=ast.parse(raw,filename=str(path),feature_version=(3,9))
    print(path.relative_to(root).as_posix(),hashlib.sha256(raw).hexdigest())
for name in ('__init__','sources','weights','parent_r2','pins'):
    parse(here/(name+'.py'))
pin={n.targets[0].id:ast.literal_eval(n.value) for n in tree['pins'].body if isinstance(n,ast.Assign)}
for name,want in pin['CORE'].items():
    path=root/'cl1306_keyan10/auto'/name
    assert hashlib.sha256(path.read_bytes()).hexdigest()==want
    parse(path)
for name in ('combo','origin_r5'):
    parse(root/'cl1307_hp_combo'/(name+'.py'))
for name in ('receipt','join','ledger'):
    parse(root/'cl1307_keyan10/hp'/(name+'.py'))
bound=next(n for n in tree['parent'].body if isinstance(n,ast.Assign) and n.targets[0].id=='COMBO')
for name,want in ast.literal_eval(bound.value.args[0]).items():
    assert hashlib.sha256((root/'cl1307_hp_combo'/name).read_bytes()).hexdigest()==want
def methods(t):
    return {v.name:v for v in t.body if isinstance(v,(ast.FunctionDef,ast.ClassDef))}
def fn(name):
    src,*parts=name.split('.')
    t=tree[src]
    for key in parts:t=methods(t)[key]
    return t
def calls(name):
    return [node for node in ast.walk(fn(name)) if isinstance(node,ast.Call)]
def check(src,call,target):
    callee=fn(target)
    found=[n for n in calls(src) if ast.unparse(n.func)==call]
    assert len(found)==1,(src,call)
    args=[a.arg for a in callee.args.args]
    assert len(found[0].args)==len(args)-(args[:1]==['self']), (call,args)
    print(src,'->',target,'positional arguments',len(found[0].args))
check('parent.execute','runner.execute','runner.execute')
check('parent.isolated_child','runner.child','runner.child')
check('parent.Run.start_cpu_only','Origin','join.Origin.__init__')
check('parent.project_seed','source.attach','join.Origin.attach')
check('join.Origin.__init__','Reader','origin.Origin.__init__')
check('join.Origin.__init__','ComboInputs','combo.ComboInputs.__init__')
check('join.Origin.attach','self.inputs.take','combo.ComboInputs.take')
check('combo.ComboInputs.take','consume','origin.Origin.consume_combo')
check('parent.pin_scope','counter_pin','ledger.pin')
check('sources.Once.read','self.site.member','ledger.Counter.member')
check('parent.project_seed','sources.decisions','sources.decisions')
check('parent.project_seed','sources.single','sources.single')
check('sources.coefficients','interface.project','interface.project')
check('weights.load','combo.forward_adapter','combo.forward_adapter')
check('parent.Guard.verify_barrier_and_device_lease','Restricted','receipt.Restricted.__init__')
check('parent.Guard.verify_barrier_and_device_lease','reducer.Reducer','reducer.Reducer.__init__')
check('parent.Guard.checked_model','weights.load','weights.load')
check('parent.modules','combo.bind_modules','combo.bind_modules')
guard={n.func.attr for n in calls('runner.child') if isinstance(n.func,ast.Attribute) and ast.unparse(n.func.value)=='guard'}
assert guard<=set(methods(fn('parent.Guard')))
print('runner.child guard methods',sorted(guard))
def ordered(src,names):
    c=calls(src)
    lines=[next(n.lineno for n in c if ast.unparse(n.func)==s) for s in names]
    assert lines==sorted(set(lines))
    print('source order',src,*lines)
ordered('parent.project_seed',['sources.ledger_index','sources.single','sources.decisions','sources.coefficients','source.attach'])
ordered('runner.execute',['interface.before','run.start_cpu_only','interface.barrier','run.confirm_all_three_historical_checks',
 'run.confirm_mtr06_released_and_lease_241_gpu0','proc.authorize_device_once','transport.receive','proc.reconcile_terminal','interface.close'])
ordered('runner.child',['policy.preflight','guard.report_cpu_match_and_block','guard.verify_barrier_and_device_lease',
 'guard.checked_model','policy.execute','transport.send'])
ordered('weights.load',['site.require_active_gpu0_lease','ma.install_unitraj','torch.load','model.load_state_dict','combo.forward_adapter'])
assert len([n for n in calls('weights.load') if ast.unparse(n.func)=='torch.load'])==1
assert len([n for n in calls('sources.Once.read') if ast.unparse(n.func)=='f.read'])==1
spec={x.targets[0].id:ast.literal_eval(x.value) for x in tree['spec'].body if isinstance(x,ast.Assign)}
assert [len(spec[k]) for k in ('EXPECTED','BINDING','ALLOW')]==[56,17,23]
assert set(spec['ALLOW']) & set(spec['BINDING'])=={'n6.tau'}
for seed,p in pin['PINS'].items():
    assert p['ledger_dir']==p['cache_dir'].removesuffix('/cache')+'/ledger_s'+str(seed)
    assert len('/home/thsxw/cl131/formal_s%d/ckpt/%s'%(seed,p['checkpoint_filename']))==72
for mod in ('parent','sources','weights'):
    refs={ast.unparse(n) for n in ast.walk(tree[mod]) if isinstance(n,ast.Attribute)
          and ast.unparse(n.value) in ('self.site','site','control')}
    print('external',mod,*sorted(refs))
print('PASS static syntax, selected call arities, declarations and source order. No runtime inference.')
