# CL1014-01 first call, 241, read-only: versions in unitraj_cu128 (supplement decision 1). Writes nothing.
set -u
export LC_ALL=C CUDA_VISIBLE_DEVICES=''
echo "CLOCK $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
df -B1 /mnt/evo
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
ls -l $E/bin/python $E/bin/python3* 2>&1 | head -5
$E/bin/python -I -B - <<'PY'
import sys, importlib
print('python', sys.version.split()[0], sys.executable)
for name in ['numpy', 'scipy', 'torch', 'omegaconf', 'h5py', 'metadrive', 'scenarionet', 'tqdm', 'matplotlib', 'hydra']:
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
try:
    from metadrive.scenario.scenario_description import MetaDriveType
    print('METADRIVE_TYPE_OK', MetaDriveType.VEHICLE)
except Exception as exc:
    print('METADRIVE_TYPE_FAIL', type(exc).__name__, str(exc)[:200])
try:
    from scenarionet.common_utils import read_scenario, read_dataset_summary
    print('SCENARIONET_FUNCS_OK')
except Exception as exc:
    print('SCENARIONET_FUNCS_FAIL', type(exc).__name__, str(exc)[:200])
PY
echo "CLOCK_END $(date '+%F %T %z')"
