"""Block all operational journal reads before imports, hashing or driver actions."""
from pathlib import Path
import os,sys
T5=Path(r'D:\Codex\2026-10-23\task-5')
BLOCKS=[os.path.normcase(str((T5/p).resolve())) for p in ('cl149_seed2_usability_gate','cl846s_cl286_rev11_release_judgement','cl851s_cl286_fable_rev12_judgement')]
def install():
    def hook(event,args):
        if event!='open' or not args or not isinstance(args[0],(str,bytes)):return
        name=os.fsdecode(args[0])
        if name==os.devnull:return
        p=os.path.normcase(str(Path(name).resolve()))
        if any(p==r or p.startswith(r+os.sep) for r in BLOCKS):raise PermissionError('CL849 S6 protected path blocked before open')
        if p.endswith(('.h5','.hdf5')):raise PermissionError('CL849 S6 HDF5 open blocked')
    sys.addaudithook(hook)
