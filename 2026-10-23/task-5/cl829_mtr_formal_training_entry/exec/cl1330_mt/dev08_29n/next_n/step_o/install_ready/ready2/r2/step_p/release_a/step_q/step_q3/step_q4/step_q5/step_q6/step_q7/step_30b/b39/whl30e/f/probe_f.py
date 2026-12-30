"""Embedded only in the future installed-software request. No data API calls."""
import importlib
from importlib.machinery import ExtensionFileLoader, PathFinder, SourceFileLoader
import os
import stat
import sys
from types import ModuleType


def record(path, expected_row):
    need(path == expected_row['path'] == expected_row['real'] == os.path.realpath(path),
         'physical path')
    with open(path, 'rb', opener=lambda p,f: os.open(p,f|os.O_NOFOLLOW|os.O_NONBLOCK)) as raw:
        before = os.fstat(raw.fileno())
        need(stat.S_ISREG(before.st_mode), 'regular')
        h = hashlib.sha256()
        for block in iter(lambda:raw.read(262144),b''):
            h.update(block)
        after = os.stat(path, follow_symlinks=False)
        def key(s):
            return (s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns)
        need(key(before) == key(after) == key(os.fstat(raw.fileno())), 'changed')
    row = dict(path=path,real=path,sha256=h.hexdigest())
    need(row == expected_row, 'bytes')
    return row


def inspect_loaded(c, name, obj, read):
    native = name != 'h5py'
    row = c['available'].get(name) if native else c['entry']
    need(row is not None and type(obj) is ModuleType, 'module')
    loader = obj.__loader__
    need(isinstance(loader, ExtensionFileLoader if native else SourceFileLoader)
         and obj.__spec__.loader is loader and loader.name == name == obj.__name__ == obj.__spec__.name
         and loader.path == obj.__spec__.origin == obj.__file__ == row['path'], 'loader')
    return read(loader.path, row)


class Filter:
    # Only the normal imports of the installed package. Do not import the catalogue.
    def __init__(self,c,read):
        self.c,self.read,self.seen,self.failed = c,read,set(),False

    def find_spec(self,fullname,path=None,target=None):
        if fullname != 'h5py' and not fullname.startswith('h5py.'):
            return None
        try:
            spec = PathFinder.find_spec(fullname,path,target)
            if spec is None:
                return None
            if fullname == 'h5py':
                need(isinstance(spec.loader,SourceFileLoader),'entry loader')
                self.read(spec.origin,self.c['entry'])
            elif (isinstance(spec.loader,ExtensionFileLoader) or
                  fullname in self.c['available'] or str(spec.origin).endswith('.so')):
                need(fullname in self.c['available'] and
                     isinstance(spec.loader,ExtensionFileLoader),'unlisted loader')
                self.read(spec.origin,self.c['available'][fullname])
                self.seen.add(fullname)
            return spec
        except BaseException:
            self.failed = True
            raise


def collect(c, modules, guard, read):
    obj = modules['h5py']
    entry = inspect_loaded(c,'h5py',obj,read)
    rows = {}
    for name, mod in tuple(modules.items()):
        if name.startswith('h5py.') and (name in c['available'] or
                isinstance(getattr(mod,'__loader__',None),ExtensionFileLoader) or
                str(getattr(mod,'__file__','')).endswith('.so')):
            rows[name] = inspect_loaded(c,name,mod,read)
    need(not guard.failed and guard.seen == set(rows),'load trace')
    api = {k:getattr(obj,k).__module__+'.'+getattr(obj,k).__name__ for k in c['api']}
    return dict(entry=entry, native=rows, api=api, version=obj.__version__)


def installed(c):
    host = os.uname().nodename
    need(host == c['host'] and sys.flags.isolated and sys.flags.no_site and
         sys.dont_write_bytecode and sys.implementation.name == 'cpython' and
         sys.version_info[:2] == (3,10) and sys.version_info.releaselevel == 'final','runtime')
    binary = c['exe']['path']
    prefix = os.path.dirname(os.path.dirname(binary))
    need(sys.executable == binary == os.path.realpath('/proc/self/exe') and
         sys.prefix == sys.base_prefix == prefix, 'interpreter')
    exe = record(binary, c['exe'])
    site = prefix+'/lib/python3.10/site-packages'
    need(not any(x == 'h5py' or x.startswith('h5py.') for x in sys.modules), 'preloaded')
    sys.path.append(site)
    guard = Filter(c,record)
    sys.meta_path.insert(0,guard)
    importlib.import_module('h5py')
    observed = collect(c,sys.modules,guard,record)
    return attest(c,dict(observed,exe=exe,host=host))


if __name__ == '__main__':
    try:
        sys.stdout.buffer.write(installed(CONTRACT))
        sys.stdout.buffer.flush()
    except BaseException:
        raise SystemExit(74) from None
