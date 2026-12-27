"""Emit a PC source delta, never load or run the candidate."""
from pathlib import Path as P
import difflib,hashlib
d=P(__file__).resolve().parent
t=d.parent
def write(n,b):
    with (d/n).open('xb') as f:f.write(b)
    return hashlib.sha256(b).hexdigest()
s=(t/'cl1316_wf_main/supervisor.py').read_bytes().decode()
new=s.replace('SEAL=fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_SEAL',
'''# 241 unitraj Python lacks the binding. Same Linux memfd and seals. ABI receipt #9666.
MFD_CLOEXEC,MFD_ALLOW_SEALING=1,2
F_ADD_SEALS,F_GET_SEALS=1033,1034
F_SEAL_SEAL,F_SEAL_SHRINK,F_SEAL_GROW,F_SEAL_WRITE=1,2,4,8
SEAL=F_SEAL_WRITE|F_SEAL_GROW|F_SEAL_SHRINK|F_SEAL_SEAL''').replace(
"    return os.memfd_create('wf-private',os.MFD_ALLOW_SEALING|os.MFD_CLOEXEC)",
'''    import ctypes
    need(sys.platform=='linux' and os.uname().machine=='x86_64')
    create=ctypes.CDLL(None,use_errno=True).memfd_create
    create.argtypes=(ctypes.c_char_p,ctypes.c_uint)
    create.restype=ctypes.c_int
    fd=create(b'wf-private',MFD_ALLOW_SEALING|MFD_CLOEXEC)
    if fd<0:raise OSError(ctypes.get_errno(),'memfd_create')
    need(fd>2 and not os.get_inheritable(fd) and fcntl.fcntl(fd,F_GET_SEALS)==0)
    return fd''').replace('    fcntl.fcntl(fd,fcntl.F_ADD_SEALS,SEAL)',
'''    need(fcntl.fcntl(fd,F_ADD_SEALS,SEAL)==0)
    need(fcntl.fcntl(fd,F_GET_SEALS)==SEAL)''').replace('fcntl.F_GET_SEALS','F_GET_SEALS')
pin=write('supervisor.py',new.encode())
write('DELTA.diff',''.join(difflib.unified_diff(s.splitlines(True),new.splitlines(True),'cl1316_wf_main/supervisor.py','cl1318_wf_main/supervisor.py')).encode())
old=(t/'cl1316_keyan10/wf/LAYOUT.tsv').read_bytes()
layout=old.replace(b'08c9097ea852528709ceee7a5db224bcfd5120a5017a8a7fab400047e872a7f0\twf16/supervisor.py\tcl1316_wf_main/supervisor.py',
                  pin.encode()+b'\twf16/supervisor.py\tcl1318_wf_main/supervisor.py')
write('LAYOUT.tsv',layout)
