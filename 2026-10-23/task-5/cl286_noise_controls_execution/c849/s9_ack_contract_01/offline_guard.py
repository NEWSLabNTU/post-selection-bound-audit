"""S9 offline acceptance: prohibit network/process execution and writes outside S9."""
import os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
T5=ROOT.parents[2]
PROTECTED=tuple((T5/name).resolve() for name in ('cl149_seed2_usability_gate','cl846s_cl286_rev11_release_judgement','cl851s_cl286_fable_rev12_judgement'))
def install():
    def audit(event,args):
        if event.startswith('socket.') or event in ('subprocess.Popen','os.system','os.posix_spawn','os.fork','os.exec'):
            raise PermissionError('S9 offline-only acceptance: '+event)
        paths=[]
        if event=='open' and isinstance(args[0],(str,bytes,os.PathLike)):
            value=os.fsdecode(args[0])
            if value==os.devnull:return
            p=Path(value).resolve()
            if any(p.is_relative_to(root) for root in PROTECTED) or p.suffix.lower() in ('.h5','.hdf5'):
                raise PermissionError('S9 protected file blocked before open')
            mode=args[1];flags=args[2]
            writing=(isinstance(mode,str) and any(x in mode for x in 'wax+')) or (isinstance(flags,int) and bool(flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)))
            if writing:paths=[args[0]]
        elif event in ('os.mkdir','os.remove','os.rmdir','os.chmod','os.utime','os.truncate'):
            paths=[args[0]]
        elif event in ('os.rename','os.link','os.symlink'):
            paths=list(args[:2])
        for value in paths:
            if not isinstance(value,(str,bytes,os.PathLike)):raise PermissionError('S9 unbound write descriptor')
            if not Path(os.fsdecode(value)).resolve().is_relative_to(ROOT):raise PermissionError('S9 write outside new workspace')
    sys.addaudithook(audit)
