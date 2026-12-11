set -euo pipefail
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
cd -- "$root"
/usr/bin/timeout 180s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin HOME="$root/home" TMPDIR="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" CUDA_VISIBLE_DEVICES= PYTHONPATH="$root/archive_entry_r2" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B "$root/compare_acceptance.py" native-description native_a native_b --epoch 2 --parameter-names "$root"/native_a/runs/*/parameter_names.json
