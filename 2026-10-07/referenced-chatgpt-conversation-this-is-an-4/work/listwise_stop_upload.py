from pathlib import Path
import os,signal
target='/root/autodl-tmp/selector_listwise_v1/frozen_inputs.zip'
target=str(Path(target).resolve())
for p in Path('/proc').iterdir():
    if not p.name.isdigit():continue
    try:
        cmd=(p/'cmdline').read_bytes()
        if any(os.readlink(fd)==target for fd in (p/'fd').iterdir()):
            print('OWN_UPLOAD_WRITER',p.name,cmd.split(b'\0')[0].decode(errors='replace'))
            if b'sftp' in cmd or b'sshd:' in cmd:os.kill(int(p.name),signal.SIGTERM)
    except (FileNotFoundError,PermissionError,ProcessLookupError):pass
