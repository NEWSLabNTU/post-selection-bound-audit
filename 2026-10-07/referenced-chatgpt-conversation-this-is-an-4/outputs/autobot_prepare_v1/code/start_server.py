import os,sys,hashlib,json,shlex
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'work'/'ssh_deps'))
from remote_prepare import connect
o=Path('outputs/autobot_prepare_v1');c=connect('connect.bjb2.seetacloud.com',52950)
source_password=os.environ.pop('TASK_SOURCE_PASSWORD')
digest=hashlib.sha256((o/'inputs_bundle.zip').read_bytes()).hexdigest()
def command(cmd):
    _,out,err=c.exec_command(cmd);txt=out.read().decode();errors=err.read().decode();code=out.channel.recv_exit_status()
    if code:raise RuntimeError(errors)
    return txt
root='/root/autodl-tmp/autobot_prepare_v1'
actual=command('sha256sum '+root+'/inputs_bundle.zip').split()[0];assert actual==digest
extract="import zipfile,pathlib; r=pathlib.Path('/root/autodl-tmp/autobot_prepare_v1'); z=zipfile.ZipFile(r/'inputs_bundle.zip'); assert all(pathlib.PurePosixPath(i.filename).parts[0] in ['code','source','manifests'] and '..' not in pathlib.PurePosixPath(i.filename).parts for i in z.infolist()); z.extractall(r)"
command('/root/autodl-tmp/envs/confirmation/bin/python -B -c '+shlex.quote(extract))
command('chmod 700 '+root+'/code/read_pass.sh')
# No credential in any saved file. This environment variable is consumed only by the scoped SSH askpass child.
command('test ! -e '+root+'/SERVER_PID')
cmd='env TASK_SOURCE_PASSWORD='+shlex.quote(source_password)+' PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 nohup nice -n 19 /root/autodl-tmp/envs/confirmation/bin/python -B '+root+'/code/server_bootstrap.py </dev/null >'+root+'/logs/bootstrap.log 2>&1 & pid=$!; echo "$pid" >'+root+'/SERVER_PID; echo "$pid"'
pid=command(cmd).strip();assert pid.isdigit()
receipt=dict(server='52950',pid=int(pid),bundle_sha256=digest,durable_nohup=True,mini_download_user_approved=True,no_training=True)
(o/'SERVER_LAUNCH.json').write_text(json.dumps(receipt,indent=2))
print(json.dumps(receipt))
c.close()
