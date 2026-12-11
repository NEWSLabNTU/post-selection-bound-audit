"""S8 local controls: exact null-device allowance and retained denial predicates."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

import f4_guard

def check(label, actual, expected):
    print(json.dumps(dict(check=label,observed=actual,expected=expected), ensure_ascii=True),flush=True)
    if actual!=expected:
        raise AssertionError(label)

def main():
    root=Path(__file__).resolve().parent
    archive=root/'records'
    sample=archive/'guard_control_synthetic_s8.txt'
    # A second hook is a fail-closed witness. No negative-control target can reach the filesystem.
    expected={}
    for name in ('cl149_seed2_usability_gate','cl846s_cl286_rev11_release_judgement','cl851s_cl286_fable_rev12_judgement'):
        path=f4_guard.T5/name/'S8_synthetic_open_canary.txt'
        expected[str(path)]='CL849 S6 protected path blocked before open'
    expected[str(f4_guard.T5/'cl149_seed2_usability_gate'/'synthetic_suffix_nul')]='CL849 S6 protected path blocked before open'
    for ext in ('h5','hdf5'):
        expected[str(archive/('S8_synthetic_open_canary.'+ext))]='CL849 S6 HDF5 open blocked'
    device_events=[]
    after_guard=[]
    unresolved=str(archive/'S8_resolution_canary.txt')
    f4_guard.install()
    def downstream(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)):
            name=os.fsdecode(args[0])
            if name==os.devnull:
                device_events.append(name)
            elif name in expected or name==unresolved:
                after_guard.append(name)
                raise AssertionError('first guard forwarded a negative-control path')
    sys.addaudithook(downstream)
    check('actual OS',os.name,'nt')
    check('actual null device spelling',os.devnull,'nul')
    cmd=[sys.executable,'-B','-c',"import sys; print('EOF' if sys.stdin.buffer.read(1)==b'' else 'DATA')"]
    print(json.dumps(dict(interpreter=sys.executable,command=cmd)),flush=True)
    child=subprocess.run(cmd,stdin=subprocess.DEVNULL,capture_output=True,timeout=15)
    check('local child rc',child.returncode,0)
    check('local child input',child.stdout.decode('ascii').strip(),'EOF')
    check('local child stderr',child.stderr.decode('ascii'),'')
    check('audit saw exact null-device open',os.devnull in device_events,True)
    with sample.open('xb') as stream:
        stream.write(b'S8 synthetic data\n')
    check('synthetic read',sample.read_bytes().decode('ascii'),'S8 synthetic data\n')
    for path,error in expected.items():
        try:
            with open(path,'rb'):
                raise AssertionError('negative control passed')
        except PermissionError as exc:
            check(path,str(exc),error)
    # Failure of the resolver must propagate for an ordinary path, before downstream open.
    real_resolve=Path.resolve
    def resolution_probe(path,*args,**kwargs):
        if str(path)==unresolved:
            raise OSError('S8 deliberately injected resolution failure')
        return real_resolve(path,*args,**kwargs)
    with patch.object(Path,'resolve',resolution_probe):
        try:
            with open(unresolved,'rb'):
                raise AssertionError('resolver error suppressed')
        except OSError as exc:
            check('resolution error propagates',str(exc),'S8 deliberately injected resolution failure')
    check('negative paths forwarded to OS-stage canary',after_guard,[])
    print(json.dumps(dict(guard_sha256=hashlib.sha256(Path(f4_guard.__file__).read_bytes()).hexdigest(),
                          checked_negative_paths=len(expected))),flush=True)

if __name__=='__main__':
    main()
