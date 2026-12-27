"""Lists every module file that the programs of the first read load, in a clean process, and names what lies outside the package,
the interpreter's own library and numpy/scipy/sklearn. Usage: closure41.py <code folder> <module> [...]"""
import importlib
import sys
import sysconfig
from pathlib import Path

code = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(code))
for name in sys.argv[2:]:
    try:
        importlib.import_module(name)
    except Exception as e:
        print('IMPORT FAILS', name, type(e).__name__, e)
std = [Path(sysconfig.get_paths()[k]).resolve() for k in ('stdlib', 'platstdlib', 'purelib', 'platlib')]
inside, outside, libs = [], [], set()
for k, m in sorted(sys.modules.items()):
    f = getattr(m, '__file__', None)
    if not f:
        continue
    p = Path(f).resolve()
    if code in p.parents:
        inside.append(p.relative_to(code).as_posix())
    elif any(s in p.parents for s in std):
        if 'site-packages' in p.parts:
            libs.add(k.split('.')[0])
    elif p != Path(__file__).resolve():
        outside.append((k, str(p)))
print('inside', sorted(set(inside)))
print('site-packages', sorted(libs))
print('outside', outside)
print('files of the package never loaded', sorted(p.relative_to(code).as_posix() for p in code.rglob('*.py') if p.relative_to(code).as_posix() not in inside))
