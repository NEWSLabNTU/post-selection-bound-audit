"""Copy the already certified environment and sources between authorized hosts."""
import os, sys, json, hashlib, time, shlex
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path.cwd()/'work'/'ssh_deps'))
from remote_prepare import connect

ROOT='/root/autodl-tmp/autobot_prepare_v1'
out=Path('outputs/autobot_prepare_v1')
pw=os.environ.pop('TASK_REMOTE_PASSWORD',None)
old=connect('connect.bjb2.seetacloud.com',52950,pw)
new=connect('connect.bjb1.seetacloud.com',48329)
def command(c,cmd):
    _,a,b=c.exec_command(cmd);txt=a.read().decode();err=b.read().decode();code=a.channel.recv_exit_status()
    if code: raise RuntimeError('remote command failed '+str(code)+' '+err)
    return txt
print(command(old,"test ! -e "+ROOT+" && mkdir -p "+ROOT+"/{source,code,manifests,raw,logs,cert,sn,cache,archive}"),flush=True)
print(command(new,"test ! -e /root/autodl-tmp/autobot_prepare_v1_export && mkdir /root/autodl-tmp/autobot_prepare_v1_export"),flush=True)
# Preserve absolute prefix: conda binaries, .pth and original repository imports retain their certified paths.
archive='/root/autodl-tmp/autobot_prepare_v1_export/certified_environment.tar.gz'
print('PACK_ENV_START',flush=True)
command(new,"nice -n 19 tar -czf "+archive+" -C / root/miniconda3/envs/autobot_v1 root/autodl-tmp/autobot_cert_v1")
nh=command(new,'sha256sum '+archive).split()[0]
ns=new.open_sftp();osf=old.open_sftp()
size=ns.stat(archive).st_size
remote=ROOT+'/archive/certified_environment.tar.gz'
with ns.open(archive,'rb') as src,osf.open(remote,'wb') as dst:
    dst.set_pipelined(True);done=0;last=time.time()
    while True:
        b=src.read(1<<20)
        if not b: break
        dst.write(b);done+=len(b)
        if time.time()-last>20:print('ENV_TRANSFER',done,size,flush=True);last=time.time()
oh=command(old,'sha256sum '+remote).split()[0];assert oh==nh
print('ENV_TRANSFER_HASH_OK',size,flush=True)
command(old,"test ! -e /root/miniconda3/envs/autobot_v1 && test ! -e /root/autodl-tmp/autobot_cert_v1 && nice -n 19 tar -xzf "+remote+" -C /")
for folder in ['code','source','manifests']:
    for p in sorted((out/folder).rglob('*')):
        if not p.is_file(): continue
        rel=p.relative_to(out).as_posix();dest=ROOT+'/'+rel
        command(old,'mkdir -p '+shlex.quote(str(Path(dest).parent).replace('\\','/')))
        osf.put(str(p),dest)
status=dict(archive_bytes=size,sha256=nh,environment='/root/miniconda3/envs/autobot_v1',cert_source='/root/autodl-tmp/autobot_cert_v1',old_root=ROOT)
(out/'DEPLOYMENT.json').write_text(json.dumps(status,indent=2))
print(command(old,"CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 /root/miniconda3/envs/autobot_v1/bin/python -B -c 'import torch,numpy,geopandas; print(torch.__version__,numpy.__version__,geopandas.__version__); print(torch.cuda.is_available())'"),flush=True)
print('DEPLOYMENT_COMPLETE',flush=True)
ns.close();osf.close();old.close();new.close()
