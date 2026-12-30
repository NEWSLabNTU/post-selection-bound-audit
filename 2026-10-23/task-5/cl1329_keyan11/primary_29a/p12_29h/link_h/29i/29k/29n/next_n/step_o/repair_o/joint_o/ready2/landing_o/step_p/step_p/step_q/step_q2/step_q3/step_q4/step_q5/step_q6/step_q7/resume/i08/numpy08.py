"""PC-only isolated import observation. No task payload or real job access."""
import os
from pathlib import Path
import hashlib
import sys


def check(k, x, y):
    print(k, 'observed', x, 'expected', y, flush=True)
    if x != y:
        raise SystemExit(1)


def main():
    package, = sys.argv[1:]
    lib = Path(package)
    for leaf, pin in (
        ('__init__.py', 'c8c1007668326afd3cf3b1d183e8bc1581430514af161672b4225c57487dd976'),
        ('_core/__init__.py', 'ce2570bfe792aeb1ba8c04181f779070fb4db1d459696067bf32828f832bb5b0'),
        ('_distributor_init.py', '6a105b64fcfe98666b9b0c77e451d0dba0228a7493efc171beea62041286169e'),
        ('version.py', 'e3418505f6b32bcfeb1bf8d8fb8ca0e91deae2db07bc085ffec83df5cd3855b8'),
    ):
        check('bound software '+leaf, hashlib.sha256((lib/leaf).read_bytes()).hexdigest(), pin)
    sys.path.insert(0, str(lib.parent))
    keys = ('OPENBLAS_MAIN_FREE', 'GOTOBLAS_MAIN_FREE', 'OMP_NUM_THREADS',
            'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
            'BLIS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS')
    check('all eight at process start', [os.environ.get(k) for k in keys], ['1']*8)
    check('no numpy before hook', 'numpy' in sys.modules, False)
    events = dict.fromkeys(('os.putenv','os.unsetenv'), 0)

    def observe(name, args):
        if name in events:
            events[name] += 1

    sys.addaudithook(observe)
    import numpy
    check('same imported init', Path(numpy.__file__).resolve()==(lib/'__init__.py').resolve(), True)
    check('version', numpy.__version__, '2.0.2')
    check('import all env writes', events, {'os.putenv':0,'os.unsetenv':0})
    check('all eight after import', [os.environ.get(k) for k in keys], ['1']*8)


if __name__ == '__main__':
    main()
