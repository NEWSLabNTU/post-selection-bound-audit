set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export TMPDIR="$W/runtime" PIP_CACHE_DIR="$W/runtime/pip" XDG_CACHE_HOME="$W/runtime" PYTHONDONTWRITEBYTECODE=1
python3 -m venv --system-site-packages "$W/venv"
"$W/venv/bin/python" -m pip install 'numpy<2' 'protobuf>=4.25,<6' torch-geometric pytorch-lightning tensorboard av2
cd "$W/sources/densetnt/formal/native"
"$W/venv/bin/python" setup.py build_ext --inplace
