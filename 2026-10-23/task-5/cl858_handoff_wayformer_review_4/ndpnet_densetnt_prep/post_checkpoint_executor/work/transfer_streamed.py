import base64,hashlib,json,subprocess,sys
from pathlib import Path
w=Path(__file__).parent;sys.path.insert(0,str(w.parents[3]/'cl820_labdrive_loader/exec'))
from transport import ssh
base=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.4.42.241']
staging="set -eu\npython3 -B - <<'PY'\nfrom pathlib import Path\nimport base64\nwith Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203/build_stream.py').open('xb') as f:f.write(base64.b64decode("+repr(base64.b64encode((w/'build_stream.py').read_bytes()).decode())+"))\nPY\n"
archive=w/'native_history_stream_v1.tar'
source=base+['cd /home/thsxw/ndpnet_densetnt_evalprep_20261203 && env CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 ionice -c3 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B build_stream.py']
root='/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/buffered_v1'
with (w/'records/transfer_streamed.txt').open('x',buffering=1) as log:
    p=subprocess.run(base+['bash --noprofile --norc -s'],input=staging.encode(),stdout=log,stderr=log);assert p.returncode==0
    print('SOURCE',json.dumps(source),file=log)
    with archive.open('xb') as f:p=subprocess.run(source,stdout=f,stderr=log,stdin=subprocess.DEVNULL)
    print('DOWNLOAD_RC',p.returncode,'BYTES',archive.stat().st_size,file=log);assert p.returncode==0
    h=hashlib.sha256()
    with archive.open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
    print('LOCAL_SHA256',h.hexdigest(),file=log);print('DOWNLOAD_COMPLETE',archive.stat().st_size,flush=True)
    cmd=ssh('118',['bash','-c',f'set -euC; mkdir -p {root}; cd {root}; cat > native_v1.tar; sha256sum native_v1.tar; ionice -c3 nice -n 19 tar -xf native_v1.tar'])
    print('SINK',json.dumps(cmd),file=log)
    with archive.open('rb') as f:p=subprocess.run(cmd,stdin=f,stdout=log,stderr=log)
    print('UPLOAD_RC',p.returncode,file=log);assert p.returncode==0
print('TRANSFER_COMPLETE')
