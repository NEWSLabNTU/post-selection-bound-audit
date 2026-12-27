set -euo pipefail
cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages
date -Is
set -- torch torch-*.dist-info torch_cluster torch_cluster-*.dist-info torch_scatter torch_scatter-*.dist-info torchvision torchvision.libs torchvision-*.dist-info triton triton-*.dist-info nvidia/cudnn nvidia/nccl nvidia_cudnn_cu12-*.dist-info nvidia_nccl_cu12-*.dist-info google/protobuf google/_upb protobuf-*.dist-info packaging packaging-*.dist-info fsspec fsspec-*.dist-info
for f; do test -d "$f" || { echo "missing $f"; exit 2; }; done
echo SHA_BEGIN
nice -n 19 find "$@" -type f ! -path '*/__pycache__/*' ! -name '*.pyc' -print0 | nice -n 19 xargs -0 sha256sum
echo SHA_END
echo TAR_BEGIN
nice -n 19 tar --exclude='__pycache__' --exclude='*.pyc' -cf - "$@" | nice -n 19 gzip -1 -c | base64 -w 100000
echo TAR_END
date -Is
