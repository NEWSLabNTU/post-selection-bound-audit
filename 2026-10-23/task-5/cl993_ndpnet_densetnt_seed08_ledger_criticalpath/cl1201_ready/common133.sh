set -eo pipefail
cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/lib/python3.10/site-packages
date -Is
nice -n 19 find nvidia/cublas nvidia/cuda_cupti nvidia/cuda_nvrtc nvidia/cuda_runtime nvidia/cufft nvidia/cufile nvidia/curand nvidia/cusolver nvidia/cusparse nvidia/cusparselt nvidia/nvjitlink nvidia/nvtx nvidia/__init__.py torch_geometric torchmetrics pytorch_lightning lightning_fabric lightning_utilities shapely shapely.libs networkx sympy typing_extensions.py tqdm -type f ! -name '*.pyc' ! -path '*/__pycache__/*' -print0 | nice -n 19 xargs -0 sha256sum
date -Is
