"""Library for the original authenticated 241 custodian only. No CLI, authorizer, SSH, or discovery.
The host verifies the whole library before import. Choose the sole source route before cold stage.
"""
import hashlib,io,json,os,re,socket,stat,subprocess,sys,time,zipfile
from pathlib import Path
from step_30h_06 import acceptance06 as s3
from step_30h_origin import request_h
from . import order_h as wf, projection_j as pj
from .contract_h import ROLES,need,sha,pin

H=s3.HOME
WF_SH='cef39c3877e82de4d6915589ce9dc89d8fa1c12e7a5a9fddb70e81ffa4603cb4'
def files(route):
    if route=='S3':
        return {'w06.pyz':s3.order_h.PROGRAM,'seed_h.sh':s3.SHELL,'launch_h.sh':request_h.LAUNCHER}
    need(route=='HELD')
    return {'w06.pyz':wf.PROGRAM,'seed_h.sh':WF_SH}

def host():
    import resource,pwd
    need(sys.platform=='linux' and socket.gethostname()==s3.HOST and os.getuid()==os.geteuid()==s3.UID)
    need(pwd.getpwuid(s3.UID).pw_name=='thsxw' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(sys.executable==s3.PY and sha(Path(s3.PY).read_bytes())==s3.EXE and
         sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getenv('CUDA_VISIBLE_DEVICES')=='' and not os.getenv('LD_PRELOAD') and not os.getenv('LD_LIBRARY_PATH'))
    os.umask(0o077)

def roots():
    return tuple(map(s3._dir,(H,H/'orders',H/'keeper',H/'once')))

def code(route):
    return {k:s3._binary(H/k,h) for k,h in files(route).items()}

def checked(body,h):
    need(type(body) is bytes and pin(h) and sha(body)==h)
    return body

def unpack(bundle,independent_pin,route):
    with zipfile.ZipFile(io.BytesIO(checked(bundle,independent_pin))) as z:
        return {k:checked(z.read('cold/'+route+'/'+k),h) for k,h in files(route).items()}

def cold(bundle,independent_pin,route):
    """Exclusive first installation only. Never invoked to check for an earlier installation."""
    try:
        host()
        blobs=unpack(bundle,independent_pin,route)
        need(H.parent==H.parent.resolve(strict=True) and H.parent.stat().st_uid==s3.UID
             and not H.parent.stat().st_mode&0o022)
        os.mkdir(H,0o700)
        s3._dir(H)
        for name in ('orders','keeper','once'):
            os.mkdir(H/name,0o700)
        tag=roots()
        for name,body in blobs.items():s3._put(H,name,body)
        need(code(route)==blobs and roots()==tag)
        return 'CODE_READY'
    except BaseException:return 'HOLD'

def unused(role):
    need(role in ROLES)
    for p in (H/'once'/('W06-'+role),H/'once'/('W06-'+role+'.outer'),
              H/'orders'/(role+'.approved'),H/'orders'/(role+'.json'),H/'keeper'/(role+'.json')):
        try:p.lstat()
        except FileNotFoundError:continue
        raise ValueError('occupied')

def stage_s3_06(*,keeper_bytes,order_bytes,approved_sha256):
    """Existing production path, unchanged original authority, pair and tmux."""
    try:
        host()
        return s3.stage06(keeper_bytes=keeper_bytes,order_bytes=order_bytes,approved_sha256=approved_sha256)
    except BaseException:return 'HOLD'

def prepare_held(role,*,records,verified_release,verified_order,checks,gates,seals,mode,first):
    """No I/O on sources. Accept only original authenticated records from the holder, never reconstruct.
    verified_order may be absent if the verified original release projection itself is authenticated.
    The operator supplies the independently established custody evidence in checks.
    """
    host()
    need(role in ROLES)
    tag=roots()
    unused(role)
    program=code('HELD')['w06.pyz']
    root,release=wf.origin(program)
    need(release==verified_release)
    packet=pj.payload(records)
    _,sources=pj.bind(packet,root,release)
    if verified_order is not None:need(verified_order==sources['order'])
    body,digest=wf.keeper_candidate(role,program_bytes=program,checks=checks,gates=gates,
                     sources=sources,seals=seals,mode=mode,first=first)
    need(tag==roots())
    return Held(role,tag,body,packet),digest

class Held:
    """Original supervised tmux parent. One local worker. No transport through tmux or an SSH command."""
    def __init__(self,role,tag,body,packet):
        self.role,self.tag,self.body,self.packet=role,tag,body,packet
    def submit(self,*,order_bytes,approved_sha256):
        packet,self.packet=self.packet,None
        try:
            host()
            need(type(packet) is bytes and self.tag==roots())
            r=self.role
            unused(r)
            data=code('HELD')
            v=json.loads(self.body)
            _,binding=pj.bind(packet,*wf.origin(data['w06.pyz']))
            need(binding==v['sources'])
            kb,kh=wf.keeper_candidate(r,program_bytes=data['w06.pyz'],checks=v['checks'],gates=v['gates'],
                sources=binding,seals=v['seals'],mode=v['mode'],first=v['first'])
            need(kb==self.body)
            a=json.loads(checked(order_bytes,approved_sha256))
            controls={k:a[k] for k in 'once exclusive original unused unrevoked offline downstream_release'.split()}
            need(wf.order_candidate(r,custody=kh,start=a['start'],until=a['until'],controls=controls)
                 ==(order_bytes,approved_sha256))
            need(a['start']<=time.time_ns()<a['until'] and roots()==self.tag)
            need(os.environ.get('TMUX') and os.environ.get('TMUX_PANE'))
            s3._put(H/'keeper',r+'.json',kb)
            s3._put(H/'orders',r+'.json',order_bytes)
            s3._put(H/'orders',r+'.approved',approved_sha256.encode('ascii')+b'\n')
            need(self.tag==roots() and a['start']<=time.time_ns()<a['until'] and code('HELD')==data)
            env={k:v for k,v in os.environ.items() if k not in ('BASH_ENV','ENV','SHELLOPTS','BASHOPTS')
                 and not k.startswith('BASH_FUNC_')}
            env['PATH']='/usr/bin:/bin'
            done=subprocess.run(['/bin/bash',str(H/'seed_h.sh'),r,approved_sha256],input=packet,
                 stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,cwd=H,env=env,close_fds=True)
            need(done.returncode==0 and roots()==self.tag)
            return 'OUTER_ZERO'
        except BaseException:return 'HOLD'
