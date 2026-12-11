"""Finite parent persists the real controller OS exit; no signals or relaunch."""
import json,os,subprocess,sys,time
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def identity(pid):
 a=Path('/proc',str(pid),'stat').read_text().rsplit(')',1)[1].split()
 return {'pid':pid,'start_ticks':int(a[19]),'ppid':int(a[1]),'pgid':int(a[2]),'sid':int(a[3]),'tty_nr':int(a[4])}
started=time.time_ns()
with (root/'controller.stdout').open('xb') as out,(root/'controller.stderr').open('xb') as err:
 argv=[sys.executable,'-B',str(root/'package/remote_run.py')]
 p=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=out,stderr=err,cwd=root,env=dict(os.environ),start_new_session=True)
 ident=identity(p.pid)
 with (root/'CONTROLLER_LAUNCH.json').open('x') as f:json.dump({'identity':ident,'argv':argv,'started_ns':started},f,indent=2)
 code=p.wait()
with (root/'CONTROLLER_EXIT.json').open('x') as f:json.dump({'identity':ident,'exit_code':code,'started_ns':started,'finished_ns':time.time_ns(),'no_signal_or_retry':True},f,indent=2)
raise SystemExit(code)
