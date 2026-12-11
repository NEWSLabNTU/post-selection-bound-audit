"""Raw local fixture-runtime diagnostic; no tests, no target-state judgement."""
from pathlib import Path
import json,platform,sys
LIB=Path('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_work/pythonlibs')
sys.path.insert(0,str(LIB))
print('python '+platform.python_version())
print('executable '+sys.executable)
for name in ('numpy','h5py'):
 try:
  module=__import__(name)
  print(name+' '+str(module.__version__)+' '+str(module.__file__))
 except Exception as exc:print(name+' import error '+repr(exc))
print('fixture_library_path '+str(LIB))
