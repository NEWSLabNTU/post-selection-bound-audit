# CL1014 phase A step 1, 241, read-only: GPU state, /mnt/evo free space, the cde6c99c window list, the Python
# environment for the native Wayformer dataset code, and the training converted_v2 layout (one shard's file names).
# Writes nothing, starts nothing that stays.
set -u
export LC_ALL=C
echo "CLOCK $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
echo "== df"
df -B1 /mnt/evo
echo "== window list"
W=/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
stat -c '%n bytes=%s mtime=%y' $W
sha256sum $W
wc -l < $W
echo "== rehearsal folder (must not exist yet)"
ls -ld /mnt/evo/thsxw/womd_train/cl992_p5_rehearsal 2>&1
echo "== environment"
E=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2
ls -l $E/bin/python* 2>&1
$E/bin/python -I -B - <<'PY'
import sys, importlib
print('python', sys.version.split()[0], sys.executable)
for name in ['numpy', 'h5py', 'torch', 'omegaconf', 'scenarionet', 'metadrive', 'tqdm', 'matplotlib', 'hydra']:
    try:
        m = importlib.import_module(name)
        print('IMPORT_OK', name, getattr(m, '__version__', '?'), getattr(m, '__file__', '?'))
    except Exception as exc:
        print('IMPORT_FAIL', name, type(exc).__name__, str(exc)[:200])
try:
    import h5py
    print('LZF', h5py.h5z.filter_avail(h5py.h5z.FILTER_LZF))
except Exception as exc:
    print('LZF_FAIL', exc)
PY
echo "== converted_v2"
C=/mnt/evo/thsxw/womd_train/converted_v2
ls -1 $C | wc -l
ls -1 $C | head -3
ls -l $C/00008 | head -12
ls -1 $C/00008 | wc -l
head -c 600 $C/00008/raw_identity.jsonl; echo
echo "CLOCK_END $(date '+%F %T %z')"
