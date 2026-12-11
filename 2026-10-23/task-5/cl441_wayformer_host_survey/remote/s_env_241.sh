# CL441 on 241 (read-only, no files written): package lists of the AutoBot training env, for comparison with 243/139.
export PYTHONDONTWRITEBYTECODE=1
date -Iseconds; hostname
nvidia-smi --query-gpu=index,name,memory.used,memory.free,utilization.gpu --format=csv,noheader
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
PY="$E/bin/python"
"$PY" -B -c "import sys, torch, numpy, h5py; print(sys.version); print('torch', torch.__version__, 'cuda', torch.version.cuda, 'numpy', numpy.__version__, 'h5py', h5py.__version__)" 2>&1 | tail -3
"$PY" -B -c "import einops; print('einops', einops.__version__)" 2>&1 | tail -1
echo "--- pip list"
"$PY" -B -I -m pip list --format=freeze --disable-pip-version-check --no-cache-dir 2>&1
echo "--- conda-meta"
ls "$E/conda-meta" 2>&1
echo "=== end"; date -Iseconds
