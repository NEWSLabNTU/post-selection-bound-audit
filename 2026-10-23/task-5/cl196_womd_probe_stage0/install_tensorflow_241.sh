nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
exec nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
root=/mnt/evo/thsxw/womd_probe
code=/home/thsxw/cl131/cl196_womd_stage0
export TMPDIR="$root/tmp"
export PIP_CACHE_DIR="$root/pip_cache"
export PYTHONDONTWRITEBYTECODE=1
set +e
"$root/env_stage0_py39/bin/python" -m pip install 'tensorflow==2.11.0' 'protobuf==3.20.3' 'numpy>=1.23,<2' > "$code/pip_tensorflow.log" 2>&1
rc=$?
set -e
cat "$code/pip_tensorflow.log"
"$root/env_stage0_py39/bin/python" -m pip freeze --all > "$code/pip_freeze.txt"
if [ "$rc" -ne 0 ]; then printf 'STOP_ENV_INSTALL rc=%s\n' "$rc"; exit "$rc"; fi
"$root/env_stage0_py39/bin/python" -m pip check
"$root/env_stage0_py39/bin/python" -c 'import tensorflow as tf,google.protobuf,numpy; print(tf.__version__,google.protobuf.__version__,numpy.__version__); assert tf.__version__=="2.11.0"; assert google.protobuf.__version__.startswith("3.20."); print(tf.config.list_physical_devices("GPU"))'
printf 'ENV_TENSORFLOW_INSTALLED\n'
CL196
