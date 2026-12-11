"""Scoped preparation transport; no credentials stored or printed."""
import os, sys, json
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / 'work' / 'ssh_deps'))
import paramiko

def connect(host, port, password=None):
    client = paramiko.SSHClient()
    client.load_host_keys(str(Path.cwd() / 'work' / 'known_hosts'))
    client.load_host_keys(str(Path.home() / '.ssh' / 'known_hosts'))
    client.set_missing_host_key_policy(paramiko.RejectPolicy())
    client.connect(host, port=port, username='root', password=password,
                   key_filename=str(Path.home()/'.ssh'/'id_ed25519'),
                   allow_agent=True, look_for_keys=False, timeout=25,
                   banner_timeout=40, auth_timeout=30)
    return client

if __name__ == '__main__':
    pw = os.environ.pop('TASK_REMOTE_PASSWORD', None)
    c = connect('connect.bjb2.seetacloud.com', 52950, pw)
    command = Path(sys.argv[1]).read_text(encoding='utf-8')
    _, out, err = c.exec_command(command, timeout=80)
    print(out.read().decode('utf-8', 'replace'))
    print(err.read().decode('utf-8', 'replace'), file=sys.stderr)
    status = out.channel.recv_exit_status()
    c.close()
    sys.exit(status)
