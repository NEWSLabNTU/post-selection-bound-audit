"""241 custodian callback for parent_apply241_r2.run_once. No grant issuance or consumption."""
import os
import stat
import sys
from pathlib import Path


def take_model_once(*, grant_receipt, system, issue, root, name, identity):
    # Called only through the live parent and CL812's ordered take_cg_once.
    # The parent holds the apply lock and owns the durable spend. CL812 checks
    # the independent archive and hashes the returned immutable bytes.
    p = sys.modules['parent241']
    phase = sys.modules['phase']

    def need(ok):
        if not ok:
            raise ValueError('31G private model HOLD')

    need(phase.STARTED and os.getuid() == os.geteuid() == 1000090
         and p.ROOT == Path('/home/thsxw/wf_nuplan_7b_241_a01')
         and p.A == p.ROOT / 'authority' and type(system) is int
         and system in (20261006, 20261007, 20261008)
         and issue == f'P09_CG_31G01_{system}' and name == f'{system}.cg-dev'
         and type(identity) is tuple and len(identity) == 5
         and all(type(v) is int for v in identity) and identity[2] > 0)
    p.read(p.A / 'apply.spent.json', grant_receipt)
    access = p.parse(p.read(p.ROOT / 'apply.access.json'))
    need(access['phase'] == 'apply' and access['grant'] == grant_receipt)
    audit = p.A / f'apply.cg{system}.mode.json'
    p.absent(audit)
    private = Path('/home/thsxw/wf_cg_dev_29o_a02/private')
    need(root.checked() == private)

    def checked(st, mode):
        need(stat.S_ISREG(st.st_mode) and st.st_uid == os.geteuid()
             and st.st_nlink == 1 and stat.S_IMODE(st.st_mode) == mode
             and (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns) == identity[:4])
        return st.st_ctime_ns

    # O_PATH pins the original inode without opening it for reading. The
    # procfs reference always targets this pin, including recovery on failure.
    flags = os.O_PATH | os.O_NOFOLLOW | os.O_CLOEXEC
    directory = os.open(private, flags | os.O_DIRECTORY)
    pin = fd = None
    try:
        ds = os.fstat(directory)
        need((ds.st_dev, ds.st_ino) == (root.device, root.inode)
             and ds.st_uid == os.geteuid() and stat.S_IMODE(ds.st_mode) == 0o700)
        pin = os.open(name, flags, dir_fd=directory)
        ref = f'/proc/self/fd/{pin}'
        need(checked(os.fstat(pin), 0) == identity[4])
        change = dict(grant=grant_receipt, issue=issue, original=list(identity),
                      read_ctime_ns=None, final_ctime_ns=None, restored=False)
        try:
            try:
                os.chmod(ref, 0o400)
                change['read_ctime_ns'] = checked(os.fstat(pin), 0o400)
                fd = os.open(ref, os.O_RDONLY | os.O_CLOEXEC)
            finally:
                # Restore before reading, logging or returning, even on open failure.
                if fd is not None:
                    try:
                        os.fchmod(fd, 0)
                    except OSError:
                        os.chmod(ref, 0)
                elif stat.S_IMODE(os.fstat(pin).st_mode) != 0:
                    os.chmod(ref, 0)
                end = checked(os.fstat(pin), 0)
                change.update(final_ctime_ns=end, restored=True)
        finally:
            p.put(audit, change)
        need(checked(os.fstat(fd), 0) == end)
        with os.fdopen(fd, 'rb', closefd=False) as src:
            blob = src.read(identity[2] + 1)
        need(len(blob) == identity[2] and checked(os.fstat(fd), 0) == end
             and checked(os.stat(name, dir_fd=directory, follow_symlinks=False), 0) == end
             and root.checked() == private)
        return blob
    finally:
        try:
            if fd is not None:
                os.close(fd)
        finally:
            try:
                if pin is not None:
                    os.close(pin)
            finally:
                os.close(directory)
