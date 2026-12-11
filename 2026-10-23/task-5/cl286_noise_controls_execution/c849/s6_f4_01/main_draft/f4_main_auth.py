"""Test the production main-module authentication lookup before a synthetic role opens any input."""
import os
import json
import sys
from pathlib import Path
from hashlib import sha256

def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def watched_call(frame,event,arg):
    if event=='call' and frame.f_code.co_name=='__init__' and frame.f_globals.get('__name__')=='cl286_runtime':
        instance=frame.f_locals.get('self')
        if type(instance).__name__=='Access':
            raise RuntimeError('Access constructed during authentication witness')
    if event=='return' and frame.f_code is sys.modules['cl286_runtime'].authenticated.__code__:
        assert isinstance(arg,tuple) and len(arg)==3
        AUTH_RETURNS.append(frame.f_code.co_filename)

AUTH_RETURNS=[]

def approved_factory(cfg,binding):
    main=sys.modules['__main__']
    root=Path(cfg['launch']['work'])
    evidence=root/'main_witness/child_auth.json'
    assert 'cl286_truth' not in sys.modules
    assert main is sys.modules['__mp_main__']
    assert Path(main.__file__).resolve()==root/'amendment04/cl286_truth.py'
    import inspect
    caller=inspect.currentframe().f_back
    assert caller.f_code is main.run_role.__code__
    assert caller.f_locals['role']=='A1' and 'access' in caller.f_locals and caller.f_locals['access'] is None
    assert caller.f_locals['cfg'] is cfg and caller.f_locals['binding'] is binding
    runtime=sys.modules['cl286_runtime']
    assert main.authenticated is runtime.authenticated
    assert AUTH_RETURNS==[runtime.authenticated.__code__.co_filename]
    assert caller.f_locals['_']==json.loads((root/'amendment04/manifest.json').read_bytes())
    metadata=dict(auth_source=runtime.authenticated.__code__.co_filename,
                  runtime_sha=sha(runtime.__file__),truth_sha=sha(main.__file__),
                  manifest_sha=sha(root/'amendment04/manifest.json'),package_sha=sha(root/'amendment04_deploy.tar'),
                  freeze_sha=caller.f_locals['auth_args'][1],binding_sha=caller.f_locals['auth_args'][3],
                  prepared_sha=sha(root/'PREPARED.json'),auth_returns=len(AUTH_RETURNS))
    data=dict(pid=os.getpid(),parent_pid=os.getppid(),main_path=main.__file__,
              module=main.__name__,named_truth_import=False,native_function=caller.f_code.co_name,
              role=caller.f_locals['role'],passed_auth_return=True,access_object=None,**metadata)
    with evidence.open('x') as out:
        json.dump(data,out);out.flush();os.fsync(out.fileno())
    os._exit(0)  # witness completed; never construct the data reader


def child_target(auth,root,pipe):
    from p14_common import install_io_guard
    install_io_guard(root)
    from cl822_scope import install_scope
    install_scope(root/'main_witness')
    def forbid_access_evidence(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)) and os.fsdecode(args[0]).lower().endswith(
                ('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json')):
            raise RuntimeError('main witness must stop before data access or role evidence')
    sys.addaudithook(forbid_access_evidence)
    main=sys.modules['__main__']
    assert os.getpid()!=os.getppid() and 'cl286_truth' not in sys.modules
    sys.setprofile(watched_call)
    main.run_role(pipe,auth,approved_factory,'A1','20261006',None,root/'main_witness')


def parent(root):
    root=Path(root)
    import multiprocessing as mp
    from p14_common import install_io_guard
    install_io_guard(root)
    main=sys.modules['__main__']
    assert Path(main.__file__).resolve()==root/'amendment04/cl286_truth.py'
    assert 'cl286_truth' not in sys.modules
    from cl286_runtime import digest
    f=root/'CODE_FREEZE_CL286_AMENDMENT_04.md';b=root/'fixture_bindings.json'
    prepared=json.loads((root/'PREPARED.json').read_bytes())
    assert prepared['root']==str(root) and prepared['case']=='F4main'
    assert (digest(f),digest(b))==(prepared['freeze_sha256'],prepared['bindings_sha256'])
    auth=(str(f),prepared['freeze_sha256'],str(b),prepared['bindings_sha256'])
    witness=root/'main_witness';witness.mkdir()
    ctx=mp.get_context('spawn');recv,send=ctx.Pipe(False)
    p=ctx.Process(target=child_target,args=(auth,root,send));p.start();send.close()
    p.join(50)
    assert p.exitcode==0 and p.pid,p.exitcode
    record=json.loads((witness/'child_auth.json').read_bytes())
    assert record['parent_pid']==os.getpid() and record['pid']==p.pid
    assert not list(witness.glob('*.opened.json')) and not list(witness.glob('*.draft.json'))
    print('MAIN_MODULE_PASS '+json.dumps(dict(parent_pid=os.getpid(),parent_main=main.__file__,
          parent_name=main.__name__,parent_truth_sha=sha(main.__file__),spawn_pid=p.pid,
          spawn_context=ctx.get_start_method(),child_rc=p.exitcode,child=record)),flush=True)
