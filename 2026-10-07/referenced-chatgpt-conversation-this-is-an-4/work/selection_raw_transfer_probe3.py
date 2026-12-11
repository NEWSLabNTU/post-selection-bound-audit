from pathlib import Path
import os,sys,time
sys.path.insert(0,str(Path(__file__).parent/'ssh_deps'))
import paramiko
c=paramiko.SSHClient();c.load_host_keys(str(Path(__file__).parent/'known_hosts'));c.set_missing_host_key_policy(paramiko.RejectPolicy());c.connect(os.environ.pop('TASK_REMOTE_HOST'),port=int(os.environ.pop('TASK_REMOTE_PORT')),username='root',password=os.environ.pop('TASK_REMOTE_PASSWORD'),allow_agent=False,look_for_keys=False,timeout=25)
a=c.get_transport().open_session(window_size=16*1024*1024,max_packet_size=65536);a.settimeout(90);cmd="/root/autodl-tmp/selector_listwise_v1/env/bin/python -c 'import sys;f=open(\"/root/autodl-tmp/selector_selection_conditioned_v1/selection_conditioned_results.zip\",\"rb\");f.seek(100000000);sys.stdout.buffer.write(f.read(8388608))'";start=time.monotonic();a.exec_command(cmd);a.shutdown_write();count=0
while count<8388608:
 b=a.recv(1024*1024)
 if not b:break
 count+=len(b)
code=a.recv_exit_status();print('RAW_EXIT',code,'BYTES',count,'STDERR',(a.recv_stderr(2000).decode(errors='replace') if a.recv_stderr_ready() else ''));assert count==8388608 and code==0
print('RAW_TRANSFER_BYTES',count,'ELAPSED',time.monotonic()-start,flush=True);c.close()
