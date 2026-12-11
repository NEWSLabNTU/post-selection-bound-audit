set -e
nvidia-smi
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import os,stat,json,hashlib,base64,datetime
p='/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01/cases/N/truth_run_01/run.log'
assert os.path.realpath(p)==p,'unexpected path redirection'
def ident(s):return dict(dev=s.st_dev,ino=s.st_ino,mode=s.st_mode,size=s.st_size,mtime_ns=s.st_mtime_ns,ctime_ns=s.st_ctime_ns)
before=os.lstat(p);assert stat.S_ISREG(before.st_mode)
fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW)
try:
 opened=os.fstat(fd);assert ident(opened)==ident(before)
 assert opened.st_size<=16777216,'file exceeds predeclared 16 MiB bound'
 with os.fdopen(fd,'rb',closefd=False) as f:raw=f.read(opened.st_size+1)
 after=os.fstat(fd);path_after=os.lstat(p)
 value=dict(path=p,observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),before=ident(before),after=ident(after),path_after=ident(path_after),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),stable=ident(before)==ident(after)==ident(path_after) and len(raw)==before.st_size,payload_base64=base64.b64encode(raw).decode(),disposition='single read completed')
 print('CL286_ORIGINAL_LOG '+json.dumps(value),flush=True)
finally:os.close(fd)
PY
