"""P06 01_s06_f3. Extension of observe(), dedicated software interpreter only.

No business entry, data arguments, request object, scoring or persistent writer.
Only use after external import-side-effect review and approval of the exact shell.
The process must exit after this probe. This is NOT an import security sandbox.
"""
import hashlib
import importlib
import os
import socket
import sys
from pathlib import Path

INSIDE=('scoring_entries','access_io','f3_inputs','mtr_binding','preconditions',
        'order_gate','packing_gate','registered_scores','wfledger','wfledger.scoring',
        'wfledger.storage','wfledger.history','wfledger.ledger','wfledger.radii','wfledger.packing')
OUTSIDE=('cl149_gate','cl131','cl131.common','cl131.scoring')
LIBS=('numpy','h5py')
NATIVE='numpy._core._multiarray_umath'
SCOPE={'step':'01_s06_f3','purpose':'minimum_usability_gate','seed':20261006}


def need(ok, key):
    if not ok:
        raise ValueError(key)


def software_bytes(rec):
    p=Path(rec['path'])
    need(p.is_absolute() and str(p.resolve(strict=True))==rec['real']==rec['path'], 'software path')
    raw=p.read_bytes()
    need(hashlib.sha256(raw).hexdigest()==rec['sha256'], 'software bytes')
    return raw


def loaded(name, rec, version=None):
    module=sys.modules.get(name)
    need(module is not None and module.__name__==name and module.__spec__.name==name and
         module.__spec__.origin==module.__file__==rec['path'], 'module identity')
    if version is not None:
        need(module.__version__==version, 'library version')
    software_bytes(rec)
    return module


def environment(runtime, native):
    need(socket.gethostname()==runtime['host'] and sys.executable==runtime['python']['path']
         and sys.version.split()[0]==runtime['versions']['python'], 'interpreter')
    software_bytes(runtime['python'])
    return tuple(loaded(k,runtime['modules'][k],runtime['versions'][k]) for k in LIBS)+(loaded(NATIVE,native),)


def collect(prior, bound, proof):
    """Same interpreter as the original library witness, before any application entry."""
    expected=bound['environment']['runtime']
    required=INSIDE+OUTSIDE
    packet=prior['packet']
    need(prior['kind']=='SIBLING_ONLY' and prior['scoring_process_attested'] is False
         and tuple(prior['loaded'])==LIBS and tuple(prior['resolved_only'])==required
         and packet['scope']==SCOPE==bound['environment']['scope'] and packet['body']==expected
         and packet['kind']=='runtime_observed' and packet['origin']=='P06_29K_MEASURED'
         and all(prior[k]==bound[k] for k in ('env_pin','base_stdout_sha256','review_sha256')), 'same witness')
    modules=expected['modules']
    need(set(modules)==set(LIBS+required) and not set(required).intersection(sys.modules), 'preloaded')
    stamp=(os.getpid(),sys.modules,tuple(sys.path))
    libs=environment(expected,proof['native'])
    # Compile only the 19 independently fixed sources as the comparison reference.
    # Observe normal imports, including transitive imports and cached Python code.
    paths={}
    for name in required:
        rec=modules[name]
        filename=rec['path']
        need(filename not in paths and filename.endswith('.py'), 'source collision')
        paths[filename]=(name,compile(software_bytes(rec),filename,'exec',dont_inherit=True))
    events={}
    def witness(event,args):
        if event=='exec':
            code=args[0]
            if code.co_filename in paths:
                name,ref=paths[code.co_filename]
                need(code==ref and name not in events, 'executed code')
                events[name]=sys.modules.get(name)
    sys.addaudithook(witness)
    for name in required:
        obj=importlib.import_module(name)
        need(obj is sys.modules.get(name) and obj is not None, 'import result')
    need(set(events)==set(required),'actual executions')
    for name in required:
        need(loaded(name,modules[name]) is events[name], 'executed module replaced')
    need(os.getpid()==stamp[0] and sys.modules is stamp[1] and tuple(sys.path)==stamp[2], 'same process')
    need(all(a is b for a,b in zip(libs,environment(expected,proof['native']))), 'library replacement')
    return dict(kind='SOFTWARE_ONLY_06', scope=SCOPE, loaded=list(LIBS+required),
        native=NATIVE, same_process=True, scoring_process_attested=False, authorized=False,
        env_pin=bound['env_pin'],review_sha256=bound['review_sha256'],
        base_stdout_sha256=bound['base_stdout_sha256'],source_pin=proof['source_pin'])
