"""CL1330 fit custodian only. Bind in the original verified service, not the cold tree.

The verified bootstrap supplies the live authority, independent confirmer, pinned
desk bytes and its private append descriptor for this apply grant. Only the
custodian sees the metadata record. The cold application receives no paths.
"""
from contextlib import ExitStack
import fcntl
import json
import os
import stat
from types import MappingProxyType, SimpleNamespace

import archive22
from custody import Apply241, digest, require, transition


def _identity(st):
    return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_uid, st.st_gid,
            stat.S_IFMT(st.st_mode), st.st_nlink)


def _change_record(fd, grant, seed, kind, event, original, temporary=None, final=None):
    def snapshot(st):
        if st is not None:
            return dict(dev=st.st_dev, ino=st.st_ino, size=st.st_size,
                        mtime_ns=st.st_mtime_ns, ctime_ns=st.st_ctime_ns,
                        mode=stat.S_IMODE(st.st_mode))
    record = dict(grant=grant, system=seed, subject=kind, event=event,
                  original=snapshot(original), temporary=snapshot(temporary), final=snapshot(final))
    line = (json.dumps(record, separators=(',', ':')) + '\n').encode('ascii')
    while line:
        written = os.write(fd, line)
        require(written > 0)
        line = line[written:]
    os.fsync(fd)


def _get_handle(anchor, *, directory, changes_fd, grant, seed):
    """Only the pinned directory gets search and only the pinned file gets read.

    O_PATH pins without reading. Linux fchmod cannot operate on O_PATH, so use
    this process's own pinned fd reference, never a new lookup of the old path.
    """
    before = os.fstat(anchor)
    require(before.st_uid == os.geteuid() == os.getuid() == 1000090
            and stat.S_IMODE(before.st_mode) == 0)
    if directory:
        require(stat.S_ISDIR(before.st_mode))
        kind, mode = 'S-directory', 0o100
    else:
        require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1)
        kind, mode = 'S-handoff', 0o400
    ref = f'/proc/self/fd/{anchor}'
    opened = temporary = final = None
    _change_record(changes_fd, grant, seed, kind, 'before', before)
    current = os.fstat(anchor)
    require(_identity(current) == _identity(before) and current.st_mode == before.st_mode
            and current.st_ctime_ns == before.st_ctime_ns)
    try:
        try:
            os.chmod(ref, mode)
            temporary = os.fstat(anchor)
            require(_identity(temporary) == _identity(before)
                    and stat.S_IMODE(temporary.st_mode) == mode)
            if directory:
                opened = os.open('HANDOFF.bin', os.O_PATH | os.O_NOFOLLOW | os.O_CLOEXEC,
                                 dir_fd=anchor)
            else:
                opened = os.open(ref, os.O_RDONLY | os.O_CLOEXEC | os.O_NONBLOCK)
        finally:
            # No logging, reading or decoding between obtaining the handle and
            # revoking access. This also runs if chmod, fstat or open failed.
            restored = False
            try:
                try:
                    os.chmod(ref, 0)
                finally:
                    final = os.fstat(anchor)
                require(final.st_mode == before.st_mode and _identity(final) == _identity(before))
                restored = True
            finally:
                _change_record(changes_fd, grant, seed, kind,
                               'restored' if restored else 'restore-unverified',
                               before, temporary, final)
        return opened, final
    except BaseException:
        if opened is not None:
            os.close(opened)
        raise


