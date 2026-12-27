"""Local check only. No live parent or scientific entry."""
from pathlib import Path
from types import SimpleNamespace as NS
import ast,json,hashlib,zipfile,io
D=Path(__file__).resolve().parent/'hp29'
L=Path('cl131_post_seed2_tools/phase_b/ssh_log')
def sha(b):return hashlib.sha256(b).hexdigest()
def require(x):
    if not x:raise ValueError('verification')
def run_defs(name,functions):
    tree=ast.parse(data[name])
    tree.body=[n for n in tree.body if isinstance(n,(ast.Import,ast.ImportFrom,ast.Assign)) or
               isinstance(n,ast.FunctionDef) and n.name in functions]
    g={'__file__':str(D/name)}
    exec(compile(tree,name,'exec'),g)
    return g
data={}
for line in (D/'FILES.tsv').read_text().splitlines():
    h,path=line.split('\t')
    name=Path(path).name
    raw=(D/name).read_bytes()
    require(name not in data and sha(raw)==h)
    data[name]=raw
require(len(data)==18)
for n in [9715,9820,9828,9829,9830]:
    p=L/(str(n)+'_10.4.42.241')
    m=json.loads((p/'meta.json').read_bytes())
    require(m['rc']==0 and m['host']=='10.4.42.241' and (p/'stderr.txt').read_bytes()==b'')
    require(sha((p/'stdout.txt').read_bytes())==m['stdout_sha256'])
    if n>=9828:require(sha((D.parent/('slot29.sh','pid29.sh','terminal29.sh')[n-9828]).read_bytes())==m['request_sha256'])
    print(n,m['end'],m['stdout_sha256'])
def constants(name):
    return {n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(data[name]).body
            if isinstance(n,ast.Assign) and isinstance(n.value,(ast.Constant,ast.Dict))}
def check(name,key,target):
    require(constants(name)[key]==sha(data[target]))
for n,k,t in [('disk26','HP','hp25'),('disk26','QUOTA','quota26'),('hp25','MTR','supply25'),
 ('hp25','PIN','coordinator24'),('coordinator24','REG','registrar24'),('registrar24','PIN','custody24'),
 ('origin_inputs24','EVENT','event241_r2'),('origin_inputs24','LOADER','load24'),('event241_r2','LOAD','load24')]:
    check(n+'.py',k,t+'.py')
for n in ['custody24.py','load24.py','accept24_split.py']:
    for k,h in constants(n)['PINS'].items():
        require(h==sha(data[k if '.' in k else k+('.zip' if k=='bound24_r2' else '.py')]))
require(sha(data['accept24_split.py']).encode() in data['event241_r2.py'])
check('host24_r2.py','BUNDLE24','bound24_r2.zip')
with zipfile.ZipFile(io.BytesIO(data['bound24_r2.zip'])) as f,zipfile.ZipFile('cl1324_hp_origin/bound24_r2.zip') as b:
    require(f.namelist()==b.namelist())
    changes=[n for n in f.namelist() if f.read(n)!=b.read(n)]
    spec=json.loads(f.read('projection.json'))
    require(len(changes)==3 and 'projection.json' in changes)
    for key in ('inputs','limits18'):
        path=spec['modules'][key]['path']
        require(f.read(path)==b.read(path).replace(b'mtr06_accepted',b'mtr06_resource_clear'))
    for v in spec['modules'].values():require(sha(f.read(v['path']))==v['sha256'])
    require(sha(f.read('projection.json'))==constants('registry24.py')['PROJ']==constants('host24_r2.py')['PROJECTION'])
    print('18 bound, changed in zip',changes)
c=run_defs('coordinator24.py',{'unpack','pin','need','sha','integer','k6_terminal'})
hp=run_defs('hp25.py',{'terminal_a02','need'})
a=lambda n:(L/(str(n)+'_10.4.42.241')/'stdout.txt').read_bytes()
print('K6 exit ns',c['k6_terminal'](a(9715),sha(a(9715))),hp['terminal_a02'](NS(**c),a(9820),sha(a(9820))))
s=run_defs('supply25.py',{'sha','need','release_bytes','hp_check','bind'})
require(s['TERMINAL29']==json.loads(a(9830).splitlines()[1]))
# Simulated bytes and command outputs confined to this isolated namespace.
orig={k:k.encode() for k in s['TERMINAL29']}
s['TERMINAL29']={k:sha(v) for k,v in orig.items()}
def scenario(mode):
    flags=dict(mtr06_resource_clear=True,gpu0_released=True)
    site=dict(controls=flags,run='HP07-a01',boot='sim',gpu_index=0,gpu_uuid=s['GPU'],compute_pids=[])
    plan=dict(run=site['run'],assigned=site['run'],boot='sim',start_ns=1,end_ns=2)
    evidence={k:b'sim_clear' for k in ('device','inputs','environment')}
    if mode in evidence:evidence[mode]=b'sim_conflict'
    term=orig.copy()
    if mode in term:del term[mode]
    if mode=='altered':term['F_exit']=b'changed'
    if mode=='old':flags['mtr06_accepted']=True
    raw=s['release_bytes'](term,evidence,site,plan)
    require(json.loads(raw)['mtr06_science']=='pending')
    evidence['release']=raw
    site['evidence']=dict(mtr_accept_release=sha(raw))
    plan['release_basis']=sha(raw)
    if mode=='expiry':plan['end_ns']=3
    def sim_verify(scope,gpu,items,pins):
        return scope=='HP07-a01/MTR06-resource-clear' and gpu==s['GPU'] and all(
           items[k]==b'sim_clear' for k in ('inputs','device','environment'))
    gpu={'--query-gpu=uuid':s['GPU'].encode(),'--query-compute-apps=pid':b'9' if mode=='busy' else b'',
         '--query-gpu=memory.free':b'18432' if mode=='low' else b'32135'}
    s['subprocess']=NS(check_output=lambda cmd,timeout:gpu[cmd[3]])
    return s['hp_check'](site,plan,s['bind'](term,evidence,sim_verify,site,plan))
require(scenario('pending'))
print('simulated resource interface only, pending science accepted')
for mode in (*orig,'device','inputs','environment','busy','low','expiry','altered','old'):
    try:scenario(mode)
    except ValueError as e:
        require(str(e)=='HOLD MTR06 administrative evidence')
        print('simulated reject',mode)
    else: raise ValueError(mode)
print('PASS, no site invocation, no attempt')
