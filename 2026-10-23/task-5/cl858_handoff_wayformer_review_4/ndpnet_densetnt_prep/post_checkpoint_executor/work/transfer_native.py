import io,json,subprocess,sys,tarfile,hashlib
from pathlib import Path
w=Path(__file__).parent;prep=w.parents[1];t5=prep.parents[1]
sys.path.insert(0,str(t5/'cl820_labdrive_loader/exec'))
from transport import ssh
remote='/home/thsxw/ndpnet_densetnt_evalprep_20261203'
bulk='/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203'
with (w/'records/transfer_native.txt').open('x',buffering=1) as log:
    archive=w/'runtime_stage.tar'
    with tarfile.open(archive,'x') as tar:
        for name in ('readback_118.py','shared_actions.py'):
            tar.add(w/name,arcname=name)
        tar.add(prep/'shared/womd_roster.py',arcname='womd_roster.py')
        tar.add(prep/'densetnt/executor/records/scenario_descriptor_set.pb',arcname='scenario_descriptor_set.pb')
        tar.add(w/'indexes',arcname='indexes')
    cmd=ssh('118',['bash','-c',f'mkdir -p {remote}; cd {remote}; tar -xf -'])
    print('STAGE',json.dumps(cmd),file=log)
    with archive.open('rb') as f:p=subprocess.run(cmd,stdin=f,stdout=log,stderr=log)
    print('STAGE_RC',p.returncode,file=log);assert p.returncode==0
    source=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.4.42.241','ionice -c3 nice -n 19 tar -c -C /home/thsxw/ndpnet_densetnt_evalprep_20261203 native_v1 access.jsonl']
    sink=ssh('118',['bash','-c',f'mkdir -p {bulk}; test ! -e {bulk}/native_v1; cd {bulk}; ionice -c3 nice -n 19 tar -xf -'])
    print('SOURCE',json.dumps(source),'SINK',json.dumps(sink),file=log)
    a=subprocess.Popen(source,stdout=subprocess.PIPE,stderr=log)
    b=subprocess.Popen(sink,stdin=a.stdout,stdout=log,stderr=log);a.stdout.close()
    br=b.wait();ar=a.wait();print('TRANSFER_RC',ar,br,file=log);assert ar==br==0
print('TRANSFER_COMPLETE')
