from pathlib import Path
import hashlib, os, subprocess
root=Path('D:/Codex/2026-10-23/task-5').resolve(strict=True)
assert root==Path.cwd()
r=root/'cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh'
gitbash=Path('C:/Program Files/Git/bin/bash.exe').resolve(strict=True)
raw=r.read_bytes()
digest=hashlib.sha256(raw).hexdigest()
assert digest=='e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5'
assert len(raw)==5726 and b'\r' not in raw
print(r.relative_to(root),len(raw),digest)
print(gitbash,'--noprofile --norc -n (stdin syntax only)')
p=subprocess.run([str(gitbash),'--noprofile','--norc','-n'],input=raw,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=15,env={k:v for k,v in os.environ.items() if k.upper() in {'SYSTEMROOT','TEMP','TMP','WINDIR','SYSTEMDRIVE'}})
print('bash_rc',p.returncode,'stdout_bytes',len(p.stdout),'stderr_bytes',len(p.stderr))
assert p.returncode==0 and not p.stdout and not p.stderr
assert raw==r.read_bytes()
print('Verified command syntax only. No payload executed.')
