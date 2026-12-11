"""Pinned SSH transport; secrets exist only in process environment."""
import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'ssh_deps'))
import paramiko
sys.stdout.reconfigure(encoding='utf-8')
c=paramiko.SSHClient();c.load_host_keys(str(Path(__file__).parent/'known_hosts'))
c.set_missing_host_key_policy(paramiko.RejectPolicy())
which=sys.argv[1];host='connect.bjb1.seetacloud.com' if which=='new' else 'connect.bjb2.seetacloud.com'
c.connect(host,port=48329 if which=='new' else 52950,username='root',password=os.environ.pop('TASK_REMOTE_PASSWORD'),allow_agent=False,look_for_keys=False,timeout=25)
for job in json.loads(Path(sys.argv[2]).read_text(encoding='utf-8')):
 if job['action']=='exec':
  _,out,err=c.exec_command(job['command'],timeout=120)
  print(out.read().decode(errors='replace'));print(err.read().decode(errors='replace'))
  code=out.channel.recv_exit_status();print('EXIT',code);assert code==0
 else:
  with c.open_sftp() as s:
   getattr(s,job['action'])(job['local'],job['remote']) if job['action']=='put' else s.get(job['remote'],job['local'])
  print('TRANSFER',job['action'],job.get('remote'))
c.close()
