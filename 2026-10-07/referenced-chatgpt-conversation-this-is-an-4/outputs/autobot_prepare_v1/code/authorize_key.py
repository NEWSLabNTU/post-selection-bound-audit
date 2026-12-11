import os,sys,hashlib,json,time
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'work'/'ssh_deps'))
from remote_prepare import connect
key=(Path.home()/'.ssh/id_ed25519.pub').read_bytes().strip()
assert key.startswith(b'ssh-ed25519 ') and b'\n' not in key
c=connect('connect.bjb2.seetacloud.com',52950,os.environ.pop('TASK_REMOTE_PASSWORD',None));s=c.open_sftp()
try:s.stat('/root/.ssh')
except IOError:s.mkdir('/root/.ssh',mode=0o700)
p='/root/.ssh/authorized_keys'
try:
    with s.open(p,'rb') as f:before=f.read()
except IOError:before=b''
(Path('outputs/autobot_prepare_v1/source')/'authorized_keys_before.txt').write_bytes(before)
added=key not in [line.strip() for line in before.splitlines()]
if added:
    with s.open(p,'ab') as f:f.write((b'\n' if before and not before.endswith(b'\n') else b'')+key+b'\n')
    if not before:s.chmod(p,0o600)
with s.open(p,'rb') as f:after=f.read()
assert key in [line.strip() for line in after.splitlines()]
Path('outputs/autobot_prepare_v1/SSH_AUTHORIZATION_RECEIPT.json').write_text(json.dumps(dict(user_authorized=True,added=added,before_sha256=hashlib.sha256(before).hexdigest(),after_sha256=hashlib.sha256(after).hexdigest(),existing_entries_preserved=True),indent=2))
print('AUTHORIZED_PUBLIC_KEY_ADDED',added)
s.close();c.close()
