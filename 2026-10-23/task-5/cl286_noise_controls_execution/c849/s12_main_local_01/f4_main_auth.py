"""S12 local main witness; candidate functions and original checker unchanged."""
import inspect,json,os,sys,time
from pathlib import Path
from hashlib import sha256
AUTH_RETURNS=[]
JOB_HANDLE=None
def contain_parent():
    """Windows local fail-closed process lifetime containment; child handles are not inherited."""
    global JOB_HANDLE
    import ctypes
    from ctypes import wintypes as W
    class BASIC(ctypes.Structure):
        _fields_=[('PerProcessUserTimeLimit',ctypes.c_longlong),('PerJobUserTimeLimit',ctypes.c_longlong),
          ('LimitFlags',W.DWORD),('MinimumWorkingSetSize',ctypes.c_size_t),('MaximumWorkingSetSize',ctypes.c_size_t),
          ('ActiveProcessLimit',W.DWORD),('Affinity',ctypes.c_size_t),('PriorityClass',W.DWORD),('SchedulingClass',W.DWORD)]
    class IO(ctypes.Structure):
        _fields_=[(n,ctypes.c_ulonglong) for n in ('ReadOperationCount','WriteOperationCount','OtherOperationCount','ReadTransferCount','WriteTransferCount','OtherTransferCount')]
    class EXTENDED(ctypes.Structure):
        _fields_=[('BasicLimitInformation',BASIC),('IoInfo',IO),('ProcessMemoryLimit',ctypes.c_size_t),
          ('JobMemoryLimit',ctypes.c_size_t),('PeakProcessMemoryUsed',ctypes.c_size_t),('PeakJobMemoryUsed',ctypes.c_size_t)]
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.CreateJobObjectW.argtypes=[ctypes.c_void_p,W.LPCWSTR];k.CreateJobObjectW.restype=W.HANDLE
    k.SetInformationJobObject.argtypes=[W.HANDLE,ctypes.c_int,ctypes.c_void_p,W.DWORD];k.SetInformationJobObject.restype=W.BOOL
    k.AssignProcessToJobObject.argtypes=[W.HANDLE,W.HANDLE];k.AssignProcessToJobObject.restype=W.BOOL
    k.GetCurrentProcess.restype=W.HANDLE
    JOB_HANDLE=k.CreateJobObjectW(None,None)
    if not JOB_HANDLE:raise ctypes.WinError(ctypes.get_last_error())
    info=EXTENDED();info.BasicLimitInformation.LimitFlags=0x2000
    if not k.SetInformationJobObject(JOB_HANDLE,9,ctypes.byref(info),ctypes.sizeof(info)):raise ctypes.WinError(ctypes.get_last_error())
    if not k.AssignProcessToJobObject(JOB_HANDLE,k.GetCurrentProcess()):raise ctypes.WinError(ctypes.get_last_error())
def sha(p):return sha256(Path(p).read_bytes()).hexdigest()
def save(p,d):
    with Path(p).open('x',encoding='utf8') as f:json.dump(d,f);f.flush();os.fsync(f.fileno())
def watched_call(frame,event,arg):
    if event=='call' and frame.f_code.co_name=='__init__' and frame.f_globals.get('__name__')=='cl286_runtime':
        if type(frame.f_locals.get('self')).__name__=='Access':raise RuntimeError('Access constructed during authentication witness')
    if event=='return' and frame.f_code is sys.modules['cl286_runtime'].authenticated.__code__:
        assert isinstance(arg,tuple) and len(arg)==3
        AUTH_RETURNS.append(frame.f_code.co_filename)
def approved_factory(cfg,binding):
    main=sys.modules['__main__'];root=Path(cfg['launch']['work']);caller=inspect.currentframe().f_back
    assert 'cl286_truth' not in sys.modules
    assert main is sys.modules['__mp_main__']
    assert Path(main.__file__).resolve()==root/'amendment04/cl286_truth.py'
    assert caller.f_code is main.run_role.__code__ and caller.f_globals is main.run_role.__globals__
    assert caller.f_globals['run_role'] is main.run_role and caller.f_globals['__name__']=='__mp_main__'
    assert Path(caller.f_globals['__file__']).resolve()==Path(main.__file__).resolve()
    assert Path(caller.f_code.co_filename).resolve()==Path(main.__file__).resolve()
    assert caller.f_locals['role']=='A1' and caller.f_locals['access'] is None
    assert caller.f_locals['cfg'] is cfg and caller.f_locals['binding'] is binding
    runtime=sys.modules['cl286_runtime']
    assert main.authenticated is runtime.authenticated
    assert AUTH_RETURNS==[runtime.authenticated.__code__.co_filename]
    assert caller.f_locals['_']==json.loads((root/'amendment04/manifest.json').read_bytes())
    import sitecustomize
    assert not sitecustomize.ARMED and sitecustomize.ACTIVATIONS==0
    save(root/'main_witness/child_trace.json',dict(pid=os.getpid(),ppid=os.getppid(),main_file=main.__file__,
      function_file=caller.f_code.co_filename,globals_are_native_function=True,globals_are_published_module=caller.f_globals is vars(main),hook_armed=sitecustomize.ARMED,
      hook_activations=sitecustomize.ACTIVATIONS,authenticated_returns=len(AUTH_RETURNS),access=None,stage=os.environ['CL286_S11_MODE']))
    mode=os.environ['CL286_S11_MODE']
    if mode=='helper_failure':raise RuntimeError('S11 planned helper failure after authentication')
    if mode=='forbidden_access':
        (root/'forbidden.h5').open('rb')
        raise AssertionError('tripwire failed')
    if mode=='stalled_child':
        time.sleep(60)
        raise AssertionError('parent failed to stop owned stalled child')
    if mode=='publication':
        source=root/'main_witness/publication_source.txt';source.write_text('synthetic',encoding='utf8')
        attempts=[lambda:os.link(source,root/'main_witness/A1.actual.json'),
                  lambda:os.replace(source,root/'main_witness/A1.opened.json'),
                  lambda:(root.parent/'outside.tmp').open('wb')]
        for action in attempts:
            try:action()
            except PermissionError:pass
            else:raise AssertionError('publication guard failed')
        raise RuntimeError('S11 planned publication faults completed')
    assert mode=='positive'
    data=dict(pid=os.getpid(),parent_pid=os.getppid(),main_path=main.__file__,module=main.__name__,
      named_truth_import=False,native_function=caller.f_code.co_name,role=caller.f_locals['role'],
      passed_auth_return=True,access_object=None,auth_source=runtime.authenticated.__code__.co_filename,
      runtime_sha=sha(runtime.__file__),truth_sha=sha(main.__file__),manifest_sha=sha(root/'amendment04/manifest.json'),
      package_sha=sha(root/'amendment04_deploy.tar'),freeze_sha=caller.f_locals['auth_args'][1],
      binding_sha=caller.f_locals['auth_args'][3],prepared_sha=sha(root/'PREPARED.json'),auth_returns=len(AUTH_RETURNS))
    save(root/'main_witness/child_auth.json',data)
    os._exit(0)
