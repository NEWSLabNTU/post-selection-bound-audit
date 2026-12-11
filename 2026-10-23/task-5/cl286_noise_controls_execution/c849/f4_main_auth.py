"""Test the production main-module authentication lookup before a synthetic role opens any input."""
import os
import json
import sys
from pathlib import Path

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
    data=dict(pid=os.getpid(),parent_pid=os.getppid(),main_path=main.__file__,
              module=main.__name__,named_truth_import=False,native_function=caller.f_code.co_name,
              role=caller.f_locals['role'],passed_auth_return=True,access_object=None)
    with evidence.open('x') as out:
        json.dump(data,out);out.flush();os.fsync(out.fileno())
    os._exit(0)  # witness completed; never construct the data reader


def child_target(auth,root,pipe):
    from p14_common import install_io_guard
    install_io_guard(root)
    from cl822_scope import install_scope
    install_scope(root/'main_witness')
    main=sys.modules['__main__']
    assert os.getpid()!=os.getppid() and 'cl286_truth' not in sys.modules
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
    auth=(str(f),digest(f),str(b),digest(b))
    witness=root/'main_witness';witness.mkdir()
    ctx=mp.get_context('spawn');recv,send=ctx.Pipe(False)
    p=ctx.Process(target=child_target,args=(auth,root,send));p.start();send.close()
    p.join(50)
    assert p.exitcode==0 and p.pid,p.exitcode
    record=json.loads((witness/'child_auth.json').read_bytes())
    assert record['parent_pid']==os.getpid() and record['pid']==p.pid
    assert not list(witness.glob('*.opened.json')) and not list(witness.glob('*.draft.json'))
    print('MAIN_MODULE_PASS '+json.dumps(dict(parent_pid=os.getpid(),parent_main=main.__file__,child=record)),flush=True)
