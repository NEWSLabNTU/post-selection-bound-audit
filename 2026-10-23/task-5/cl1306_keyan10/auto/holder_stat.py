"""Proposed 241 custody inventory only. No file open, digest, traversal or authorization."""
import os, stat, sys
SEEDS = (20261006,20261007,20261008)
W = '/home/thsxw/cl999_ho7b_decision/'
C = '/home/thsxw/cl131/cl1005_multiobj/heldout/prelabel/a1/'
TARGETS = {
    'heldout': [(W+'cache',None,None)] +
               [(W+'ledger_s%d'%s,None,None) for s in SEEDS] +
               [(W+'inputs/window_attributes.csv',495319,None)] +
               [(W+'inputs/handoffs/s%d.bin'%s,236889,0o400) for s in SEEDS] +
               [(W+'private_ho7b_a1',None,0o700)],
    'combo': [(C+'prelabel_%d.npz'%s,35478528,0o600) for s in SEEDS],
}
def check(role):
    # Both paths and role are bound by the respective existing custodian's ticket.
    # Stop on any unexpected result. Existence does not establish custody or content.
    parents=set()
    for path,size,mode in TARGETS[role]:
        p=''
        for component in path.split('/')[1:-1]:
            p+='/'+component
            if p not in parents:
                if not stat.S_ISDIR(os.lstat(p).st_mode):return False
                parents.add(p)
        a=os.lstat(path)
        if a.st_uid!=os.geteuid():return False
        if size is None:
            if not stat.S_ISDIR(a.st_mode):return False
        elif not stat.S_ISREG(a.st_mode) or a.st_size!=size:return False
        if mode is not None and stat.S_IMODE(a.st_mode)!=mode:return False
    return True
if __name__=='__main__':
    try:
        ok=len(sys.argv)==2 and sys.argv[1] in TARGETS and check(sys.argv[1])
    except BaseException:
        ok=False
    print('METADATA_MATCH' if ok else 'HOLD',flush=True)
    raise SystemExit(0 if ok else 41)
