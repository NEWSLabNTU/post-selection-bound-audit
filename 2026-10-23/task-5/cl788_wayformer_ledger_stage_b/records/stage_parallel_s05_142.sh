#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R='/tmp3/thsxw_wf/cl788/parallel01_20261130_s05'
mkdir -m 700 "$R"
printf 'CL788_PARALLEL_STAGE %s\n' "$R"
