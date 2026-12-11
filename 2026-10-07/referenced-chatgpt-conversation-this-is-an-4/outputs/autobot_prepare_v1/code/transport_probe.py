import os,sys,time
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'work'/'ssh_deps'))
from remote_prepare import connect
c=connect('connect.bjb2.seetacloud.com',52950,os.environ.pop('TASK_REMOTE_PASSWORD',None))
p='/root/autodl-tmp/autobot_prepare_v1/logs/transport_probe.bin'
i,o,e=c.exec_command("cat > "+p)
b=b'\0'*(1<<20);t=time.time()
for _ in range(8):i.write(b)
i.flush();i.channel.shutdown_write()
code=o.channel.recv_exit_status();assert code==0
print('exec_MB_s',8/(time.time()-t),flush=True)
_,o,e=c.exec_command('/root/autodl-tmp/envs/confirmation/bin/python -B -c "import paramiko; print(paramiko.__version__)"')
print(o.read().decode(),e.read().decode(),flush=True)
c.close()
