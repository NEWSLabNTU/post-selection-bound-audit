#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R='/tmp3/thsxw_wf/cl788/parallel01_20261130_s05'
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8' CUDA_DEVICE_ORDER=PCI_BUS_ID CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1
printf '%s  %s\n' '177d26f6ede239287c5e6bc2467cf3b28110ab0840d75525010512e1be80060f' "$R/parallel_certificate_s05.py" | sha256sum -c -
exec /home/thsxw/cl464/venv310/bin/python -B "$R/parallel_certificate_s05.py" parent 4 da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9 9e0f2443075fae947de956b5d7970bae03d52181f10b1b082d886b6fc7a182ed
