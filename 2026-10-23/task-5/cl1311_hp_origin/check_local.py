"""PC only, run from T5. Syntax and public source arithmetic, negative guards.
No original caller, stage, launcher, authority, sessions or receipts are run.
"""
import ast, csv, hashlib, io, json, struct, zipfile, inspect
from pathlib import Path
from types import SimpleNamespace as NS
from importlib.util import spec_from_file_location, module_from_spec

here = Path(__file__).parent
r = Path('cl1307_hp_fd_r2')
pc_path = Path('cl1309_keyan10/hp/pc_link_r2.py')
adapter = Path('cl1308_hp_origin/adapter.py')
port = Path('cl1005_multi_object_autobot_dev/heldout_port')
sha = lambda b:hashlib.sha256(b).hexdigest()
def check(ok):
    if not ok: raise ValueError('source check failed')
def module(path):
    spec = spec_from_file_location(path.stem, path)
    value = module_from_spec(spec)
    spec.loader.exec_module(value)
    return value
def literal(tree, name):
    node, = [n.value for n in tree.body if isinstance(n,ast.Assign)
             and any(getattr(t,'id',None)==name for t in n.targets)]
    return ast.literal_eval(node)
def ordered(src, keys):
    at = -1
    for key in keys:
        at = src.index(key,at+1)
def reject(fn,*args):
    try: fn(*args)
    except (ValueError,RuntimeError): return
    raise ValueError('accepted invalid boundary')

pins = [(r/'code_only.zip','47280697e39af7d2a7dbd430b5ee4c554fd0b7511fddc6576eca5d17bd5e8da4'),
        (r/'origin_outer.py','417213896714f186f2e28a0bdcb1cc697b0ebe4096a9b4b34cd4ed686080c77c'),
        (r/'pc_reconcile.py','92e0ebe2aa9966009a14893bfc0bb3452fe2317feafd902b40e60498987cb11e'),
        (adapter,'1f03413a8bb23a6933f411841101f7261f9fd096ccec6b0a42deb25839eb15fa'),
        (pc_path,'ae98927747c423e1d835c225689e88b9db87da7e529e0dd18b77a08ec0b02fa4'),
        (Path('cl1306_keyan10/auto/desktop.py'),'a497891f92c269c7b1377807379c072929c4e0f24e7fbd0d891d4a7dbe7fc1ec'),
        (port/'cl1252_q6_offline/q6.py','c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9'),
        (port/'cl1260_main/ho_label.py','e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c')]
for path,digest in pins: check(sha(path.read_bytes())==digest)
o = module(r/'origin_outer.py')
pc = module(pc_path)
act = module(here/'activation.py')
ql = module(here/'q6_link.py')
for path in (here/'activation.py',here/'q6_link.py'):
    tree = ast.parse(path.read_bytes(),feature_version=(3,10))
    check(all(isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.ClassDef,ast.Expr))
              for n in tree.body))
for name, args in [('start','identity plan messages'),('reserve_once','message signature'),
                   ('acknowledge','body')]:
    check(list(inspect.signature(getattr(ql.Accounting,name)).parameters)[1:] == args.split())
ordered(inspect.getsource(act.origin_once),['capacity(','adapter.compose(','exchange(',
        'adapter.bind(','o.stage(','o.invoke(','observe()','adapter.project('])
check(inspect.getsource(act.origin_once).count('o.invoke(')==1)
ordered(inspect.getsource(ql.Accounting.acknowledge),
        ['pending-mkdir','directory-created','desktop.acknowledge(body)\n        need(record',
         'counter_key.verify','self.phase = after'])
