nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 - <<'P06_LOAD_F'
CONTRACT = {'host': 'newslab-server-241', 'version': '3.16.0', 'entry': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/__init__.py', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/__init__.py', 'sha256': 'd4a46803087247cef67ee34a4d98d797be2f55b1f9230bc5f8a1fa358f8d1b87'}, 'available': {'h5py._conv': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_conv.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_conv.cpython-310-x86_64-linux-gnu.so', 'sha256': '5bd86d2b89bd8e5be1b22e779107c2bc96f4c4f64bb5f6ffd580397be78b22a7'}, 'h5py._errors': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_errors.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_errors.cpython-310-x86_64-linux-gnu.so', 'sha256': '9d6c72878cc4f4e9578204af3859acf4410127a55a4929c115ab9785d157195d'}, 'h5py._npystrings': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_npystrings.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_npystrings.cpython-310-x86_64-linux-gnu.so', 'sha256': '42e249b8584516601776cbd73c42b2882465cf13c4798e0ddcd177d380056530'}, 'h5py._objects': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_objects.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_objects.cpython-310-x86_64-linux-gnu.so', 'sha256': '100b9545d5f3fca6abc3ea8a8fb35c6695f278dba76d0654b869204ede5981d9'}, 'h5py._proxy': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_proxy.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_proxy.cpython-310-x86_64-linux-gnu.so', 'sha256': '997d76106a39824bba2a958d09d7118725363cb59b461198e9328a5595748f71'}, 'h5py._selector': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_selector.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/_selector.cpython-310-x86_64-linux-gnu.so', 'sha256': '129d80394efc658482d4985b7b73f7fa74a36f9149cbe7680698ec6eec1a9a6d'}, 'h5py.defs': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/defs.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/defs.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c6d19fa8f03b97343a2bf464db8d838a81564bb52199444c4af70643c2d3fd47'}, 'h5py.h5': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c507da682b037863c3b44000392a11d1886461b5eb427d8cfb1761557952a4a8'}, 'h5py.h5a': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5a.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5a.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c4a08fbf3d626893b3bc8c87f5b24f3bce31528b888ec36bc28e23e9cd12a962'}, 'h5py.h5ac': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ac.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ac.cpython-310-x86_64-linux-gnu.so', 'sha256': '952771c2b2fe7d2620a2b1080910225d28aaddd3935e476e6042fae9c169e638'}, 'h5py.h5d': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5d.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5d.cpython-310-x86_64-linux-gnu.so', 'sha256': '03a515b43289dd039d2e4aefdeca817b91c546d46bc5cb8b18a4795d4d5cddc2'}, 'h5py.h5ds': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ds.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5ds.cpython-310-x86_64-linux-gnu.so', 'sha256': '980ccfe5fb79849944978aca9655ca209d0fac803e113cce0fba1c4238255129'}, 'h5py.h5f': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5f.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5f.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c51a597aaf10c3304dae19942743842515226bbdf5a766c00940c0882843a1fd'}, 'h5py.h5fd': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5fd.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5fd.cpython-310-x86_64-linux-gnu.so', 'sha256': 'abcb7dd85ff29add3fbf9e0172c93c64dde06674a994701f7e0e512acb60fbbb'}, 'h5py.h5g': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5g.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5g.cpython-310-x86_64-linux-gnu.so', 'sha256': '9f77d4a74f443abe3a2711264c201058669f127e195845c2da9d9952ac157681'}, 'h5py.h5i': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5i.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5i.cpython-310-x86_64-linux-gnu.so', 'sha256': 'd245a890daf4f09e31259d2ec0753da8e0a714c8d19ea1405c4a0ef5cbe9918d'}, 'h5py.h5l': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5l.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5l.cpython-310-x86_64-linux-gnu.so', 'sha256': 'ae197c60969d9e9cfe1727b210f76e21c6d4a347b70952c4743a215de094047b'}, 'h5py.h5o': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5o.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5o.cpython-310-x86_64-linux-gnu.so', 'sha256': '047666375751a3a872b9939af767d4abe145b7b84488e99d3cf8d661dd89e11a'}, 'h5py.h5p': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5p.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5p.cpython-310-x86_64-linux-gnu.so', 'sha256': '4e8a0e33a9da58a98c2af17371b633f0680f53ff5bee7c464b5362926d8d2b96'}, 'h5py.h5pl': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5pl.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5pl.cpython-310-x86_64-linux-gnu.so', 'sha256': '1e4d02ed39eab3b3f540765b5e08a44be412e006fab358094b162f64c6579a0f'}, 'h5py.h5r': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5r.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5r.cpython-310-x86_64-linux-gnu.so', 'sha256': 'a20d6299dc385ff5dd2217f705b814f1ef97237fa38ebf371cddb1fc991e131f'}, 'h5py.h5s': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5s.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5s.cpython-310-x86_64-linux-gnu.so', 'sha256': 'c05095e6248b9659dac02f0a9655279d1dc3672b01f048cb130a124483fca09c'}, 'h5py.h5t': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5t.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5t.cpython-310-x86_64-linux-gnu.so', 'sha256': '0a133ca076afdc127641621fabd522e1b7bfaaf136f8d70fabfd9b8e78e18fce'}, 'h5py.h5z': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5z.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/h5z.cpython-310-x86_64-linux-gnu.so', 'sha256': '7df34becf4926b9fc5da179fa37dc18e4f2b2c203479ab89a54a6ec8fb49a637'}, 'h5py.utils': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/utils.cpython-310-x86_64-linux-gnu.so', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/h5py/utils.cpython-310-x86_64-linux-gnu.so', 'sha256': '691357b186fe1deb78e99838eb803e6627dfa2c6d11f1991a72877bd878b16db'}}, 'prior': 'a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf', 'exe': {'path': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10', 'real': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10', 'sha256': '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'}, 'required': ['h5py._conv', 'h5py._errors', 'h5py._objects', 'h5py._selector', 'h5py.h5', 'h5py.h5a', 'h5py.h5d', 'h5py.h5ds', 'h5py.h5f', 'h5py.h5fd', 'h5py.h5g', 'h5py.h5i', 'h5py.h5l', 'h5py.h5o', 'h5py.h5p', 'h5py.h5pl', 'h5py.h5r', 'h5py.h5s', 'h5py.h5t', 'h5py.h5z'], 'api': {'File': 'h5py._hl.files.File', 'HardLink': 'h5py._hl.group.HardLink', 'Dataset': 'h5py._hl.dataset.Dataset'}, 'wheel': '8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d', 'roster': '800942eb15304bfc1cafb6165662515753f806327c0a9a9f2906923621707508', 'projection': '6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700'}
"""Offline and embedded check of observed software records. No I/O."""
import hashlib
import json


