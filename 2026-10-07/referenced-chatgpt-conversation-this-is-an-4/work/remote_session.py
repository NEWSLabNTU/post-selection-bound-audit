import json
import os
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path(__file__).parent / 'ssh_deps'))
import paramiko

client = paramiko.SSHClient()
known = Path(__file__).parent / 'known_hosts'
if known.exists():
    client.load_host_keys(str(known))
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
secret = os.environ.pop('TASK_REMOTE_PASSWORD')
client.connect(os.environ.get('TASK_REMOTE_HOST','connect.bjb2.seetacloud.com'),
               port=int(os.environ.get('TASK_REMOTE_PORT','52950')), username='root',
               password=secret, allow_agent=False, look_for_keys=False, timeout=25)
del secret
client.save_host_keys(str(known))
print('CONNECTED', flush=True)
for line in (open(sys.argv[1], encoding='utf-8') if len(sys.argv) > 1 else sys.stdin):
    try:
        job = json.loads(line)
        if job['action'] == 'close':
            break
        if job['action'] == 'exec':
            _, out, err = client.exec_command(job['command'], timeout=120)
            print(out.read().decode('utf-8', errors='replace'), end='')
            print(err.read().decode('utf-8', errors='replace'), end='')
            print('EXIT', out.channel.recv_exit_status())
        elif job['action'] in ('put', 'get'):
            with client.open_sftp() as sftp:
                if job['action'] == 'put':
                    sftp.put(job['local'], job['remote'])
                else:
                    sftp.get(job['remote'], job['local'])
            print('TRANSFER_OK')
    except Exception as exc:
        print(type(exc).__name__, str(exc))
    print('JOB_DONE', flush=True)
client.close()
