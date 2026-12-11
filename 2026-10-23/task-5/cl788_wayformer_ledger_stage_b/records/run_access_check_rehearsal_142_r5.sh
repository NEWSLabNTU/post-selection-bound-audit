#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R=/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4
cd "$R"
exec /home/thsxw/cl464/venv310/bin/python -B "$R/bundle_r5/run_rehearsal_step_r5.py" access_check
