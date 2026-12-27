nvidia-smi
date -Is
hostname
nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.total,memory.used,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
for d in /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015 /home/thsxw/cl788/full01_20261130_s05/full/cache /home/thsxw/cl812_s0{6,7,8}_rehearsal_01/ledgers/formal; do
 echo "SOURCE $d"
 if [ ! -d "$d" ] || [ "$(realpath -e "$d")" != "$d" ]; then echo "absent or redirected"; continue; fi
 stat -c '%F %A %U %n' "$d"
 nice -n 19 python3 -IBS - "$d" <<'PY'
import os,sys,collections,re
root=sys.argv[1]
bad=re.compile('label|truth|held.?out|hold.?out|seal|confirm|scor',re.I)
sizes=collections.Counter()
def err(ex):print('error walking',ex.errno)
for d,ds,fs in os.walk(root,onerror=err):
 ds[:]=[x for x in ds if not bad.search(x) and not os.path.islink(os.path.join(d,x))]
 if d==root:print('root dirs',sorted(ds)[:16])
 for f in fs:
  if bad.search(f):continue
  p=os.path.join(d,f)
  if os.path.islink(p):continue
  n=os.stat(p).st_size
  rel=os.path.relpath(p,root)
  sizes[rel.split('/')[0] if '/' in rel else '.']+=n
  if n>100000000 or f.lower().endswith(('.ckpt','.pt','.pth','.safetensors')) or (d==root and len(fs)<40):
   print(rel,n)
print('top groups',len(sizes),sizes.most_common(8),'total',sum(sizes.values()))
PY
done
date -Is
