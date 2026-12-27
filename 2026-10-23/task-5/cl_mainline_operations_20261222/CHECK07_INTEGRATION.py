"""PC-only reviewer replay, no physical 118 filesystem, connection, actual grant or real input. Run with -IB."""
from pathlib import Path, PurePosixPath as U
from unittest.mock import patch
import ast,base64,hashlib,runpy,io,contextlib,zipfile,importlib.util,sys,json,collections,copy
T=Path(__file__).resolve().parents[1]
D=T/'cl1330_keyan10/mt/nuplan07_case'
X=T/'cl829_mtr_formal_training_entry/exec'
M=X/'cl1330_nuplan_pc_20261222/a1_rebind_01'
H=lambda b:hashlib.sha256(b).hexdigest()
def module(p):
    s=importlib.util.spec_from_file_location(p.stem,p)
    v=importlib.util.module_from_spec(s)
    s.loader.exec_module(v)
    return v
assert H((D/'CASE07.pyz').read_bytes())=='4f9c5584420ee08bfed1e82c0b19a0e7ffc4dbe3f938a75b9b33198e96b13d95'
assert H((D/'desk07.py').read_bytes())=='aca7d8cd6ad1748d8862aa3d947c4f8012b9816565241454f0120ab1236c13d5'
desk=module(D/'desk07.py')
C,raw,rcv=desk.check_case()
jobs,pairs,w,cfg,pins=rcv.roles()
a=zipfile.ZipFile(io.BytesIO(raw))
assert len(C['preinstalled'])==41 and len(C['deploy'])==13
assert H(a.read('CASE.json'))=='963dac90cc47953f794adb5d5e970e34bd499da5daca29e4f515ace5cfa28fd9'
slots={**C['jobs'],**C['comparisons']}
J={k:json.loads(a.read('payload/prod_r1/'+s['argv'][s['argv'].index('--job')+1])) for k,s in C['jobs'].items()}
for i,(k,j) in enumerate(J.items()):
    assert j==jobs[j['name']][1] and j['kind']==('future','ledger','ledger','ledger','ledger','future','originals')[i]
    assert j['batch']==(128,128,1,128,64,1,128)[i] and j['workers']==(3,3,8,3,3,3,3)[i]
    assert not j['strict'] and j['selection']==('all' if i==6 else [n*2915//32 for n in range(32)])
    assert j['checkpoint_sha256']==w['weights_sha256'] and j['seed']==20261007
    assert slots[k]['mb']==(19307,19297,6949,19257,10985,2623,19001)[i]
    assert j['lineage']==C['home']+'/payload/WEIGHTS_07_E40.json'
    assert w['a1_eval_config']==C['home']+'/payload/A1_DERIVED_FROM_06_SEED07.json'
    assert j['windows_jsonl_sha256']=='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931'
    assert not j.get('release') and j['purpose']=='check'
assert {k:tuple(v['parents']) for k,v in C['comparisons'].items()}==dict(K6a=('2','5'),K6b=('2','3'),K5=('2','4'),K7=('7',))
assert a.read('judge07.py')==(M.parent/'s07/prod_r1/tools/judge07.py').read_bytes()
assert cfg['fields']['float32_matmul_precision']['value']=='medium'
assert C['env']['PYTHONHASHSEED']=='20261007'
print('PC-only. Actual bundled bytes. 7 checks, 4 comparisons, 3+3+8+3+3+3+3 workers serial by job. No live action.')
ticket={'case':desk.PINS,'number':'SIM-ONLY','grant':'0'*64,'roles':C['roles']}
for s in ('install',*slots,'final'):
    b=desk.script(C,raw,ticket,s,0)
    assert b.startswith(b'nvidia-smi ') and b' -I -B ' in b
    if s=='install':assert base64.b64decode(b.split(b"MTR07_PAYLOAD'\n")[1].split(b'\nMTR07_PAYLOAD')[0])==raw
# Run real producer projection and final collection logic on in-memory mock records. No OS-facing functions.
def defs(src,names):
    tree=ast.parse(src)
    return compile(ast.Module(body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),'replay','exec')
L=U(C['log'])
names='demand sha unique parse serial take projection records finish'.split()
supervisor='ledger_4090_s07_pc.py'
mem={}
ev={}
def write(p,d):
    assert p not in mem
    mem[p]=desk.encode(d)
g=dict(json=json,hashlib=hashlib,Path=U,read=lambda p:mem[p],missing=lambda p:p not in mem,L=L,
       ticket=ticket,C=C,cfg=cfg,weights=w,supervisor=supervisor,supsha=pins[0],a1=pins[2],ws=pins[1],
       cmpsha=pins[13],slots=slots,jobs=J,number=ticket['number'],mark=write,time=__import__('time'))
exec(defs(a.read('__main__.py'),names),g)
def ledger(k):return H(('fictional_'+k).encode())
judge=module(M.parent/'s07/prod_r1/tools/judge07.py')
code={U(p).name:h for p,h in C['preinstalled'].items() if '/throughput/' in p or p.endswith('/work/editor.py')}
code[supervisor]=pins[0]
def model(j):
    return dict(entry_code_sha256=cfg['fields']['entry_code_sha256']['value'],seed=j['seed'],checkpoint_sha256=j['checkpoint_sha256'],checkpoint_epoch=40,run_id=w['run_id'],weights_spec_sha256=pins[1],formal_config_sha256=j['formal_config_sha256'],a1_eval_config_sha256=pins[2],intention_points_sha256=cfg['mtr']['anchors']['sha256'],required_process_env=cfg['fields']['required_process_env']['value'],torch='2.11.0+cu128')
def mkparent(k):
    j=J[k]
    return dict(dir=j['out'],ledger=ledger(k),strict=j['strict'],order=j['order'],batch=j['batch'],device=j['gpu_name'])
for k,j in J.items():
    n=2915 if k=='7' else 32
    flags=dict(mode='real',device_name=j['gpu_name'],matmul_precision='highest',deterministic_algorithms=j['strict'],cudnn_benchmark=False)
    head=dict(job_sha256=slots[k]['sha'],ledger_jsonl_sha256=ledger(k),model=model(j),flags=flags,code=code,
              scientific_ledger=False,cache_header_sha256=j['windows_jsonl_sha256'],kind=j['kind'],packing=j['packing'],
              batch_size=j['batch'],order=j.get('order'),strict_determinism=j['strict'])
    p=U(j['out'])/'HEADER.json'
    write(p,head)
    res=dict(worker_rc=[0]*j['workers'],workers=[dict(error=None)]*j['workers'],job=j['name'],written=n,windows=n,missing=0,
             job_sha256=head['job_sha256'],program_sha256=pins[0],complete=True,header_sha256=H(mem[p]),
             ledger_jsonl_sha256=ledger(k),kept_from_before=0,labels_read=False,actions=(3*n if k=='7' else 18832))
    if j['kind']=='future':res['future_pass']=n
    for pp in [U(j['out']),U(j['ctl'])]:write(pp/'RESULT.json',res)
for k,task in C['comparisons'].items():
    c=dict(pair=k,comparable=True,windows=2915 if k=='K7' else 32)
    if k=='K7':
        c.update(ledger=ledger('7'),strict=False,comparisons={q:{'above_0.1mm':0,'actions':2915,'max_xy_gap_m':0} for q in rcv.TAGS})
    else:
        u,v=task['parents']
        c.update(a=mkparent(u),b=mkparent(v),actions=18832,max_xy_gap_m=0)
        c['above_0.1mm']=0
    write(L/'cmp'/(k+'.json'),c)
for k in slots:
    ev[k]=dict(evidence=g['records'](k)[0])
s=io.StringIO()
with patch.dict(sys.modules,judge07=judge),contextlib.redirect_stdout(s):
    g['finish'](ev)
packet=desk.parse(s.getvalue())
meta=dict(number=ticket['number'],roles_sha256=C['roles'],attested={(v['kind'],v['name']):v for stage in ev.values() for v in stage['evidence']})
assert packet['ticket']==ticket and len(meta['attested'])==len(packet['records'])==18
assert rcv.accept(meta,packet['records'],lambda n:n==ticket['number'])==dict(issue=ticket['number'],jobs=7,comparisons=4,identity_only=True)
assert all(desk.parse(mem[L/'private_check'])['decisions'].values())
print('In-memory only. Archive projection -> 18 records -> judge and original PC receiver pass on constructed receipts. No live headers.')
bad=0
for key,badval in [('seed',20261006),('seed',20261008),('a1_eval_config_sha256','0'*64),('checkpoint_sha256','a'*64),('weights_spec_sha256','f'*64),('matmul_precision','medium')]:
    pp=U(J['3']['out'])/'HEADER.json'
    obj=desk.parse(mem[pp])
    obj['flags' if key=='matmul_precision' else 'model'][key]=badval
    alt={pp:desk.encode(obj)}
    for path in ('ctl','out'):
        rp=U(J['3'][path])/'RESULT.json'
        alt[rp]=desk.encode(dict(desk.parse(mem[rp]),header_sha256=H(alt[pp])))
    with patch.dict(mem,alt):
        try:g['records']('3')
        except RuntimeError:bad+=1
        else:raise AssertionError('missed '+key)
assert bad==6
print('Six changed source headers refused with both matching outer result hashes, including actual precision, two foreign seeds and stale A1.')
print('No original site, model, receipt, data, grant or official number. Does not test actual custody, CPU/GPU environment or numerical validity.')
