"""Unissued outer component only. No CLI, subprocess, scoring import or entry call."""
import hashlib,json,os,re,socket,sys,time
from pathlib import Path
from importlib.machinery import PathFinder
from importlib import import_module

def sha(data):
    return hashlib.sha256(data).hexdigest()

def encode(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()

class Stop(Exception): pass

def require(ok,what):
    if not ok: raise Stop(what)

def file_record(p):
    p=Path(p)
    dest=p.resolve(strict=True)
    return dict(path=str(p),real=str(dest),sha256=sha(dest.read_bytes()))

def measure(bundle):
    # Short-lived sibling interpreter only. Mirror scoring script search root.
    sys.path[0]=bundle
    versions={'python':sys.version.split()[0]}
    origins={}
    for name in ('numpy','h5py'):
        module=import_module(name)
        versions[name]=module.__version__
        origins[name]=file_record(module.__file__)
    for name in ('scoring_entries','access_io','f3_inputs','mtr_binding','preconditions','order_gate',
                 'packing_gate','registered_scores','wfledger','cl149_gate','cl131',
                 'cl131.common','cl131.scoring','wfledger.scoring','wfledger.storage',
                 'wfledger.history','wfledger.ledger','wfledger.radii','wfledger.packing'):
        parent,_,short=name.rpartition('.')
        search=None if not parent else [str(Path(origins[parent]['path']).parent)]
        origins[name]=file_record(PathFinder.find_spec(name,search).origin)
    return dict(host=socket.gethostname(),versions=versions,python=file_record(sys.executable),modules=origins)

def publish(target,data):
    with target.open('xb') as f:
        require(f.write(data)==len(data),'short_write')
        f.flush()
        os.fsync(f.fileno())
    if os.name=='posix':
        fd=os.open(target.parent,os.O_RDONLY|os.O_DIRECTORY)
        try: os.fsync(fd)
        finally: os.close(fd)
    return target.read_bytes()

def attest(spec_raw,pin,issue,step,req_pin,parent,request,deployed,runtime,write_once,worker_digest):
    require(sha(spec_raw)==pin,'spec')
    spec=json.loads(spec_raw)
    require(spec['issue']==issue and spec['step']==step and spec['request']==req_pin,'scope')
    require(parent==os.getppid(),'parent')
    require(sha(request)==req_pin,'request')
    req=json.loads(request)
    require(req['formal']==spec['formal'] and req['split']==spec['split'],'formal')
    table=spec['members']
    manifest=deployed('candidate_manifest.json')
    require(sha(manifest)==spec['manifest'] and json.loads(manifest)==table,'manifest')
    rows=[]
    for name,expected in sorted(table.items()):
        actual=sha(deployed(name))
        require(actual==expected,'member:'+name)
        rows.append(dict(relative=name,expected=expected,actual=actual))
    got=runtime(spec['bundle'])
    require(got==spec['expected_runtime'],'runtime')
    require(set(got['versions'])=={'python','numpy','h5py'} and all(got['versions'].values()),'version')
    for name,source in got['modules'].items():
        if name in {'numpy','h5py','cl149_gate','cl131','cl131.common','cl131.scoring'}:continue
        rel='wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'
        require(source['real']==spec['bundle']+'/'+rel and source['sha256']==table[rel],'origin')
    body=encode(dict(schema='launcher-pre-entry-v1',issue=issue,step=step,seed=spec['seed'],
        mode=spec['mode'],request=req_pin,worker=worker_digest,spec=pin,formal=spec['formal']['sha256'],
        bundle=spec['bundle'],manifest=sha(manifest),members=rows,runtime=got,
        launcher_pid=parent,probe_pid=os.getpid(),time_ns=time.time_ns()))
    require(write_once(body)==body,'readback')
    return sha(body)

def before_entry(pin,issue,step,request_pin,parent):
    # Proposed adapter. Not invoked by PC preparation or fixtures.
    base=Path.cwd()
    raw=(base/'start.spec.json').read_bytes()
    require(sha(raw)==pin,'spec')
    spec=json.loads(raw)
    require(spec['control']==str(base) and len(spec['members'])==24 and spec['split']=='dev','scope')
    require(re.fullmatch('[A-Za-z0-9_-]+',issue) and step in ('01_s06_f3','02_s06_score','03_s07_f3','04_s07_score'),'issue')
    require(spec['seed']==int('202610'+step.split('_')[1][1:]) and spec['mode']==step.split('_')[-1],'step')
    def deployed(name):
        p=Path(spec['bundle'])/name
        require(p.resolve(strict=True)==p and Path(spec['bundle']) in p.parents,'path')
        return p.read_bytes()
    return attest(raw,pin,issue,step,request_pin,parent,(base/'request.json').read_bytes(),
        deployed,measure,lambda b:publish(base/'attempt'/'START.json',b),sha((base/'worker.sh').read_bytes()))

if __name__=="__main__":
    print(before_entry(*sys.argv[1:5],int(sys.argv[5])))
