#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R='/home/thsxw/cl788/full01_20261130_s05'
cd "$R"
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B "$R/bundle/run_full_s05.py" cache 643ce2bf274cd711b9c73b9e256dcef6e9bd91e9c04d3ff1d5e3abd8fa33366e
