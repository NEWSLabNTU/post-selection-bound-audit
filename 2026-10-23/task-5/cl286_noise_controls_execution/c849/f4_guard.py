"""Prohibit touching the operational access log before any driver action or path hashing."""
from pathlib import Path
import os,sys
BLOCK=os.path.normcase(os.path.abspath(str(Path(__file__).resolve().parents[2]/'cl149_seed2_usability_gate')))
def install():
    def audit(event,args):
        if event!='open' or not isinstance(args[0],(str,bytes)):return
        p=os.path.normcase(os.path.abspath(os.fsdecode(args[0])))
        if p==BLOCK or p.startswith(BLOCK+os.sep):
            raise PermissionError('CL849: blocked before opening production journal')
        if p.endswith(('.h5','.hdf5')):
            raise PermissionError('CL849: blocked before opening HDF5')
    sys.addaudithook(audit)
