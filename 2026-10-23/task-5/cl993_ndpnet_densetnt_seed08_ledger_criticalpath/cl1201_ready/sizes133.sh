set -eo pipefail
cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages
date -Is
for group in torch torch_cluster torch_scatter torchvision triton nvidia/cudnn nvidia/nccl; do
  find "$group" -type f ! -name '*.pyc' -printf '%s\n' | awk -v g="$group" '{s+=$1}END{printf "%s %d %.0f\n",g,NR,s}'
done
ls -d torchvision.libs || true
nice -n 19 tar --exclude='__pycache__' --exclude='*.pyc' -cf - torch torch_cluster torch_scatter torchvision torchvision.libs triton nvidia/cudnn nvidia/nccl torch-*.dist-info torch_cluster-*.dist-info torch_scatter-*.dist-info torchvision-*.dist-info triton-*.dist-info nvidia_cudnn_cu12-*.dist-info nvidia_nccl_cu12-*.dist-info | nice -n 19 gzip -6 -c | wc -c
date -Is
