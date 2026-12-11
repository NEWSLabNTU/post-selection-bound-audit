set -eu
nvidia-smi --query-gpu=index,uuid,name,memory.free --format=csv,noheader
R=/home/thsxw/ndpnet_womd_prep_20261202
cd "$R"
mkdir -p deps cache tmp
export TMPDIR="$R/tmp" PIP_CACHE_DIR="$R/cache/pip" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONDONTWRITEBYTECODE=1
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" -m pip --disable-pip-version-check install --no-deps --only-binary=:all: --target "$R/deps" torch-geometric==2.6.1
export PYTHONPATH="$R/deps"
"$PY" -c 'import torch, torch_geometric, shapely; print(torch.__version__,torch_geometric.__version__,shapely.__version__)'
"$PY" -m pip --disable-pip-version-check install --no-deps --no-index --only-binary=:all: --target "$R/deps" -f 'https://data.pyg.org/whl/torch-2.11.0+cu128.html' torch-scatter torch-cluster

