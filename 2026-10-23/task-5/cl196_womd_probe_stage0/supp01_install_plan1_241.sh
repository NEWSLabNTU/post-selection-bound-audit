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
export OMP_NUM_THREADS=1
export TF_NUM_INTRAOP_THREADS=1
export TF_NUM_INTEROP_THREADS=1
test -w /mnt/evo
available=$(df -B1 --output=avail /mnt/evo | tail -n 1 | tr -d ' ')
test "$available" -ge 50000000000
test ! -e "$code/supp01_plan1_started.txt"
date -Is > "$code/supp01_plan1_started.txt"
py="$root/env_stage0_py39/bin/python"
set +e
"$py" -m pip install 'tensorflow==2.11.0' 'numpy>=1.23,<2' > "$code/supp01_plan1_tensorflow.log" 2>&1
rc=$?
set -e
cat "$code/supp01_plan1_tensorflow.log"
"$py" -m pip freeze --all > "$code/supp01_plan1_freeze.txt"
if [ "$rc" -ne 0 ]; then printf 'STOP_PLAN1_TENSORFLOW_INSTALL rc=%s\n' "$rc"; exit "$rc"; fi
set +e
"$py" -m pip install 'tensorflow==2.11.0' 'numpy>=1.23,<2' 'scenarionet @ git+https://github.com/metadriverse/scenarionet.git@d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170' > "$code/supp01_plan1_scenarionet.log" 2>&1
rc=$?
set -e
cat "$code/supp01_plan1_scenarionet.log"
"$py" -m pip freeze --all > "$code/supp01_plan1_freeze.txt"
if [ "$rc" -ne 0 ]; then printf 'STOP_PLAN1_SCENARIONET_INSTALL rc=%s\n' "$rc"; exit "$rc"; fi
"$py" -m pip check
set +e
"$py" - <<'PY' > "$code/supp01_plan1_acceptance.log" 2>&1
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
print('PLAN1_ACCEPTANCE_PASS')
PY
rc=$?
set -e
cat "$code/supp01_plan1_acceptance.log"
printf 'PLAN1_ACCEPTANCE_RC=%s\n' "$rc"
exit "$rc"
CL196
