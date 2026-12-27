"""241 private checks only. Trusted caller verifies this exact file and controls
the slot, ticket, child exit and evidence. No CLI, authority, write or phase call."""
import hashlib,json,os,stat,sys,types
from pathlib import Path
R=Path('/home/thsxw/wf_nuplan_7b_241_a01')
A=R/'authority'
U=Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
EXTRA=('unitraj/datasets/types.py','unitraj/utils/visualization.py','unitraj/utils/__init__.py')
INSTALL='dc8c4ff0d79f5163d6985af0b7c7936e3ac47c875c7a0aaae7e2eb7254818677'
ACCEPT='06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697'
SOFT='a830a9803654692fe452c592c7b65b411bf14ee8ca0e51c245fb4ff06d63d490'
PARENT='b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5'
TABLE='e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c'
def need(ok):
    if not ok:raise ValueError('FINISH HOLD')
def sha(b):
    need(type(b) is bytes)
    return hashlib.sha256(b).hexdigest()
def regular(p):
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and p.resolve(strict=True)==p)
    return s
def load(name,h):
    p=R/name
    s=regular(p)
    need(s.st_uid==1000090 and s.st_nlink==1)
    b=p.read_bytes()
    need(sha(b)==h)
    m=types.ModuleType(name[:-3])
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(m))
    return m
def site():
    need(Path(__file__)==R/'finish_first.py' and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    m=load('parent241.py',PARENT)
    need(m.ROOT==R and m.A==A and m.HOST==m.socket.gethostname() and sys.executable==m.PY)
    need(os.getuid()==os.geteuid()==1000090 and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    m.check_root(dict(root_id=[2065,34294090,1000090,448],custody_id=[2065,34294091,1000090,448]))
    m.directory(A)
    m.absent(A/'install.hold.json')
    m.absent(m.record('build','hold'))
    m.absent(R/'build.stop.json')
    return m

def software_tree(m):
    # Fixed COLD parents only. Never enumerate R, authority or custody.
    table=m.read(R/'COLD.tsv',TABLE).decode('ascii').splitlines()
    files={R/line.split('\t')[1] for line in table}
    need(len(files)==64 and all(p.relative_to(R).parts[0] in ('code','writer','config') for p in files))
    dirs={d for p in files for d in p.parents if R in d.parents}
    for d in sorted(dirs,key=lambda x:len(x.parts)):
        m.directory(d)
        need(set(d.iterdir())=={p for p in files|dirs if p.parent==d})
    for p in files:
        s=regular(p)
        need(s.st_uid==1000090 and s.st_nlink==1 and s.st_dev==2065)

def before(accepted_bytes,installation_bytes,inventory_sha256):
    need(sha(accepted_bytes)==ACCEPT and sha(installation_bytes)==INSTALL)
    m=site()
    m.accepted(accepted_bytes)
    x=m.parse(installation_bytes)
    y=x['result']
    need(x['n']==10445 and x['exit_code']==0 and y['status']=='SOFTWARE_ONLY' and
         y['files']==71 and y['check']['accepted']==ACCEPT and y['check']['status']=='SOFTWARE_MATCHED')
    m.read(A/'install.reserved.json',y['reservation'])
    need(m.parse(m.read(A/'install.done.json',y['done']))=={k:v for k,v in y.items() if k!='done'})
    software_tree(m)
    soft=load('s05_241.py',SOFT)
    expected=dict(inventory_sha256=m.pin(inventory_sha256),models_installed=True,meter_sha256=SOFT)
    audit=soft.verify_software(accepted_bytes,expected)
    need(audit['expected_sha256']==sha(m.pack(expected)))
    for k in ('status','host','accepted','code','assets','runtime_files','e_files','packages','exe_sha256','recordset'):
        need(audit[k]==y['check'][k])
    need(set(y['extra'])==set(EXTRA))
    for name in EXTRA:soft.checked(U/name,m.pin(y['extra'][name]))
    return True

def after(stage,result):
    need(stage=='build' and result['stage']==stage)
    m=site()
    def rec(k):return m.record(stage,k)
    def doc(p,h):return m.parse(m.read(p,m.pin(h)))
    e=result['parent']
    need(e['phase']==stage and e['accepted']==ACCEPT and e['status']=='EXIT_ZERO' and
         type(e['rc']) is int and e['rc']==0 and e['s05_limit_bytes']==137438953472)
    need(m.pack(doc(rec('exit'),e['exit_sha256']))==m.pack({k:v for k,v in e.items() if k!='exit_sha256'}))
    submitted=doc(rec('submit'),e['submit'])
    need(submitted['phase']==stage and submitted['accepted']==ACCEPT)
    spent=doc(rec('spent'),e['spent'])
    need(all(spent[k]==e[k] for k in ('submit','grant','permit','inventory','s05')) and spent['limit']==e['s05_limit_bytes'])
    need(doc(rec('pending'),e['pending'])==dict(spent=e['spent'],access=e['access'],done=e['done']))
    close=doc(rec('s05_close'),result['summary_sha256'])
    need(close['status']=='EXIT_ZERO' and close['stage']==stage and close['parent_exit']==e['exit_sha256']
         and close['order']==submitted['order'] and close['trace_sha256']==result['trace_sha256'])
    trace=m.read(rec('s05').with_suffix('.jsonl'),m.pin(result['trace_sha256']))
    need(len(trace)==result['trace_bytes']==close['trace_bytes'])
    lines=trace.splitlines()
    need(len(lines)==close['samples']==result['samples'] and len(lines)>=2)
    start,end=m.parse(lines[0]),m.parse(lines[-1])
    need(start==close['initial'] and end==close['final'] and start['event']=='initial'
         and end['event']=='final' and end['outcome']=='EXIT_ZERO' and start['order']==submitted['order'])
    need(sha(m.pack(start['budget']))==e['s05'] and start['budget']['stage']==stage)
    need(all(result[k]==close[k] for k in ('sampled_max','max_increase')))
    ac=doc(R/'build.access.json',e['access'])
    need(ac==dict(phase=stage,permit=e['permit'],inventory=e['inventory']))
    done=doc(R/'build.done.json',e['done'])
    need(all(done[k]==v for k,v in ac.items()) and done['status']=='PASS' and done['item13']==m.ITEM)
    gate=done['private']['gate']
    p=R/'native/build_receipt.json'
    need(gate['path']==str(p))
    receipt=doc(p,gate['sha256'])
    need(receipt['status']=='BUILT' and receipt['schema']=='cl447-s14-wayformer-dev-h5-receipt-v1'
         and receipt['model']=='wayformer' and receipt['batch_id']=='wf-nuplan-7b-241-a01'
         and receipt['entry_sha256']=='d0e939f6e861bd6b56644c97438ba8d309bd5a0e8bf17018fc31948f323a66b2')
    for key,rel in zip(('unitraj.datasets.types','unitraj.utils.visualization'),EXTRA[:2]):
        need(receipt['modules'][key]==str(U/rel))
        regular(U/rel)
    site()
    return dict(gate_sha256=gate['sha256'],types=True,visualization=True)
