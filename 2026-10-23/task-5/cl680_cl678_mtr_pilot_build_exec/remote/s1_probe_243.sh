nvidia-smi
set -u
echo "CLOCK $(date -Iseconds)"
echo "ARCH $(uname -m)"
echo "NPROC $(nproc)"
grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
echo "LOADAVG $(cat /proc/loadavg)"
echo "SESSIONS $(who | wc -l)"
who | awk '{print "SESSION_USER", $1}' | sort | uniq -c
echo 'TOP_CPU (user pcpu pmem comm)'
ps -eo user,pcpu,pmem,comm --sort=-pcpu | head -12
df -B1 --output=source,size,used,avail,pcent,target /mnt/disk1
echo "TOOLS nice=$(command -v nice) ionice=$(command -v ionice) gnu_time=$(ls /usr/bin/time 2>&1)"
PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "ENV_PY $PY $($PY -V 2>&1)"
ROOT=/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
echo "UNITRAJ_ROOT $ROOT $(readlink -f $ROOT)"
for f in unitraj/datasets/base_dataset.py unitraj/datasets/MTR_dataset.py unitraj/datasets/wayformer_dataset.py unitraj/datasets/common_utils.py unitraj/datasets/types.py unitraj/datasets/__init__.py unitraj/utils/visualization.py unitraj/configs/config.yaml unitraj/configs/method/MTR.yaml unitraj/configs/method/wayformer.yaml; do
  echo "SRC $(sha256sum $ROOT/$f 2>&1)"
done
echo "SITE_PKGS $($PY -I -B -c 'import metadrive,scenarionet,h5py,numpy,omegaconf; print(metadrive.__file__, scenarionet.__file__, h5py.__version__, numpy.__version__, omegaconf.__version__)' 2>&1 | tail -1)"
P=/mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2
echo "WF_PRODUCT $P"
ls -la $P
sha256sum $P/file_list.pkl
sha256sum /mnt/disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0001/attempt-2/BATCH_RECEIPT.json
sha256sum /mnt/disk1/thsxw/cl447_wayformer_h5/inputs/wayformer_read_config.json
nice -n 19 ionice -c2 -n7 python3 -I -B - <<'PY'
import hashlib, json, os, pickle, stat
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()
man = '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json'
print('B1_MANIFEST_SHA', sha(man), 'expected cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d')
doc = json.load(open(man, encoding='utf-8'))
rows = doc['scenes']
root = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001'
mp = root + '/dataset_mapping.pkl'
print('B1_MAPPING_SHA', sha(mp), 'expected ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d')
on_disk = []
for d, sub, files in os.walk(root):
    for n in files:
        on_disk.append(os.path.join(d, n))
pkl = [p for p in on_disk if os.path.basename(p).startswith('sd_nuplan_v1.1_')]
other = sorted(os.path.relpath(p, root) for p in on_disk if p not in set(pkl))
print('B1_ROOT_FILES total', len(on_disk), 'scene_pkls', len(pkl), 'other', other)
print('B1_MANIFEST_ROWS', len(rows), 'batch_id', doc.get('batch_id'))
mset = {r['path'] for r in rows}
print('B1_SET manifest_minus_disk', len(mset - set(pkl)), 'disk_minus_manifest', len(set(pkl) - mset))
bad = 0
nbytes = 0
for r in rows:
    nbytes += os.path.getsize(r['path'])
    if sha(r['path']) != r['sha256']:
        bad += 1
print('B1_SHA_FULL checked', len(rows), 'mismatch', bad, 'bytes', nbytes)
idx = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0002/scenes/index'
mp2 = idx + '/dataset_mapping.pkl'
print('B2_MAPPING_SHA', sha(mp2), 'expected 5c4b1328e279f62ebcfd9d08c48773dec49ca01c5f24bab2eb2eac32a138ceca')
m2 = pickle.load(open(mp2, 'rb'))
print('B2_MAPPING_ENTRIES', len(m2))
for i, (name, rel) in enumerate(list(m2.items())[:20]):
    p = os.path.join(idx, rel, name)
    try:
        st = os.stat(p)
        kind = 'regular' if stat.S_ISREG(st.st_mode) else 'other'
        print('B2_HEAD', i, kind, st.st_size, p)
    except FileNotFoundError:
        print('B2_HEAD', i, 'missing', -1, p)
PY
echo "CLOCK_END $(date -Iseconds) LOADAVG_END $(cat /proc/loadavg)"
