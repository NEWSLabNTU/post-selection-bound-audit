#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R='/home/thsxw/cl788/full01_20261130_s05'
cd "$R"
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B "$R/bundle/run_full_s05.py" transfer fc79c54a1eea157e50e8e06c99300587b7ca81697ff474714f5db49f463e8d9c
