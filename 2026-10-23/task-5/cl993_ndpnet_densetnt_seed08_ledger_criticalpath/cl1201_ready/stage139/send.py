"""D-only CL1246A transfer, no overwrite, direct pinned 139."""
import sys,hashlib,os,subprocess,re,datetime
from pathlib import Path
s=Path(__file__).resolve().parent
assert s.drive.upper()=='D:' and all(Path(os.environ[k]).drive.upper()=='D:' for k in ['TEMP','TMP','TMPDIR','XDG_CACHE_HOME'])
src=Path(sys.argv[1]).resolve(); name=sys.argv[2]; want=sys.argv[3]
assert src.drive.upper()=='D:' and re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*',name)
j='/mnt/wd/thsxw/n0_ndp08_139'
ssh=['ssh','-F','none','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','IdentitiesOnly=yes','-o','ConnectTimeout=12','-o','ServerAliveInterval=15','-i',str(Path.home()/'.ssh/id_ed25519'),'thsxw@10.4.42.139']
def now():return datetime.datetime.now().astimezone().isoformat()
with (s/'logs'/(name+'.txt')).open('x',encoding='utf8') as log:
 def say(*args):print(*args,flush=True);print(*args,file=log,flush=True)
 h=hashlib.sha256()
 with src.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''): h.update(b)
  say(now(),'SOURCE',src,src.stat().st_size,h.hexdigest())
  if h.hexdigest()!=want:sys.exit('SOURCE CONFLICT')
  f.seek(0)
  init='mkdir -m 700 '+j+' && ' if name=='native.tar' else ''
  cmd=init+f"cd {j} && umask 077 && set -C && cat > {name} && date -Is && stat -c %s {name} && sha256sum {name}"
  r=subprocess.run(ssh+[cmd],stdin=f,capture_output=True,timeout=1800)
  say(now(),'ARRIVED',j+'/'+name,r.returncode,r.stdout.decode(),r.stderr.decode()[-400:])
  if r.returncode or r.stdout.decode().splitlines()[-2:]!=[str(src.stat().st_size),want+'  '+name]:sys.exit('ARRIVAL NOT CONFIRMED')
