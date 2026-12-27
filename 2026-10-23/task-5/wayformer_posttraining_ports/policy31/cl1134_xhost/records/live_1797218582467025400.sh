nvidia-smi --query-gpu=index --format=csv
set -eu
umask 077
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
test $(sha256sum compare60.py | cut -d' ' -f1) = ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d
test $(sha256sum start60.py | cut -d' ' -f1) = 558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export HOME="$PWD/cpu_check41" TMPDIR="$PWD/cpu_check41" XDG_CACHE_HOME="$PWD/cpu_check41" MPLCONFIGDIR="$PWD/cpu_check41" WANDB_MODE=disabled
nice -n 19 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS start60.py reviewed-start subset 65545b831c306ddb5647d0b94a8d78e2194ca31908f6920d32129b05c10b866d
