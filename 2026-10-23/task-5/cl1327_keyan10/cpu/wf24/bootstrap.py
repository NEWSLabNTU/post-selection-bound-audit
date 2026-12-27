"""Trusted outer invokes this callable in-process after authenticating the owner, deployment and pins.
Not a CLI. This file is part of the external wrapper, outside the fixed wf16 package.
"""
from pathlib import Path
import hashlib,os,sys,types,resource,stat
RELEASE='0e25b12a587dd19912880f2b38a68dbb897c30e02230ee3acab451e5deb0d5e1'
def enter(authenticated_envelope_sha):
    if (not sys.flags.isolated or not sys.dont_write_bytecode or sys.flags.optimize or
        os.getuid()!=1000090 or os.geteuid()!=1000090 or os.nice(0)!=19 or
        resource.getrlimit(resource.RLIMIT_CORE)[0] or os.environ.get('CUDA_VISIBLE_DEVICES')!='' or
        not all(os.path.samefile('/proc/self/fd/'+str(i),os.devnull) for i in range(3)) or
        any(k.split('.')[0]=='wf16' for k in sys.modules)):
        raise ValueError('outer isolation hold')
    p=Path.cwd()/'wf16/original_release.py'
    st=p.lstat()
    if (p.resolve(strict=True)!=p or p.parent.parent.parent!=Path('/home/thsxw') or
        st.st_uid!=os.geteuid() or st.st_nlink!=1 or not stat.S_ISREG(st.st_mode) or stat.S_IMODE(st.st_mode)!=0o600):
        raise ValueError('outer path hold')
    raw=p.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=RELEASE:
        raise ValueError('outer pin hold')
    k='wf16.original_release'
    module=types.ModuleType(k)
    module.__file__=str(p)
    sys.modules[k]=module
    exec(compile(raw,str(p),'exec'),vars(module))
    return module.dispatch(authenticated_envelope_sha)
