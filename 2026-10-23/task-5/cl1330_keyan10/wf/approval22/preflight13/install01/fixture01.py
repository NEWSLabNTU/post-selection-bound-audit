"""Local rehearsal of the packaging and receipt path only. No SSH or stage."""
import copy,hashlib,json,shlex,base64,types,sys
from pathlib import Path
D=Path(__file__).resolve().parent
p=D/'desk_install.py'
b=p.read_bytes()
if hashlib.sha256(b).hexdigest()!='8809de3726d2a5205749c1dffb56a029ce1b8033a262720fce73521f225a4d42':raise ValueError()
x=types.ModuleType('desk_install')
x.__file__=str(p)
exec(compile(b,str(p),'exec'),vars(x))
h=x.host
if sys.platform=='win32':
    payload,accepted=x.verify()
else:
    payload=(D/'INSTALL71.zip').read_bytes()
    accepted=(D.parent/'issue_WF7B241_OWN33_A01/accepted.json').read_bytes()
fake=x.ticket(x.H(b'negative PC fixture only'))
script=x.render(fake,payload,accepted)
args=shlex.split(script.decode().split('\n',4)[-1])
x.need(args[:3]==['builtin','printf','%s'] and base64.b64decode(args[3],validate=True)==payload)
x.need(args[4:-1]==['|',h.PY,'-IB','-c'])
compile(args[-1],'<check>','exec')
print('SSH wrapper policy and argv offline',len(script),len(args[-1]),'software',len(h.unpack(payload)[0]))
def refuse(f,*a):
    try:f(*a)
    except (ValueError,FileExistsError,KeyError,TypeError):return
    raise ValueError('accepted invalid')
files,index=h.unpack(payload)
env=x.desk.obj(files['config/environment.json'])
stamp=1797913055584047001
def verify():
    meta=dict(inventory_sha256=None,models_installed=True,meter_sha256=h.CHECK)
    return dict(status='SOFTWARE_MATCHED',host=h.HOST,accepted=h.ACCEPTED,expected_sha256=h.H(h.pack(meta)),
          code=54,assets=64,runtime_files=796,e_files=7,packages=166,exe_sha256=env['exe_sha256'],
          recordset=env['recordset'],measured_ns=stamp),{k:h.H(k.encode()) if k!=h.EXTRA[-1] else None for k in h.EXTRA}
def bad():raise ValueError('synthetic')
if sys.platform!='win32':
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)/'case'
        root.mkdir()
        r=h.deploy(root,files,fake,verify)
        x.need((root/'authority/install.done.json').is_file() and not (root/'authority/install.hold.json').exists())
        refuse(h.deploy,root,files,fake,verify)
        hold=Path(tmp)/'hold'
        hold.mkdir()
        refuse(h.deploy,hold,files,fake,bad)
        x.need((hold/'authority/install.hold.json').is_file() and not (hold/'authority/install.done.json').exists())
        refuse(h.deploy,hold,files,fake,verify)
        print('Linux temporary, 71 writes/readback, duplicate and failure preservation passed')
else:
    audit,extra=verify()
    r=dict(ticket=fake,reservation=x.H(b'fixture'),host=h.HOST,status='SOFTWARE_ONLY',files=len(files),
           directories=len(set(str(p) for n in files for p in h.PurePosixPath(n).parents if str(p)!='.')),
           logical_bytes=sum(map(len,files.values())),allocated_bytes=1048576,check=audit,extra=extra,completed_ns=stamp+1)
    r['done']=x.H(x.pack(r))
def seal(y):
    y.pop('done',None)
    y['done']=x.H(x.pack(y))
    return x.pack(y)+b'\n'
x.need(x.checked(x.pack(r)+b'\n',fake,payload)==r)
count=0
for field,val in [('ticket.issue','other'),('ticket.truth_join',True),('host','wrong'),('status','build'),('directories',0),
                  ('files',70),('check.runtime_files',795),('check.accepted','f'*64),('check.e_files',6),
                  ('check.packages',165),('check.code',53),('check.recordset','x'),('check.measured_ns',0),('other',1)]:
    v=copy.deepcopy(r)
    dst=v
    for name in field.split('.')[:-1]:dst=dst[name]
    dst[field.split('.')[-1]]=val
    refuse(x.checked,seal(v),fake,payload)
    count+=1
for n in h.EXTRA[:2]:
    v=copy.deepcopy(r)
    v['extra'][n]=None
    refuse(x.checked,seal(v),fake,payload)
    count+=1
print('PC simulated administrative receipt and',count,'negatives. Real UID, time, credentials and live environment untested. No reservation.')
