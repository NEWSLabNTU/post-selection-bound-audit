"""Static 29Q custody interface review. No import, call, emulation or request rendering."""
import ast,hashlib,json,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[7]
def eq(field,observed,expected):
    print(field,'observed',observed,'expected',expected,flush=True)
    if type(observed)!=type(expected) or observed!=expected:raise ValueError(field)
def sha(x):return hashlib.sha256(x).hexdigest()
def gather(file,pin):
    data=file.read_bytes()
    eq(file.name,sha(data),pin)
    return data
pins=json.loads(gather(D/'basis_q.json','01b8fd6a41fb009c440e5ef1910fcb21f089740e6eac1dad8751512aad71a4d7'))
eq('sources',len(pins),19)
src={Path(f).name:gather(T/f,h) for f,h in pins.items()}
eq('source names',len(src),19)
basis=json.loads(src['basis.json'])
eq('actual parent link',sha(src['link_n.py']),basis['link'][1])
eq('meter loader',"receipt=link.supervise(NAME,entry,pin)" in src['meter_r3.py'].decode(),True)
def parse(name):return ast.parse(src[name],feature_version=(3,10))
def function(tree,name):
    return next(node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name==name)
def names(tree):return [ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)]
def keynames(tree):return [a.arg for a in tree.args.kwonlyargs]
def val(tree,name):
    return ast.literal_eval(next(n for n in tree.body if isinstance(n,ast.Assign) and
                                 ast.unparse(n.targets[0])==name).value)
def kwargs(tree,call):
    q,=[node for node in ast.walk(tree) if isinstance(node,ast.Call) and ast.unparse(node.func)==call]
    return [k.arg for k in q.keywords]
b=parse('binding_q.py')
p=parse('port_p.py')
eq('entry full length',val(b,'ENTRY'),sha(src['port_p.py']))
eq('manifest full length',val(b,'FILES'),sha(src['software_p.json']))
eq('wrapper full length',val(b,'WRAPPER'),sha(src['ssh_log.py']))
eq('precheck authority',val(b,'PRECHECK'),'P12_DT_29P01_PC_PRECHECK')
eq('slot header',val(b,'SLOT_PREFIX'),'DT29P_SLOT DenseTNT control-supervise P12_DT_29P01 P12_DT_29O_AUDIT01 2 172800')
q=function(b,'prior_only')
eq('precheck fields',keynames(q),['doc','proof','order_pin','proof_pin'])
eq('precheck locked prior',sorted(n for n in names(q) if n.startswith('port.')),
   sorted(['port.z.flags','port.page','port.x.locked','port._prior']))
eq('no real call from binding',sorted(set(names(b)) & {'port.on_shift','port.x.before','port.x.after','subprocess.run','port._locked','port.p.write'}),[])
offer=next(node for node in parse('preflight_o.py').body if isinstance(node,ast.ClassDef) and node.name=='Offer')
eq('all offer fields',kwargs(function(b,'offer'),'p.Offer'),
   [node.target.id for node in offer.body if isinstance(node,ast.AnnAssign)])
eq('control handoff',keynames(function(b,'terms')), 'choice echo python_pin grant approved control_pin frsize other_bytes other_inodes'.split())
q=function(b,'arguments')
eq('preserve release fields',kwargs(q,'dict') if names(q).count('dict')==1 else
   [k.arg for n in q.body if isinstance(n,ast.Assign) for k in n.value.keywords],
   'doc proof order_pin proof_pin entry_pin annex_pin ack_pin request_pin'.split())
eq('original call fields',kwargs(q.body[-1],'dict'),keynames(function(p,'on_shift')))
eq('PIDs in completed process projection','done.pid' in src['link_n.py'].decode(),False)
eq('original process creation',names(function(parse('link_n.py'),'supervise')).count('subprocess.run'),1)
remote=gather(D/'observe_pid_q.py.in','bc5b9424e6ac0d2edc79e7d291cb0c4e1de625115453169a90d156b9311900ca')
adapter=gather(D/'pid_q.py','8a722ff54529bd9ae93b883638270e17a665052ce7ecc79a409e9c9d29ea6658')
tree=gather(T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/tree_o.py','66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61')
r=ast.parse(remote,feature_version=(3,10))
c=ast.parse(adapter,feature_version=(3,10))
tr=ast.parse(tree)
eq('reviewed command source',val(c,'REMOTE'),sha(remote))
eq('reviewed PC binding',val(c,'PREP'),sha(src['binding_q.py']))
eq('original interpreter',val(r,'PY'),val(tr,'PY'))
eq('original executable',val(r,'ENTRY'),'/home/thsxw/'+val(tr,'NEW')+'/t5/'+val(tr,'REL')+'/launch_dense.py')
eq('operation',val(r,'LABEL'),val(c,'LABEL'))
eq('caller private identity fields',kwargs(function(c,'prepare'),'dict'),
   'key control generation parent_pid child_pid'.split())
eq('one parent path and one direct child',names(function(r,'observe')).count('anchor'),2)
eq('observer no traversal or process operation',
   sorted(set(names(r)) & {'os.listdir','os.scandir','os.walk','os.wait','os.waitpid','os.kill','subprocess.Popen','subprocess.run','os.write','os.system'}),[])
eq('only two read-only open sites',sorted(ast.unparse(n.args[1]) for n in ast.walk(r) if
    isinstance(n,ast.Call) and ast.unparse(n.func)=='os.open'),
    sorted(['os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK','os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY']))
eq('no reader markers',sorted({z.value for z in ast.walk(r) if isinstance(z,ast.Constant) and
    z.value in {'start','claim','opened','returned','wait','administrative','CONTROL.json'}}),[])
for node in ast.parse(src['ssh_log.py']).body:
    if isinstance(node,ast.Assign) and ast.unparse(node.targets[0]) in ('DENY','RM'):
        eq('observer source '+ast.unparse(node.targets[0]),re.search(ast.literal_eval(node.value.args[0]),remote.decode()) is None,True)
print('Static only. No private precheck, site, signature, sampler, simulation, issue or business slot.')
