"""Fileobj write limits adapted from E; not a kernel filesystem quota."""
import os
from pathlib import Path
from h5_contract import Rejected, encoded, plain_path
from native_h5_ledger_adapter import tree_allocated_bytes

class Quota:
    def __init__(self, root, file_caps, total, reserved, session):
        self.root = plain_path(root); self.caps = dict(file_caps)
        self.total, self.reserved, self.session = total, reserved, session
        if any(Path(n).name != n for n in self.caps): raise Rejected('flat publication filenames only')

    def check(self, path=None, size=None, authorize=False):
        files = list(self.root.iterdir())
        if any(p.is_symlink() or not p.is_file() or p.name not in self.caps for p in files):
            raise Rejected('unknown/non-file publication artifact')
        sizes = {p.name:p.stat().st_size for p in files}
        growth = 0
        if path is not None:
            path = plain_path(path)
            if path.parent != self.root or path.name not in self.caps: raise Rejected('write outside artifact list')
            if type(size) is not int or size < 0: raise Rejected('file size')
            growth = max(0, size-sizes.get(path.name,0)); sizes[path.name] = size
        if any(n > self.caps[k] for k,n in sizes.items()) or sum(sizes.values()) > self.total:
            raise Rejected('logical file/recording limit before write')
        actual = tree_allocated_bytes(self.root)
        if actual > self.reserved: raise Rejected('actual allocation exceeds reservation')
        if authorize:
            self.session.before_chunk(growth)  # allocation rounding/margin by existing API
        else:
            self.session.checkpoint()  # final allocation rechecked, no implicit extension

    def write_json(self, name, value):
        data = encoded(value)
        with BoundedFile(self, self.root/name) as f:
            f.write(data); f.flush(); os.fsync(f.fileno())
        self.check()

class BoundedFile:
    def __init__(self, quota, path):
        self.quota, self.path = quota, Path(path)
        quota.check(path, 0, True)
        self.handle = self.path.open('x+b', buffering=0)
    def write(self, data):
        size = max(self.path.stat().st_size, self.handle.tell()+len(data))
        self.quota.check(self.path, size, True)
        return self.handle.write(data)
    def truncate(self, size=None):
        size = self.handle.tell() if size is None else size
        self.quota.check(self.path, size, True)
        return self.handle.truncate(size)
    def __getattr__(self, name): return getattr(self.handle, name)
    def __enter__(self): return self
    def __exit__(self, *args): self.handle.close()

def runtime_write(path, data, guard, limits):
    path = plain_path(path)
    if guard.task_root not in path.parents: raise Rejected('runtime write scope')
    if len(data) > limits['runtime_file_bytes']: raise Rejected('runtime control file limit')
    paths = list(guard.task_root.rglob('*'))
    if sum(p.is_file() for p in paths) >= limits['runtime_files']: raise Rejected('runtime file slots')
    if 1+sum(p.is_dir() for p in paths) > limits['runtime_dirs']: raise Rejected('runtime directory slots')
    guard.authorize_remaining()
    with path.open('xb') as f: f.write(data); f.flush(); os.fsync(f.fileno())
    guard.authorize_remaining()

class WorkerLedger:
    """Worker capability: no reserve, extend, close_held or commit method."""
    def __init__(self, client, tokens): self._client, self.tokens = client, set(tokens)
    def _check(self, kwargs):
        if kwargs.get('token') not in self.tokens: raise Rejected('worker token outside request')
    def status(self): return self._client.status()
    def authorize_write(self, **kwargs): self._check(kwargs); return self._client.authorize_write(**kwargs)
    def hold(self, **kwargs): self._check(kwargs); return self._client.hold(**kwargs)
