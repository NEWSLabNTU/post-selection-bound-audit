# CL447 supplement 11 step 1 (read-only): per-batch source sizes from the bound train scene manifests; compressibility of a 200-file sample of train batch 0001
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
S=/mnt/disk1/thsxw/cl447_wayformer_h5
nice -n 19 ionice -c3 python3 -B - <<'PYEOF'
import json,os,hashlib
c=json.load(open('/mnt/disk1/thsxw/cl447_wayformer_h5/inputs/wf_config_v4.json'))
for b in c['batches']:
    raw=open(b['scene_manifest']['path'],'rb').read()
    assert hashlib.sha256(raw).hexdigest()==b['scene_manifest']['sha256']
    sc=json.loads(raw)['scenes']; n=sum(os.path.getsize(s['path']) for s in sc)
    aux=sum(os.path.getsize(b[k]['path']) for k in ('scene_manifest','dataset_mapping','conversion_binding','start_tokens') if b.get(k))
    print('SRC',b['batch_id'],len(sc),n,aux,'autobot_root_0h5',os.path.getsize(b['autobot_root']+'/0.h5'),flush=True)
    if b['batch_id'].endswith('0001'):
        pick=[s['path'] for s in sc[::max(1,len(sc)//200)]][:200]
        tot=sum(os.path.getsize(p) for p in pick)
        import subprocess,time
        t=time.time()
        tar=subprocess.Popen(['tar','-cPf','-']+pick,stdout=subprocess.PIPE)
        z=subprocess.Popen(['zstd','-T2','-3','-q','-c'],stdin=tar.stdout,stdout=subprocess.PIPE)
        out=0
        for block in iter(lambda: z.stdout.read(1<<20),b''): out+=len(block)
        print('SAMPLE files',len(pick),'raw',tot,'zstd3',out,'secs',round(time.time()-t,1),flush=True)
PYEOF
date -Iseconds
