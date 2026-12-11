"""Optional stdlib execution trace for the constructed acceptance run and spawned child roles."""
import atexit
import json
import os
import sys
from pathlib import Path

if 'CL286_TRACE' in os.environ:
    from types import ModuleType
    def forbidden(*args, **kwargs):
        raise AssertionError('real H5 or model forward attempted in the synthetic suite')
    sentinel=ModuleType('h5py')
    sentinel.File=forbidden
    sys.modules['h5py']=sentinel
    def audit(event,args):
        if event == 'open' and isinstance(args[0], (str,bytes)):
            name=os.fsdecode(args[0]).replace('\\','/').lower()
            flags=args[2]
            if name.endswith(('.h5','.hdf5')):
                forbidden()
            if flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC) and any(
                    part in name for part in ('/cl286_noise_controls_data/','/stagea/','/stageb/','dev_truth_access_log.md')):
                raise AssertionError('write to protected artifact in synthetic suite')
    sys.addaudithook(audit)
    root = Path(__file__).resolve().parent.parent
    names = ('cl286_analysis.py', 'cl286_constructed.py', 'cl286_runtime.py', 'cl286_roles.py',
             'cl286_truth.py', 'cl286_controller.py')
    targets = {os.path.normcase(str(root / name)): name for name in names}
    hits = {}
    edges = {}
    previous = {}

    def local(frame, event, arg):
        if event == 'line':
            key = (frame.f_code.co_filename, os.environ.get('CL286_CASE', 'startup'))
            hits.setdefault(key, set()).add(frame.f_lineno)
            if frame in previous:
                edges.setdefault(key,set()).add((previous[frame],frame.f_lineno))
            previous[frame]=frame.f_lineno
        elif event == 'return':
            previous.pop(frame,None)
        return local

    def calls(frame, event, arg):
        if event == 'call' and frame.f_code.co_name == 'forward' and frame.f_code.co_filename.endswith('model_adapter.py'):
            forbidden()
        if event == 'call' and os.path.normcase(frame.f_code.co_filename) in targets:
            return local
        return None

    def finish():
        dest = Path(os.environ['CL286_TRACE']) / (str(os.getpid()) + '.json')
        dest.write_text(json.dumps([[Path(p).name, case, sorted(s), sorted(edges.get((p,case),()))] for (p,case),s in hits.items()]), encoding='utf-8')

    atexit.register(finish)
    sys.settrace(calls)
