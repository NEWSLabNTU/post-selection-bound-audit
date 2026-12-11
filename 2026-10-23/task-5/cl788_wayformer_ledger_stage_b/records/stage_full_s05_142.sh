#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R='/tmp3/thsxw_wf/cl788/full01_20261130_s05'
mkdir -m 700 "$R"
mkdir -m 700 "$R/full"
df -B1 -- "$R"
printf 'CL788_S05_STAGE_ROOT %s\n' "$R"
