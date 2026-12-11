set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
export TMPDIR="$R/tmp" PIP_CACHE_DIR="$R/cache/pip" XDG_CACHE_HOME="$R/cache" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" -m pip --disable-pip-version-check install --no-deps --only-binary=:all: --target "$R/deps" --index-url https://download.pytorch.org/whl/cu128 torchvision==0.26.0
"$PY" -c 'import torch, torchvision, torch_scatter, torch_cluster; print(torch.__version__, torchvision.__version__, torch_scatter.__version__, torch_cluster.__version__)'

