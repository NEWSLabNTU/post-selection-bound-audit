"""S11 local scratch containment; not a remote authority replacement."""
import json,os,sys
from pathlib import Path

def install_io_guard(root):
    root=Path(root).resolve(); witness=root/'main_witness'
    fd=os.open(str(witness/('GUARD_%d.jsonl'%os.getpid())),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    write_flags=os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND
    def reject(event,paths):
        os.write(fd,(json.dumps({'event':event,'paths':list(map(str,paths)),'reason':'S11 forbidden filesystem operation'})+'\n').encode())
        raise PermissionError('S11 forbidden filesystem operation: '+event)
    def path(v):return Path(os.fsdecode(v)).resolve()
    def allowed(p):
        return p.parent==witness and (p.name in ('child_auth.json','ownership.json','child_trace.json','publication_source.txt','returned_receipt.json','transport.json','closeout.json') or p.name.startswith('CL822_SCOPE_') and p.suffix=='.jsonl')
    def audit(event,args):
        if event=='open' and isinstance(args[0],(str,bytes,os.PathLike)):
            p=path(args[0])
            if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md':reject(event,[p])
            if args[2]&write_flags and not allowed(p):reject(event,[p])
        elif event in ('os.link','os.symlink','os.rename'):
            reject(event,[path(v) for v in args[:2]])
        elif event in ('os.remove','os.rmdir'):
            reject(event,[path(args[0])])
        elif event=='os.mkdir':
            p=path(args[0])
            if p!=witness:reject(event,[p])
    sys.addaudithook(audit)

