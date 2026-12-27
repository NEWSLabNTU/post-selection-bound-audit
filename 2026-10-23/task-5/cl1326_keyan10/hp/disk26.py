"""Pre-admission, in the existing 241 process only. Does not issue an order."""
import hashlib,os,sys,json
from pathlib import Path
from types import ModuleType
ROOT=Path(__file__).resolve().parent
HP='c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69'
QUOTA='b31bdf1973e80823a2cc77cb77af8670d1331b62db74461c2ae13fbf582a23db'
def need(v):
    if not v: raise ValueError('hold before HP07')
def prepare(*,site,schedule,costs,a01,a02,a02_pin,allocation,commitments,commitments_pin,authenticate,retain):
    """Return the exact pair for scheduler adjudication. Use these same objects in hp25.on_slot."""
    import stat
    path=ROOT/'hp25.py'
    def sha(b):return hashlib.sha256(b).hexdigest()
    need(os.getuid()==os.geteuid()==1000090 and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    st=path.lstat()
    need(path.resolve(strict=True)==path and stat.S_ISREG(st.st_mode) and st.st_nlink==1)
    need(st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o400)
    b=path.read_bytes()
    need(sha(b)==HP and st.st_ctime_ns==path.lstat().st_ctime_ns)
    hp=ModuleType('hp25')
    hp.__file__=str(path)
    exec(compile(b,str(path),'exec',dont_inherit=True),vars(hp))
    k=hp.code(hp.SRC,hp.PIN)
    end=hp.terminal_a02(k,a02,a02_pin)
    check=schedule['k6_status']
    need(check['observed_ns']>=end and check['active_including_replacements']==0)
    need(allocation['parent']==os.getpid())
    need(type(commitments) is bytes and sha(commitments)==commitments_pin)
    record=json.loads(commitments)
    need(record['start_ns']==schedule['start_ns'] and record['end_ns']==schedule['end_ns'])
    need(record['boot']==site['boot'] and record['run']==schedule['run']=='HP07-a01')
    need(authenticate('HP07_DISK',commitments_pin,commitments,allocation) is True)
    q=hp.code(ROOT/'quota26.py',QUOTA)
    left,right,raw=q.bind(site,schedule,unreflected=record['unreflected'],
            site_net_caps=record['site_net_caps'],commitments_sha256=commitments_pin)
    need(sha(raw)==left['quota_basis']==right['quota_basis'])
    need(retain(raw)==sha(raw))
    x,y=k.project(left,right,costs,a01,k.FAILED_E9)
    order=k.order_bytes(allocation,x,y,k.FAILED_E9)
    return hp.on_slot,left,right,order
