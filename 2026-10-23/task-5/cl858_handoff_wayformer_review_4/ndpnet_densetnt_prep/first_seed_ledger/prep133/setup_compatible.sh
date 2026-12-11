set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
if test -r /proc/1339632/cmdline && tr '\0' ' ' </proc/1339632/cmdline | grep -q "$W/venv/bin/python -m pip install"; then kill -TERM 1339632; fi
export TMPDIR="$W/runtime" PIP_CACHE_DIR="$W/runtime/pip" XDG_CACHE_HOME="$W/runtime" PYTHONDONTWRITEBYTECODE=1
"$W/venv/bin/python" -m pip install 'torch==2.8.0' --index-url https://download.pytorch.org/whl/cu128
"$W/venv/bin/python" -m pip install 'torch==2.8.0' 'numpy<2' 'protobuf>=4.25,<6' torch-geometric pytorch-lightning tensorboard shapely
"$W/venv/bin/python" -m pip install torch-scatter torch-cluster -f https://data.pyg.org/whl/torch-2.8.0+cu128.html
cd "$W/sources/densetnt/formal/native"
"$W/venv/bin/python" setup.py build_ext --inplace
