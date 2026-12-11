#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R=/home/thsxw/cl788/rehearsal01_20261130_r4
cd "$R"
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B "$R/bundle/run_rehearsal_step_r4.py" 241 rehearsal cache --start-log-sha 4667e8364e7866a789f3f385e953fcfc74b040a511c79cb568eef02691917f78