plan = Path('cl1307_keyan10/hp/PLAN.tsv').read_bytes()
tickets = pc.obligations(plan)
check(pc.reconcile(None,plan,None,None,None,None,None,None)['state']=='LOCK')
reject(ql.pc_history,None,NS(authenticated=None))
reject(ql.pc_history,None,NS(authenticated=True,complete_history=True,unresolved=True))
reject(act.capacity,o,{}, {})
reject(ql.Accounting(None,None,None,None,None).reserve_once,None,None)
# Arithmetic-only unit boundaries, never sent to compose or made into site evidence.
b = {k:dict.fromkeys(v,2 if k=='process_allowance' else 1) for k,v in o.BUDGET.items()}
caps = dict(memory_headroom=74832956439+10+3+1, gpu_headroom=6,
            disk_headroom=2**31,process_headroom=dict.fromkeys('678',2))
limits = act.capacity(o,b,caps)
check(all(limits[k]==0 for k in ['memory_spare','gpu_spare','disk_spare']))
for k in ('memory_headroom','gpu_headroom','disk_headroom'):
    reject(act.capacity,o,b,{**caps,k:caps[k]-1})
reject(act.capacity,o,b,dict(caps,process_headroom=dict.fromkeys('678',1)))
print('Arithmetic only: exact admission minima and one-byte deficits checked. No site values.')
print('Pinned sources, ordering and negative checks PASS. activation, guest, real ledger and Q6 not invoked.')
with zipfile.ZipFile(r/'code_only.zip') as z:
    idx = z.read('files.json')
    check(sha(idx)==o.MANIFEST)
    files = json.loads(idx)
    check(len(files)==51 and len(z.namelist())==52)
    check(all(sha(z.read(k))==v for k,v in files.items()))
    source = lambda name:z.read(name).decode('utf8')
    core = 'cl1306_keyan10/auto/core/'
    hp = 'cl1307_keyan10/hp/'
    ordered(source(hp+'dispatch.py'), ['preflight_result()', 'interface.barrier(',
        'confirm_all_three_historical_checks()', 'confirm_mtr06_released_and_lease_241_gpu0()',
        'authorize_device_once()', 'reconcile_terminal(', 'close(run,workers,results)'])
    ordered(source('hp07_fd.py'), ['def supervise(', "record('bound'", "record('lease",
        "record('claim", 'deliver(server,req,row[2],seen)', "record('gpu"])
    ordered(source(hp+'controller.py'), ['def confirm_all_three_historical_checks(',
        "self.counter.close()", "'cpu.closed'", "def durable_pending_pc(", "'pending.pc'"])
    expected = literal(ast.parse(source(core+'policy.py')),'EXPECTED')
    check('extra<=3*4081' in source(core+'policy.py'))
    check("ROW=struct.Struct('>IIHHI32s')" in source(core+'reducer.py'))
    check('self.indexed==3139908+policy.EXPECTED[self.seed][0]' in source(hp+'receipt.py'))
    rows = [3139908+expected[s][0] for s in sorted(expected)]
    index = sum(rows)*struct.calcsize('>IIHHI32s')
    check(sum(rows)==9446433)
    raw=sum(i.file_size for i in z.infolist())
    print('Archive members including manifest',len(z.infolist()),'uncompressed file bytes',raw)
    print('H items, members, individual weights:',len(tickets[:15]),sum(t[-1] for t in tickets[:15]),len(tickets[15:]))
    print('O and U each',rows,sum(rows),'paired index bytes',index,'extra ceiling',3*3*4081)
with open('cl1306_keyan10/auto/MEMORY.tsv',encoding='utf-8-sig') as f:
    m = {row['term']:int(row['bytes']) for row in csv.DictReader(f,delimiter='\t')}
check(sum(m[k] for k in ('old','remove','OU','paths','ipc','extras'))==m['known']==74832956439)
check(m['index']==index+36729*48 and m['all']==m['known']+m['index'])
print('Streamed base',m['known'],'full temporary allowance',m['index'],'buffered total',m['all'])
print('index vs disk guard (excludes all other files, block overhead, quota)',2**31-index)
print('Unresolved before RAM admission:',sorted(o.PLANNED),'plus each cpu_h')
print('Unresolved GPU components:',sorted(o.BUDGET['gpu']))
print('No capacity conclusion, trusted transport, admission or attempt.')
