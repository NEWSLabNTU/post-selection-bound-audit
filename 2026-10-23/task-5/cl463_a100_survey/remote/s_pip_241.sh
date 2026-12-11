nvidia-smi -L
export PYTHONDONTWRITEBYTECODE=1
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
"$E/bin/python" -B -I -c 'import sys,platform;print(sys.version.split()[0],platform.machine())'
echo "--- pip list"
"$E/bin/python" -B -I -m pip list --format=freeze --disable-pip-version-check --no-cache-dir 2>&1
echo "--- conda-meta"
ls "$E/conda-meta" 2>&1
