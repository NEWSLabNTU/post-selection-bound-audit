import sys, json, os
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'ssh_deps'))
import paramiko
c = paramiko.SSHClient()
c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
password = os.environ.pop('TASK_SSH_PASSWORD')
c.connect(os.environ.get('TASK_SSH_HOST', 'connect.bjb2.seetacloud.com'), port=int(os.environ.get('TASK_SSH_PORT', '52950')), username='root', password=password, timeout=30, allow_agent=False, look_for_keys=False)
del password
print('CONNECTED', flush=True)
for line in (open(sys.argv[1], encoding='utf-8') if len(sys.argv) > 1 else sys.stdin):
    try:
        job = json.loads(line)
        if job['action'] == 'exec':
            _, stdout, stderr = c.exec_command(job['command'], timeout=120)
            print(stdout.read().decode('utf-8', errors='replace'), end='')
            print(stderr.read().decode('utf-8', errors='replace'), end='')
            print('EXIT', stdout.channel.recv_exit_status())
        elif job['action'] in ('put', 'get'):
            with c.open_sftp() as s:
                if job['action'] == 'put': s.put(job['local'], job['remote'])
                else: s.get(job['remote'], job['local'])
            print('TRANSFER_OK')
        elif job['action'] == 'close': break
    except Exception as e:
        print(type(e).__name__, str(e))
    print('JOB_DONE', flush=True)
c.close()
