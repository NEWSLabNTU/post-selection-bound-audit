nvidia-smi
set -eu
date -Ins
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
df -B1 --output=target,size,used,avail /tmp3 /dev/shm / /home
awk '/^MemTotal:|^MemAvailable:|^SwapTotal:|^SwapFree:/' /proc/meminfo
for tool in timeout nice ionice rsync scp ssh nvcc; do
    if command -v "$tool"; then :; else printf 'UNAVAILABLE %s\n' "$tool"; fi
done
if ip route get 10.4.42.243; then :; else printf 'NO_ROUTE_TO_243\n'; fi
root=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
for f in unitraj/datasets/base_dataset.py unitraj/datasets/MTR_dataset.py \
    unitraj/datasets/wayformer_dataset.py unitraj/datasets/common_utils.py \
    unitraj/datasets/types.py unitraj/datasets/__init__.py unitraj/utils/visualization.py \
    unitraj/configs/config.yaml unitraj/configs/method/MTR.yaml unitraj/configs/method/wayformer.yaml \
    unitraj/train.py unitraj/models/mtr/MTR.py unitraj/models/mtr/motion_utils.py \
    unitraj/models/base_model/base_model.py; do
    printf 'SRC %s ' "$f"
    if test -r "$root/$f"; then sha256sum < "$root/$f"; else printf 'ABSENT\n'; fi
done
for q in 'val_set = build_dataset' 'logger=None if cfg.debug' 'find_latest_checkpoint(search_pattern)' 'train_batch_size.*len(cfg.devices)'; do
    grep -n -- "$q" "$root/unitraj/train.py" || :
done
for q in 'shutil.rmtree(self.cache_path)' "file_info\['h5_path'\] = hdf5_path"; do
    grep -n -- "$q" "$root/unitraj/datasets/base_dataset.py" || :
done
CUDA_VISIBLE_DEVICES='' timeout 90s /home/thsxw/cl464/venv310/bin/python -B - "$root" <<'PY'
import glob
import hashlib
import importlib.util
import json
import os
import pwd
import sys

root = sys.argv[1]
work = '/tmp3/thsxw_wf/formal_v3_2'
daemon_base = 'formal_daemon_v3_2.py'
watch_base = 'watch_probe_v5_3.py'
state = json.load(open(work + '/daemon_state.json', encoding='utf-8'))
print('STATE', json.dumps({
    'third_started': state.get('third_started'),
    'runs': {rid: {k: run.get(k) for k in ('state', 'card', 'pid', 'started', 'config', 'config_sha256')}
             for rid, run in state['runs'].items()},
}, sort_keys=True))

def fingerprint(path):
    if os.path.isfile(path):
        with open(path, 'rb') as source:
            print('FILE', path, hashlib.sha256(source.read()).hexdigest())
    else:
        print('ABSENT', path)

fingerprint(work + '/tools/' + daemon_base)
fingerprint(work + '/tools/' + watch_base)
fingerprint('/home/thsxw/wf_train/tools/' + watch_base)

uid = os.getuid()
for raw in os.scandir('/proc'):
    if not raw.name.isdecimal():
        continue
    try:
        if raw.stat().st_uid != uid:
            continue
        with open(raw.path + '/cmdline', 'rb') as proc:
            argv = proc.read().decode(errors='replace').rstrip('\x00').split('\x00')
        is_daemon = any(arg.endswith('/' + daemon_base) for arg in argv)
        trainer_pid = {str(run.get('pid')) for run in state['runs'].values() if run.get('state') == 'running'}
        if is_daemon or raw.name in trainer_pid:
            cwd = os.readlink(raw.path + '/cwd')
            print('OWN_PROCESS', raw.name, pwd.getpwuid(uid).pw_name, cwd,
                  'daemon' if is_daemon else 'trainer')
            if is_daemon:
                for arg in argv:
                    if arg.endswith('/' + daemon_base):
                        fingerprint(os.path.realpath(os.path.join(cwd, arg)))
    except (PermissionError, ProcessLookupError, FileNotFoundError):
        continue

for op in ('knn', 'attention'):
    ext = op + '_cuda'
    files = sorted(glob.glob(os.path.join(root, 'unitraj/models/mtr/ops', op, ext + '*.so')))
    if not files:
        print('OP', op, 'NOT_BUILT_AT_DEPLOYED_PACKAGE_PATH')
        continue
    import torch
    for path in files:
        spec = importlib.util.spec_from_file_location(ext, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        print('OP', op, 'IMPORTED', path, 'torch', torch.__version__)
PY
date -Ins
