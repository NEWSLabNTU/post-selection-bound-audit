"""Bound foreground parent: memory admission, T3, then independent changed-batch."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import argparse,ctypes,json,os,subprocess,sys,traceback
ROOT=Path('/tmp3/thsxw_wf/cl788/controls_s06_20261205_01')
MIG='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
def now():return datetime.now().astimezone().isoformat(timespec='milliseconds')
def digest(p):return sha256(Path(p).read_bytes()).hexdigest()
def write(p,v):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(v,f,sort_keys=True);f.write('\n');f.flush();os.fsync(f.fileno())
def memory():
    lib=ctypes.CDLL('libnvidia-ml.so.1')
    def call(n,a,t):
        f=getattr(lib,n);f.argtypes=t;f.restype=ctypes.c_int;r=f(*a)
        if r:raise RuntimeError((n,r))
    call('nvmlInit_v2',[],[])
    try:
        h=ctypes.c_void_p();call('nvmlDeviceGetHandleByUUID',[MIG.encode(),ctypes.byref(h)],[ctypes.c_char_p,ctypes.POINTER(ctypes.c_void_p)])
        class M(ctypes.Structure):_fields_=[('total',ctypes.c_ulonglong),('free',ctypes.c_ulonglong),('used',ctypes.c_ulonglong)]
        m=M();call('nvmlDeviceGetMemoryInfo',[h,ctypes.byref(m)],[ctypes.c_void_p,ctypes.POINTER(M)])
        return dict(at=now(),uuid=MIG,total=m.total,free=m.free,used=m.used)
    finally:call('nvmlShutdown',[],[])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--request-sha',required=True);ap.add_argument('--parent-sha',required=True);a=ap.parse_args()
    if digest(__file__)!=a.parent_sha:raise ValueError('parent bytes differ')
    path=ROOT/'EXECUTION_REQUEST.json'
    if digest(path)!=a.request_sha:raise ValueError('execution request differs')
    cfg=json.loads(path.read_bytes())
    if digest(ROOT/'prepare/BINDING.json')!=cfg['prepared_binding_sha256']:raise ValueError('prepared record differs')
    for name,h in cfg['package_files'].items():
        if digest(ROOT/'package'/name)!=h:raise ValueError('package differs: '+name)
    env=dict(os.environ,CUDA_VISIBLE_DEVICES=MIG,CUDA_DEVICE_ORDER='PCI_BUS_ID',CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTHONHASHSEED='20261006',
        PYTHONDONTWRITEBYTECODE='1',PYTHONBREAKPOINT='0',PYTHONPATH=str(ROOT/'package')+':/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet')
    work=ROOT/'execution';work.mkdir()
    launch=dict(at=now(),pid=os.getpid(),command=sys.argv,request_sha256=a.request_sha,parent_sha256=a.parent_sha,binding_sha256=cfg['prepared_binding_sha256'],MIG=MIG)
    write(work/'LAUNCH.json',launch);print('S06_CONTROLS_LAUNCH',json.dumps(launch,sort_keys=True),flush=True)
    results=[];rc=0
    try:
        for mode in ('t3','batch'):
            admission=memory();admission.update(mode=mode,minimum_free_bytes=cfg['minimum_free_bytes'])
            write(work/(mode+'_ADMISSION.json'),admission)
            if admission['free']<cfg['minimum_free_bytes']:raise RuntimeError('insufficient free memory for registered batches: '+json.dumps(admission,sort_keys=True))
            cmd=['/home/thsxw/cl464/venv310/bin/python','-u','-B',str(ROOT/'package/controls_s06.py'),mode,'--config',str(path),'--config-sha',a.request_sha]
            with (work/(mode+'.stdout.txt')).open('xb') as so,(work/(mode+'.stderr.txt')).open('xb') as se:
                child=subprocess.Popen(cmd,env=env,stdin=subprocess.DEVNULL,stdout=so,stderr=se)
                record=dict(at=now(),mode=mode,pid=child.pid,parent_pid=os.getpid(),command=cmd)
                write(work/(mode+'_LAUNCH.json'),record);print('S06_CONTROL_CHILD',json.dumps(record,sort_keys=True),flush=True)
                child_rc=child.wait()
            row=dict(at=now(),mode=mode,exit_code=child_rc,stdout_sha256=digest(work/(mode+'.stdout.txt')),stderr_sha256=digest(work/(mode+'.stderr.txt')))
            write(work/(mode+'_EXIT.json'),row);results.append(row);print('S06_CONTROL_EXIT',json.dumps(row,sort_keys=True),flush=True)
            if child_rc:raise RuntimeError('control child exited nonzero: '+str(child_rc))
    except Exception as exc:
        rc=1;write(work/'ERROR.json',dict(at=now(),error_type=type(exc).__name__,error=str(exc),traceback=traceback.format_exc()))
    terminal=dict(at=now(),pid=os.getpid(),exit_code=rc,results=results)
    write(work/'TERMINAL.json',terminal);print('S06_CONTROLS_TERMINAL',json.dumps(terminal,sort_keys=True),flush=True)
    return rc
if __name__=='__main__':sys.exit(main())
