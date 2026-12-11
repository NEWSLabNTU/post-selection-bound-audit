nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import pathlib,hashlib,json,shutil,subprocess,zipfile,collections,io
import numpy as np
root=pathlib.Path('/mnt/evo/thsxw/womd_probe');p=root/'stage1'
source=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py')
assert hashlib.sha256(source.read_bytes()).hexdigest()=='c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
lines=source.read_text().splitlines()
print('BOUND_SOURCE_LINES')
for i in range(105,155):print('%d: %s'%(i+1,lines[i]))
def du(path,apparent=False):
    args=['du','-s','-B1']+(['--apparent-size'] if apparent else [])+[str(path)]
    return int(subprocess.check_output(args,text=True).split()[0])
rows=[json.loads(s) for s in (p/'cache/WINDOWS.jsonl').read_text().splitlines()]
ws=[json.loads(s) for s in (root/'stage0/windows.jsonl').read_text().splitlines()]
assert len(rows)==484 and len(ws)==5954
stage=du(p);cache=du(p/'cache');logical=du(p,True)
shapes=collections.Counter();types=collections.Counter();byfield=collections.Counter()
for row in rows:
    with zipfile.ZipFile(p/'cache'/row['npz_file']) as z:
        for entry in z.infolist():
            byfield[entry.filename]+=entry.file_size
            with z.open(entry) as f:
                version=np.lib.format.read_magic(f)
                shape,order,dtype=np.lib.format._read_array_header(f,version)
            shapes[str((entry.filename,shape))]+=1;types[str((entry.filename,str(dtype)))]+=1
n=sum(1+2*w['context_occupancy']+14*w['L'] for w in ws)
full=n*(6*60*5*4+6*4+2+1+2+4+130)*2
xy30=n*(6*30*2*4+6*4+2+1+2+4+130)*2
free=shutil.disk_usage('/mnt/evo').free;projected=cache/len(rows)*5954
summary=dict(stage1_allocated_bytes=stage,stage1_apparent_bytes=logical,cache_allocated_bytes=cache,
    completed_windows=len(rows),mean_cache_allocated_bytes=cache/len(rows),projected_cache_5954_bytes=projected,
    previously_observed_free_drop_bytes=266543509504-206524567552,
    task_current_allocated_bytes_since_absent_stage1=stage,free_bytes=free,
    metadata_action_estimate_per_seed=n,full_ledger_two_seeds_bytes=full,xy30_ledger_two_seeds_bytes=xy30,
    free_after_projected_cache_and_full_ledger=free-max(0,projected-cache)-full,
    npy_bytes_by_field=dict(byfield),numpy=np.__version__)
print('SUPP03_DISK_SUMMARY',json.dumps(summary))
print('ARRAY_DTYPES',json.dumps(dict(types)))
print('MAP_SHAPES',json.dumps({k:v for k,v in shapes.items() if 'map' in k}))
print('STOP_FILES',json.dumps(sorted(q.name for q in p.glob('STOP_*'))))
print('INPUT_PID_ALIVE',pathlib.Path('/proc/1581847').exists())
PY
