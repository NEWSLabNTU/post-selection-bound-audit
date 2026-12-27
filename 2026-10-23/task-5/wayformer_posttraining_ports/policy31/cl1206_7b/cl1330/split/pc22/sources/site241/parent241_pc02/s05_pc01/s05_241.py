"""PC candidate. Original custodian authenticates this file and all inputs before use.
No CLI. Software verification never launches a stage or reads study or sealed files.
"""
import hashlib,json,os,platform,socket,stat,subprocess,sys,time,types
from pathlib import Path
ROOT=Path('/home/thsxw/wf_nuplan_7b_241_a01')
AUTH=ROOT/'authority'
PARENT='b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5'
ENV='4b9861a3094ad87cebe940c8b568619f31cac9816f8eb0950251a81c151c8160'
MODEL='002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c'
LIMIT=137438953472
FIRST=118111600640
def need(v):
    if not v:raise ValueError('S05 HOLD')
def H(b):return hashlib.sha256(b).hexdigest()
def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def checked(path,h,owned=False):
    s=path.lstat()
    need(stat.S_ISREG(s.st_mode) and path.resolve(strict=True)==path)
    if owned:need(s.st_nlink==1 and s.st_uid==1000090)
    b=path.read_bytes()
    need(H(b)==h)
    return b
def base(accepted_bytes):
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(Path(__file__)==ROOT/'s05_241.py')
    p=ROOT/'parent241.py'
    m=types.ModuleType('wf_parent241')
    m.__file__=str(p)
    exec(compile(checked(p,PARENT,True),str(p),'exec'),vars(m))
    y=m.accepted(accepted_bytes)
    m.check_root(y)
    m.directory(AUTH)
    return m,y

def verify_software(accepted_bytes,expected):
    need(set(expected)=={'inventory_sha256','models_installed','meter_sha256'})
    need(type(expected['models_installed']) is bool)
    m,y=base(accepted_bytes)
    checked(Path(__file__),m.pin(expected['meter_sha256']),True)
    trust=m.module('trust241.py',m.TRUST)
    checked(ROOT/'first_service241.py',m.HOOK,True)
    cfg=m.parse(checked(ROOT/'RECIPE.json',m.RECIPE,True))
    need(cfg['state']=='UNBOUND' and cfg['root']==str(ROOT) and cfg['host']==m.HOST)
    data=trust.tree(ROOT,None)
    need(len(data)==64 and len(cfg['sources'])==54)
    need(cfg['sources']=={n[5:]:h for n,h in data.items() if n.startswith('code/')})
    env=m.parse(checked(ROOT/'config/environment.json',ENV,True))
    need(sys.executable==m.PY==cfg['python']==cfg['writer_static']['python'])
    need(sys.version==env['python'] and platform.machine()==env['arch']=='x86_64' and platform.release()==env['uname'])
    need(H(Path(sys.executable).resolve(strict=True).read_bytes())==env['exe_sha256'])
    cpu=subprocess.check_output(['/usr/bin/lscpu'],env={'PATH':'/usr/bin:/bin','LC_ALL':'C'},text=True)
    need(env['cpu_model'] and env['cpu_model'] in cpu)
    need(env['count']==166 and env['recordset']=='65c7f1c18504423c668ff612735a707b0d57ee0deb9633a49eee3cd58e6f8cbf')
    trust.packages()
    rows=env['runtime_files']
    files={r['path']:r['sha256'] for r in rows}
    w=cfg['writer_static']
    e={str(Path(w['e_dir'])/k):v for k,v in w['e_sha256'].items()}
    need(len(rows)==len(files)==796 and len(e)==7 and all(files[n]==h for n,h in e.items()))
    for n,h in files.items():
        path=Path(n)
        need(path.is_absolute() and any(Path(b) in path.parents for b in cfg['input_roots'][2:]))
        checked(path,h)
    if expected['models_installed']:checked(AUTH/'models.review.json',MODEL,True)
    if expected['inventory_sha256'] is not None:
        pair=m.parse(checked(ROOT/'inventory.json',m.pin(expected['inventory_sha256']),True))
        c=pair['241']
        need(set(pair)=={'241','142'} and c['sources']==cfg['sources'] and c['environment']==cfg['environment'])
        need(c['peer']['sources']==pair['142']['sources'] and c['peer']['mig_uuid']==pair['142']['mig_uuid'])
        need(c['models']==dict(path=str(AUTH/'models.review.json'),sha256=MODEL))
    m.check_root(y)
    return dict(status='SOFTWARE_MATCHED',host=m.HOST,accepted=m.ACCEPTED,expected_sha256=H(encode(expected)),
        code=54,assets=64,runtime_files=796,e_files=7,packages=166,exe_sha256=env['exe_sha256'],
        recordset=env['recordset'],measured_ns=time.time_ns())
