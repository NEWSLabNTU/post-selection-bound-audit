nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
exec nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
root=/mnt/evo/thsxw/womd_probe
code=/home/thsxw/cl131/cl196_womd_stage0
test -w /mnt/evo
available=$(df -B1 --output=avail /mnt/evo | tail -n 1 | tr -d ' ')
test "$available" -ge 50000000000
mkdir -p "$code" "$root/env_pkgs" "$root/tmp" "$root/pip_cache" "$root/conda_envs"
export CONDA_PKGS_DIRS="$root/env_pkgs"
export CONDA_ENVS_PATH="$root/conda_envs"
export TMPDIR="$root/tmp"
export PIP_CACHE_DIR="$root/pip_cache"
export PYTHONDONTWRITEBYTECODE=1
test ! -e "$root/env_stage0_py39"
set +e
/home/thsxw/miniconda3/bin/conda create --yes --prefix "$root/env_stage0_py39" --override-channels --channel conda-forge python=3.9 protobuf=3.20 pip > "$code/conda_create.log" 2>&1
rc=$?
set -e
tail -n 100 "$code/conda_create.log"
if [ "$rc" -ne 0 ]; then printf 'STOP_ENV_CREATE rc=%s\n' "$rc"; exit "$rc"; fi
"$root/env_stage0_py39/bin/python" -m pip freeze > "$code/pip_freeze_after_conda.txt"
"$root/env_stage0_py39/bin/python" --version
"$root/env_stage0_py39/bin/python" -c 'import google.protobuf; print("protobuf",google.protobuf.__version__)'
printf 'ENV_BASE_CREATED\n'
CL196
