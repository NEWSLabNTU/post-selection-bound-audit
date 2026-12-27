"""Parse code, verify bytes and cross-check the contract without invoking any target."""
import ast,hashlib,json,zipfile
from pathlib import Path
d=Path(__file__).resolve().parent
t=d.parent
hp=t/'cl1307_keyan10/hp'
def need(x):
    if not x: raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(b):return ast.parse(b,feature_version=(3,9))
def defs(node):
    return {n.name:n for n in node.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
def calls(node,f):
    return [x for x in ast.walk(node) if isinstance(x,ast.Call) and ast.unparse(x.func)==f]
def order(node,*names):
    lines=[min(x.lineno for x in calls(node,f)) for f in names]
    need(lines==sorted(set(lines)))
    print(node.name,'source order',*lines)
src=(d/'origin_outer.py').read_bytes()
outer=parse(src)
need(all(isinstance(x,(ast.Import,ast.ImportFrom,ast.Assign,ast.FunctionDef)) or
         (isinstance(x,ast.Expr) and isinstance(x.value,ast.Constant)) for x in outer.body))
top={x.targets[0].id:x.value for x in outer.body if isinstance(x,ast.Assign)}
def val(k):return ast.literal_eval(top[k])
need(sha((d/'code_only.zip').read_bytes())==val('BUNDLE'))
need(val('MANIFEST')==sha((hp/'files.json').read_bytes()))
need(val('REVIEWS')==[sha((hp.parent/'work'/f).read_bytes()) for f in ('revhp.txt','revhp2.txt')])
need(sha((hp.parent/'REQUEST_HP_CL1307.md').read_bytes())==val('REQUEST'))
need(sha((hp.parent/'OWNER_HP_CL1307.txt').read_bytes())==val('GRANT'))
check=(d/'check_pc.txt').read_text('utf-8-sig')
need('tree '+val('TREE') in check and 'object list binding '+val('OBJECTS') in check)
with zipfile.ZipFile(d/'code_only.zip') as z:
    m=z.read('files.json')
    files=json.loads(m)
    need(sha(m)==val('MANIFEST') and len(files)==50 and len(z.namelist())==51)
    need(set(z.namelist())==set(files)|{'files.json'})
    for k,h in files.items():need(sha(z.read(k))==h)
    entry=parse(z.read('entry.py'))
    ctrl=parse(z.read('cl1307_keyan10/hp/controller.py'))
    dispatcher=parse(z.read('cl1307_keyan10/hp/dispatch.py'))
    resident=parse(z.read('cl1306_keyan10/auto/core/resident.py'))
    proj=parse(z.read('cl1307_hp_heldout/parent_r2.py'))
    worker=parse(z.read('cl1307_keyan10/hp/workers.py'))
    ledger=parse(z.read('cl1307_keyan10/hp/ledger.py'))
fn=defs(outer)
need(len(calls(outer,'subprocess.Popen'))==1 and len(calls(outer,'invoke'))==0)
order(fn['stage'],'binding','current','check_payload','CODE.mkdir','put')
order(fn['invoke'],'live','put','subprocess.Popen','proc.wait')
order(defs(entry)['main'],'read','execute')
order(defs(ctrl)['execute'],'Site','dispatch')
order(defs(dispatcher)['dispatch'],'run.register_pair','run.start_cpu_only','interface.barrier',
      'run.confirm_mtr06_released_and_lease_241_gpu0','proc.authorize_device_once','proc.reconcile_terminal','close')
order(defs(proj)['project_seed'],'sources.ledger_index','sources.single','sources.decisions','sources.coefficients','source.attach')
need(len(calls(worker,'os.fork'))==1)
need(len(calls(ledger,'plan'))>0)
need({x.args[0].value for x in calls(ctrl,'self.require_ref') if isinstance(x.args[0],ast.Constant)}<=val('EVIDENCE'))
need(all(repr(k) in ast.unparse(ctrl) for k in val('EVIDENCE')))
pkeys=set(ast.literal_eval(top['PLANNED'].args[0].func.value).split())
groups={k.value:v for k,v in zip(top['BUDGET'].keys,top['BUDGET'].values)}
need(set(groups)=={'planned','gpu','cpu_h','process_allowance'})
need(ast.literal_eval(groups['cpu_h'])==ast.literal_eval(groups['process_allowance'])=={'6','7','8'})
sets=[ast.literal_eval(x) for x in ast.walk(defs(resident)['reserve']) if isinstance(x,ast.Set)]
need(pkeys in sets and {6,7,8} in sets and 'free' not in ast.literal_eval(groups['gpu']))
need(ast.literal_eval(groups['gpu'])|{'free'} in sets)
need(val('PY')+' -I -B' in (t/'cl999_heldout_protected_build_prep/exec_glue/cl999f/records/ssh_6488_stdout.txt').read_text('utf-8-sig'))
print('outer',sha(src))
print('PASS static cross-check. No admission, no live probe, no deployment or target execution.')