def need(ok, name):
    if not ok:
        raise ValueError(name)


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(',', ':'))+'\n').encode('ascii')


def hx(data):
    return hashlib.sha256(data).hexdigest()


def selected(contract, names):
    need(type(names) is list and all(type(n) is str for n in names), 'names')
    need(names == sorted(set(names)), 'ordering')
    need(set(contract['required']) <= set(names), 'required')
    need(set(names) <= set(contract['available']), 'unlisted')
    return {n: contract['available'][n] for n in names}


def attest(c, observed):
    names = sorted(observed['native'])
    rows = selected(c, names)
    need(observed['entry'] == c['entry'], 'entry')
    need(observed['native'] == rows, 'extension')
    need(observed['version'] == c['version'], 'version')
    need(observed['api'] == c['api'], 'api')
    need(observed['exe'] == c['exe'] and observed['host'] == c['host'], 'host/exe')
    need(set(observed) == {'entry','native','version','api','exe','host'}, 'unexpected')
    return canon(dict(kind='P06_H5PY_LOAD_30F', contract=hx(canon(c)),
                      observed=hx(canon(observed)), loaded=names, authorization=False))


def expected(c, names):
    return attest(c, {**{k:c[k] for k in ('entry','version','api','exe','host')},
                      'native':selected(c,names)})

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

P06_LOAD_F