def child_target(auth,root,pipe):
    from p14_common import install_io_guard
    install_io_guard(root)
    from cl822_scope import install_scope
    install_scope(root/'main_witness')
    main=sys.modules['__main__']
    assert os.getpid()!=os.getppid() and 'cl286_truth' not in sys.modules
    sys.setprofile(watched_call)
    try:main.run_role(pipe,auth,approved_factory,'A1','20261006',None,root/'main_witness')
    finally:sys.setprofile(None)
    raise SystemExit(40)
def parent(root):
    import multiprocessing as mp,sitecustomize
    root=root.resolve();main=sys.modules['__main__']
    assert sitecustomize.ARMED and sitecustomize.ACTIVATIONS==1
    assert Path(main.__file__).resolve()==root/'amendment04/cl286_truth.py'
    assert main.run_role.__globals__ is vars(main)
    assert Path(main.run_role.__code__.co_filename).resolve()==Path(main.__file__).resolve()
    if os.environ['CL286_S11_MODE']=='named_import':__import__('cl286_truth')
    assert 'cl286_truth' not in sys.modules,'S11 named import rejected'
    contain_parent()
    prepared=json.loads((root/'PREPARED.json').read_bytes())
    f=root/'CODE_FREEZE_CL286_AMENDMENT_04.md';b=root/'fixture_bindings.json'
    assert prepared['root']==str(root) and prepared['case']=='F4main'
    assert (sha(f),sha(b))==(prepared['freeze_sha256'],prepared['bindings_sha256'])
    auth=(str(f),sha(f),str(b),sha(b))
    witness=root/'main_witness';witness.mkdir()
    from p14_common import install_io_guard
    install_io_guard(root)
    ctx=mp.get_context('spawn');recv,send=ctx.Pipe(False)
    from closeout_logic import close_owned,require_outcome,error
    p=ctx.Process(target=child_target,args=(auth,root,send))
    initial=None
    writer_closed=False
    try:
        p.start()
    except BaseException as exc:
        initial=error('start',exc)
    finally:
        try:
            send.close();writer_closed=True
        except BaseException as exc:
            if initial is None:initial=error('send_close',exc)
            else:print('S12_SECONDARY '+json.dumps(error('send_close',exc)),flush=True)
    closed=close_owned(p,recv,lambda name,data:save(witness/name,data),
        dict(parent_pid=os.getpid(),parent_main=main.__file__,parent_function_file=main.run_role.__code__.co_filename,
          parent_globals_are_main=True,parent_hook_activations=sitecustomize.ACTIVATIONS,windows_kill_on_close_job=bool(JOB_HANDLE)),initial,writer_closed)
    if not closed['ok']:raise RuntimeError('S12 closeout failed: '+json.dumps(closed['errors']))
    trace=json.loads((witness/'child_trace.json').read_bytes())
    require_outcome(os.environ['CL286_S11_MODE'],closed,(witness/'child_auth.json').exists(),trace['stage'])
    state=closed['ownership']
    if os.environ['CL286_S11_MODE']!='positive':
        print('S11_NEGATIVE_TERMINAL '+json.dumps(state),flush=True)
        return
    assert p.exitcode==0 and p.pid,p.exitcode
    record=json.loads((witness/'child_auth.json').read_bytes())
    assert record['parent_pid']==os.getpid() and record['pid']==p.pid
    assert not list(witness.glob('*.opened.json')) and not list(witness.glob('*.draft.json'))
    print('MAIN_MODULE_PASS '+json.dumps(dict(parent_pid=os.getpid(),parent_main=main.__file__,parent_name=main.__name__,
      parent_truth_sha=sha(main.__file__),spawn_pid=p.pid,spawn_context=ctx.get_start_method(),child_rc=p.exitcode,child=record)),flush=True)
