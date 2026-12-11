"""Detach finite isolated supervisor. Only own new process; no production action."""
import argparse,json,os,subprocess,sys,time
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--supervise',action='store_true');a=p.parse_args()
root=a.root.resolve();assert root.parent==Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation') and root.name.startswith('d26_e2e_')
def save(name,obj):
    with (root/name).open('x') as f:json.dump(obj,f,sort_keys=True,indent=2)
if a.supervise:
    out=(root/'supervisor.stdout').open('xb');err=(root/'supervisor.stderr').open('xb')
    child=subprocess.Popen(['/usr/bin/python3','-B',str(root/'package/server_run.py'),'--root',str(root)],stdin=subprocess.DEVNULL,stdout=out,stderr=err,close_fds=True)
    code=child.wait();out.close();err.close();save('supervisor.exit.json',{'exit_code':code,'child_pid':child.pid,'finished_unix_ns':time.time_ns(),'retry':False});raise SystemExit(code)
with (root/'launcher.stdout').open('xb') as out,(root/'launcher.stderr').open('xb') as err:
    child=subprocess.Popen(['/usr/bin/python3','-B',str(Path(__file__).resolve()),'--root',str(root),'--supervise'],cwd=root,stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True,close_fds=True)
    identity={'pid':child.pid,'start_ticks':int((Path('/proc')/str(child.pid)/'stat').read_text().rsplit(')',1)[1].split()[19]),'started_unix_ns':time.time_ns(),'isolated_only':True}
    save('launcher.receipt.json',identity);print(json.dumps(identity))
