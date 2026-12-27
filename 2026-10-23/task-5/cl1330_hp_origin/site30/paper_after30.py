"""Independent post-closure call, no CLI. Never run inside the label process or while the register is live.
The caller owns the already verified, pinned PC close and the isolated ordinary namespace.
There is no registration, retry, re-opening of retained data or access to an event or study log here.
"""
from dataclasses import asdict
import json,os,stat
from types import SimpleNamespace as NS
from pathlib import PurePosixPath
import authority30 as A
from custody30.channel import C,H,need,decode
from site_entry import Binding
import exchange30 as X
from isolation import Ordinary

NAMES=('RESULTS_MAIN.json','RESULTS_DESCRIPTIVE.json','SCENE_AGGREGATES.json')
def check(b,post,done):
    r=b.fields()
    need(b.bundle==A.BUNDLE and b.disclosure in ('A','C'))
    need(r['run_dir']==A.FORMAL and r['run_root']==A.ROOT)
    need(r['config']==A.SITE+'/label_ac.json' and r['release']==A.SITE+'/RELEASE')
    need(r['release_sha256']==H(A.release_bytes(r['config_sha256'])))
    p,f=json.loads(post),json.loads(done)
    result=f['results']
    x=dict(binding=b.fingerprint(),receipt=result['WRITE_RECEIPT.json'],main_seal=result['MAIN_SEAL.json'],
           post=H(post),final=H(done),access=p['1_access_record']['sha256'],server=p['3_server_log']['sha256'],
           main=result[NAMES[0]],descriptive=result[NAMES[1]],scene=result[NAMES[2]],write=f['retention_write_sha256'],
           forwards=f['timing']['forwards'],seconds=f['seconds'],forward_seconds=f['timing']['seconds'],
           time=f['time'],last_time=p['2_event_log']['last_time'],written=p['written'])
    need(X.log_inputs(b,x)==(post,done))
    return x

def desktop(b,post,done,receipt,complete,log_sha):
    """Only after the original PC ledger end and its durable complete.json.
    b is Station.b from the accepted parked frame. All byte arguments are administrative.
    """
    a=decode(receipt)
    c=decode(complete)
    summary=X.digest(a['summary'])
    need(a==dict(binding=b.fingerprint(),summary=summary))
    need(set(c)=={'summary','log','time'} and c['summary']==summary and c['log']==X.digest(log_sha))
    x=check(b,post,done)
    bind=asdict(b)
    bind['expected_json']=b.expected_json.hex()
    return C(dict(binding=bind,closure=H(complete),summary=summary,x=x))

def read_three(tags):
    """Point reads under the exact ordinary root. Never follow a symlink or enumerate a directory."""
    need(len(tags)==3)
    flags=os.O_CLOEXEC|os.O_NOFOLLOW|os.O_RDONLY
    d=os.open('/',flags|os.O_DIRECTORY)
    try:
        for part in PurePosixPath(A.ROOT).parts[1:]:
            nextfd=os.open(part,flags|os.O_DIRECTORY,dir_fd=d)
            os.close(d)
            d=nextfd
        verified=[]
        for name,want in zip(NAMES,tags):
            fd=os.open(name,flags|os.O_NONBLOCK,dir_fd=d)
            with os.fdopen(fd,'rb') as f:
                z=os.fstat(f.fileno())
                need(stat.S_ISREG(z.st_mode) and z.st_nlink==1 and stat.S_IMODE(z.st_mode)==0o600)
                need(z.st_uid==os.geteuid()==1000090 and z.st_size>0)
                raw=f.read(z.st_size+1)
                after=os.fstat(f.fileno())
                need(len(raw)==z.st_size==after.st_size and after.st_ctime_ns==z.st_ctime_ns)
                need(H(raw)==want)
                verified.append(raw)
        return verified
    finally:os.close(d)

def ordinary_return(authorized_sha,packet,namespace):
    """Called only by the trusted ordinary controller with the separately authenticated PC digest.
    No path or names are taken from the packet. Return only the limited projection.
    """
    need(isinstance(namespace,Ordinary) and X.digest(authorized_sha)==H(packet))
    data=decode(packet)
    need(set(data)=={'binding','closure','summary','x'})
    X.digest(data['closure'])
    X.digest(data['summary'])
    fields=data['binding']
    b=Binding(**dict(fields,expected_json=bytes.fromhex(fields['expected_json'])))
    b.verify(b.identity,namespace.plan,b.run)
    need(namespace.plan.leaf==A.LEAF and namespace.plan.order==A.ORDER)
    x=data['x']
    post,done=X.log_inputs(b,x)
    need(check(b,post,done)==x)
    need(namespace.allow(*(A.ROOT+'/'+n for n in NAMES)) is True)
    import paper30
    arrays=read_three((x['main'],x['descriptive'],x['scene']))
    return paper30.project(b,x,*arrays)
