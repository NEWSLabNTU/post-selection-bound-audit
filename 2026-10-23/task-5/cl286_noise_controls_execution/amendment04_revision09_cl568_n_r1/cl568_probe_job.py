"""Authorized substitute: own task command line only, no training or data."""
import base64,hashlib,json,sys,time,os,subprocess
if sys.argv[1]=='probe_fail':
    time.sleep(2)
    print('CL568 expected failure rc=7',file=sys.stderr,flush=True)
    raise SystemExit(7)
assert sys.argv[1]=='probe_ok'
time.sleep(5);print('CL568 probe first line',flush=True)
time.sleep(10);print('CL568 probe second line',flush=True)
time.sleep(5)
raw=b'CL568 detached probe completed\n'
resources=dict(nice=os.getpriority(os.PRIO_PROCESS,0),ionice=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip(),threads={k:os.environ.get(k) for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS')})
print('P14_PREPARED '+json.dumps(dict(base64=base64.b64encode(raw).decode(),sha256=hashlib.sha256(raw).hexdigest(),resources=resources)),flush=True)
