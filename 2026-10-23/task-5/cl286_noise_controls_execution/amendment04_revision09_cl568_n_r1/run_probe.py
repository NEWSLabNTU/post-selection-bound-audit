"""CL568 section 3: one authorized probe bundle, two one-shot substitutes."""
from pathlib import Path
import base64,hashlib,json,subprocess,time,traceback
from p14_retry import save
from p14_prepare_client import run_detached,PreparationFailed
C=Path(__file__).resolve().parent;R=C/'records'/'server_probe';R.mkdir()
SSH=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241']
REMOTE='/home/thsxw/cl131/cl286_noise_controls_execution/cl568_detached_probe_01'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PREFIX='env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 nice -n 19 ionice -c2 -n7 '+PY+' -B '
EXPECTED=dict(launch_elapsed_less_than_seconds=20,success_states=['running','completed'],payload='CL568 detached probe completed\n',success_rc=0,failure_rc=7,launches_per_job=1,nice=19,ionice='best-effort: prio 7',threads='1')
save(R/'expected.json',EXPECTED)
files=[Path(__file__),C/'p14_retry.py',C/'p14_prepare_client.py',C/'upload_probe.py',C/'cl568_probe_job.py',C/'n_sources'/'p14_prepare_control.py',C/'n_sources'/'p14_detached_worker.py']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
before={str(p):sha(p) for p in files};save(R/'before.json',before)
def once(label,command,input_bytes=None):
    argv=SSH+[command];save(R/(label+'.before.json'),dict(argv=argv,at=time.time()));rc=None
    try:
        with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
            p=subprocess.run(argv,input=input_bytes,stdout=out,stderr=err,timeout=180,creationflags=subprocess.CREATE_NO_WINDOW);rc=p.returncode
    finally:save(R/(label+'.after.json'),dict(rc=rc,at=time.time()))
    assert rc==0,(label,rc)
def command(op,job,mode=None):return SSH+[PREFIX+REMOTE+'/p14_prepare_control.py '+op+' '+job+(' '+mode if mode else '')]
try:
    # No SSH is made by this program before this exact read-only command.
    once('00_nvidia_smi','nvidia-smi')
    once('01_upload_probe',PREFIX+'-',(C/'upload_probe.py').read_bytes())
    states=[]
    info=run_detached(command,'probe_ok','probe',R/'probe_ok',interval=60,max_attempts=10,poll_seconds=3,on_state=lambda s:states.append(dict(at=time.time(),value=s)))
    ok=R/'probe_ok';a=json.loads((ok/'launch.before.json').read_bytes());b=json.loads((ok/'launch.after.json').read_bytes());elapsed=b['at']-a['at']
    save(R/'success_observed.json',dict(states=states,launch_elapsed=elapsed,infos=info))
    assert elapsed<EXPECTED['launch_elapsed_less_than_seconds']
    assert states[0]['value']['state']=='running' and states[-1]['value']['state']=='completed'
    assert len(info)==1;raw=base64.b64decode(info[0]['base64']);expected_raw=EXPECTED['payload'].encode()
    assert raw==expected_raw and info[0]['sha256']==hashlib.sha256(expected_raw).hexdigest()
    assert json.loads((ok/'exit.json').read_bytes())['rc']==0 and (ok/'done.json').is_file()
    out=(ok/'stdout.txt').read_text();assert out.count('CL568 probe first line')==1 and out.count('CL568 probe second line')==1
    assert info[0]['resources']['nice']==19 and info[0]['resources']['ionice']==EXPECTED['ionice']
    assert set(info[0]['resources']['threads'].values())=={'1'}
    failure_states=[];failed=False;error=None
    try:run_detached(command,'probe_fail','probe',R/'probe_fail',interval=60,max_attempts=10,poll_seconds=3,on_state=lambda s:failure_states.append(dict(at=time.time(),value=s)))
    except PreparationFailed as exc:failed=True;error=str(exc)
    bad=R/'probe_fail';status=json.loads((bad/'exit.json').read_bytes())
    save(R/'failure_observed.json',dict(states=failure_states,driver_stopped=failed,error=error,exit=status))
    assert failed and status['rc']==7 and not (bad/'done.json').exists()
    assert failure_states[-1]['value']['state']=='failed'
    assert len(list(ok.glob('launch.before.json')))==len(list(bad.glob('launch.before.json')))==1
    result=dict(passed=True,expected=EXPECTED,observed=dict(launch_elapsed=elapsed,success_states=[s['value']['state'] for s in states],payload_sha256=info[0]['sha256'],resources=info[0]['resources'],failure_rc=status['rc'],failure_stopped=failed,launches_per_job=1),remote_root=REMOTE)
    save(R/'RESULT.json',result);print(json.dumps(result),flush=True)
except BaseException as exc:
    save(R/'FIRST_ERROR.json',dict(error=repr(exc),traceback=traceback.format_exc()));raise
finally:
    after={str(p):sha(p) for p in files};save(R/'after.json',dict(scripts=after,unchanged=after==before));assert after==before
