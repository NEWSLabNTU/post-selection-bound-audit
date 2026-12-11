nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
exec nice -n 19 bash --noprofile --norc -s <<'CL196'
set -eu
root=/mnt/evo/thsxw/womd_probe
code=/home/thsxw/cl131/cl196_womd_stage0
export CONDA_PKGS_DIRS="$root/env_pkgs" CONDA_ENVS_PATH="$root/conda_envs"
export TMPDIR="$root/tmp" PIP_CACHE_DIR="$root/pip_cache" PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
export MPLCONFIGDIR="$root/mplconfig"
test -w /mnt/evo
available=$(df -B1 --output=avail /mnt/evo | tail -n 1 | tr -d ' ')
test "$available" -ge 50000000000
grep -q "cannot import name 'builder' from 'google.protobuf.internal'" "$code/supp01_plan1_acceptance.log"
test ! -e "$code/supp01_plan2_started.txt"
test ! -e "$root/env_stage0_py39_plan2"
date -Is > "$code/supp01_plan2_started.txt"
set +e
/home/thsxw/miniconda3/bin/conda create --yes --prefix "$root/env_stage0_py39_plan2" --override-channels --channel conda-forge python=3.9 pip > "$code/supp01_plan2_conda.log" 2>&1
rc=$?
set -e
cat "$code/supp01_plan2_conda.log"
if [ "$rc" -ne 0 ]; then printf 'STOP_PLAN2_CREATE rc=%s\n' "$rc"; exit "$rc"; fi
py="$root/env_stage0_py39_plan2/bin/python"
set +e
"$py" -m pip install 'tensorflow-cpu==2.12.0' > "$code/supp01_plan2_tensorflow.log" 2>&1
rc=$?
set -e
cat "$code/supp01_plan2_tensorflow.log"
"$py" -m pip freeze --all > "$code/supp01_plan2_freeze.txt"
if [ "$rc" -ne 0 ]; then printf 'STOP_PLAN2_TENSORFLOW_INSTALL rc=%s\n' "$rc"; exit "$rc"; fi
set +e
"$py" -m pip install 'tensorflow-cpu==2.12.0' 'scenarionet @ git+https://github.com/metadriverse/scenarionet.git@d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170' > "$code/supp01_plan2_scenarionet.log" 2>&1
rc=$?
set -e
cat "$code/supp01_plan2_scenarionet.log"
"$py" -m pip freeze --all > "$code/supp01_plan2_freeze.txt"
if [ "$rc" -ne 0 ]; then printf 'STOP_PLAN2_SCENARIONET_INSTALL rc=%s\n' "$rc"; exit "$rc"; fi
"$py" -m pip check
set +e
"$py" - <<'PY' > "$code/supp01_plan2_acceptance.log" 2>&1
import json
import tensorflow as tf
import google.protobuf
from scenarionet.converter.waymo import utils
from scenarionet.converter.waymo.waymo_protos import scenario_pb2
tf.config.set_visible_devices([], 'GPU')
p='/mnt/evo/thsxw/womd_probe/raw/validation/uncompressed_scenario_validation_validation.tfrecord-00004-of-00150'
raw=next(iter(tf.data.TFRecordDataset(p)))
s=scenario_pb2.Scenario()
s.ParseFromString(bytes(raw.numpy()))
print(json.dumps(dict(tensorflow=tf.__version__,protobuf=google.protobuf.__version__,scenario_id=s.scenario_id,objects=len(s.tracks),timestamps=len(s.timestamps_seconds),gpu_devices=tf.config.list_physical_devices('GPU'))))
print('PLAN2_ACCEPTANCE_PASS')
PY
rc=$?
set -e
cat "$code/supp01_plan2_acceptance.log"
printf 'PLAN2_ACCEPTANCE_RC=%s\n' "$rc"
exit "$rc"
CL196
