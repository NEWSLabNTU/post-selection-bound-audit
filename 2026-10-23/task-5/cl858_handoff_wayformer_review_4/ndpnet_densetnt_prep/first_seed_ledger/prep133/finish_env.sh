set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export TMPDIR="$W/runtime" PIP_CACHE_DIR="$W/runtime/pip" PYTHONDONTWRITEBYTECODE=1
"$W/venv/bin/python" -m pip install 'torchvision==0.23.0' --index-url https://download.pytorch.org/whl/cu128
"$W/venv/bin/python" -m pip cache purge
du -sb "$W/runtime" "$W/venv" "$W/sources"