def _member(row, root_id=None, *, changes_fd=None, grant=None):
    # CODE43 launch241:57-58, supervisor:173-208,380-391; worker:341-359.
    seed = row['system']
    require(type(seed) is int and seed in archive22.SEEDS)
    require(row['launch_id'] == f'wf{seed}_a01')
    walk = os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    with ExitStack() as stack:
        def enter(name, parent=None):
            fd = os.open(name, walk, dir_fd=parent)
            stack.callback(os.close, fd)
            return fd

        root = enter('/')
        for part in ('home', 'thsxw', 'cl788', 'wf1302b', 'runs', str(seed)):
            root = enter(part, root)
        st = os.fstat(root)
        identity = (st.st_dev, st.st_ino)
        if root_id is None:
            parent = enter(row['launch_id'], enter('public', root))
            fd = os.open('RECEIPT.json', os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
                         | os.O_NONBLOCK, dir_fd=parent)
            stack.callback(os.close, fd)
            before = os.fstat(fd)
            require(stat.S_ISREG(before.st_mode) and stat.S_IMODE(before.st_mode) == 0o444)
        else:
            require(root_id == identity and grant and changes_fd is not None)
            sealed = enter('sealed', root)
            parent = enter(f's{seed}', sealed)
            # Reseal the directory before granting the file any read access.
            meta, directory = _get_handle(parent, directory=True, changes_fd=changes_fd,
                                          grant=grant, seed=seed)
            stack.callback(os.close, meta)
            fd, before = _get_handle(meta, directory=False, changes_fd=changes_fd,
                                     grant=grant, seed=seed)
            stack.callback(os.close, fd)
            held = os.fstat(fd)
            require(_identity(held) == _identity(before) and held.st_mode == before.st_mode
                    and held.st_ctime_ns == before.st_ctime_ns)
        with os.fdopen(fd, 'rb', closefd=False) as src:
            raw = src.read()
        if root_id is None:
            after = os.stat('RECEIPT.json', dir_fd=parent, follow_symlinks=False)
        else:
            # The sealed directory is already 000. Never traverse it again.
            now = os.stat(f's{seed}', dir_fd=sealed, follow_symlinks=False)
            require(_identity(now) == _identity(directory) and now.st_mode == directory.st_mode
                    and now.st_ctime_ns == directory.st_ctime_ns)
            after = os.fstat(fd)
        require(_identity(before) == _identity(after) and before.st_mode == after.st_mode
                and before.st_size == len(raw) == after.st_size
                and before.st_ctime_ns == after.st_ctime_ns)
        return raw, identity


class FitArchive241(Apply241):
    """Service-side implementation of the existing Apply241 witness interface."""
    def __init__(self, authority, confirmer, desk, *, changes_fd):
        super().__init__(authority, confirmer, archive22, desk)
        # Borrow the original service's private change record. Never create a
        # file or substitute stdout, a public receipt or the scientific sink.
        require(type(changes_fd) is int and changes_fd > 2)
        log = os.fstat(changes_fd)
        flags = fcntl.fcntl(changes_fd, fcntl.F_GETFL)
        require(stat.S_ISREG(log.st_mode) and log.st_uid == os.geteuid()
                and (log.st_mode & 0o077) == 0 and (flags & os.O_APPEND)
                and (flags & os.O_ACCMODE) in (os.O_WRONLY, os.O_RDWR))
        self._changes_fd = changes_fd

    @transition
    def verified_first_success(self, **query):
        seeds = self.archive.SEEDS
        require(self.receipt and self.public < len(seeds)
                and query['system'] == seeds[self.public] and query['grant_receipt'] == self.receipt)
        evidence = self.confirmer.authenticated_evidence(**query)
        require(self.archive.matches(self.desk, query=query, verified_token=self.receipt,
                verified_item13=self.grant[2], authenticated_evidence=evidence) is True)
        row = self.archive.inspect(self.desk, seeds[self.public])
        raw, root_id = _member(row)
        receipt = digest(raw)
        require(receipt == row['receipt'])
        obj = json.loads(raw)
        require(obj['schema'] == 'cl449-blindfit-receipt-v1'
                and obj['entry_version'] == 'cl1025-wf-blindfit-1.0'
                and obj['status'] == 'SUCCESS' and obj['receipt_utc'] == row['receipt_utc']
                and type(obj['system']) is int
                and all(type(obj[k]) is int and obj[k] == 0 for k in ('exit_status', 'nonfinite_flag')))
        locked = MappingProxyType(dict(system=obj['system'], launch_id=obj['launch_id'],
            receipt=receipt, binding=obj['binding_sha256'], manifest=obj['code_manifest_sha256'],
            handoff=obj['handoff_sha256'], grant_receipt=self.receipt,
            confirmation=evidence['attestation']))
        require(locked == query)
        self.public += 1

        def read_sealed(**match):
            require(match == locked)
            blob, _ = _member(row, root_id, changes_fd=self._changes_fd,
                              grant=locked['grant_receipt'])
            return blob

        # Apply241._take requires all three successes and opened staging, spends
        # the ordered slot before reading, and hashes the same bytes it returns.
        witness = SimpleNamespace(locked_and_archived_for=locked, take_handoff_once=read_sealed)

        def take_handoff_once(**match):
            return self._take(locked, witness, match)

        return SimpleNamespace(locked_and_archived_for=locked, public_bytes=raw,
                               take_handoff_once=take_handoff_once)
