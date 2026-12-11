import json,subprocess,sys
from pathlib import Path
w=Path(__file__).parent;sys.path.insert(0,str(w.parents[3]/'cl820_labdrive_loader/exec'))
from transport import ssh
root='/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203'
source=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.4.42.241','ionice -c3 nice -n 19 tar -c -C /home/thsxw/ndpnet_densetnt_evalprep_20261203 native_v1 access.jsonl']
sink=ssh('118',['bash','-c',f'set -euC; mkdir -p {root}; cd {root}; cat > native_v1.tar; ionice -c3 nice -n 19 tar -xf native_v1.tar; wc -c native_v1.tar'])
with (w/'records/transfer_native_r2.txt').open('x',buffering=1) as log:
    print('SOURCE',json.dumps(source),'SINK',json.dumps(sink),file=log)
    a=subprocess.Popen(source,stdout=subprocess.PIPE,stderr=log);b=subprocess.Popen(sink,stdin=a.stdout,stdout=log,stderr=log);a.stdout.close()
    print('LOCAL_PIDS',a.pid,b.pid,file=log)
    br=b.wait();ar=a.wait();print('TRANSFER_RC',ar,br,file=log);assert ar==br==0
print('TRANSFER_COMPLETE')
