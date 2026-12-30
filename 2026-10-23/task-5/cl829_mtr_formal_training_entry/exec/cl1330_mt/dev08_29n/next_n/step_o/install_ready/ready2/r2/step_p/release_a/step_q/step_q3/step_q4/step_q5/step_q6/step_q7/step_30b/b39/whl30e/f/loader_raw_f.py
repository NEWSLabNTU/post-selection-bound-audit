"""30F A6. Raw diagnosis only. No check entry, request or guard execution."""
from pathlib import Path
from importlib.machinery import ExtensionFileLoader,SourceFileLoader
from types import ModuleType,SimpleNamespace
import sys,os,json
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
print('host Python',sys.platform,sys.version,sys.executable,os.getcwd())
print('saved failure')
print('\n'.join((D/'records/check_f.txt').read_text(encoding='utf-8-sig').splitlines()[-16:]))
for f,lo,hi in [('check_f.py',266,288),('probe_f.py',28,36),('probe_f.py',61,75)]:
    print(f)
    for i,x in enumerate((D/f).read_text('utf8').splitlines(),1):
        if lo<=i<=hi:print(i,x)
print('one normal Python loader constructor per type, no loader methods, no calls to the frozen code')
cat=json.loads((T/r"cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\ROLES_E.json").read_bytes())
for name,cls,row in [('h5py',SourceFileLoader,cat['entry']),('h5py._conv',ExtensionFileLoader,cat['available']['h5py._conv'])]:
    obj=ModuleType(name)
    obj.__file__=row['path']
    obj.__loader__=cls(name,obj.__file__)
    obj.__spec__=SimpleNamespace(name=name,loader=obj.__loader__,origin=obj.__file__)
    print('constructor',cls,'type',type(obj.__loader__),'loader ids',id(obj.__loader__),id(obj.__spec__.loader))
    print('names',repr(obj.__loader__.name),repr(name),repr(obj.__name__),repr(obj.__spec__.name))
    print('loader.path',repr(obj.__loader__.path))
    print('spec.origin',repr(obj.__spec__.origin))
    print('__file__',repr(obj.__file__))
    print('row path',repr(row['path']))
print('directory command: sorted(os.listdir(D))')
print('PC names',sorted(os.listdir(D)))
