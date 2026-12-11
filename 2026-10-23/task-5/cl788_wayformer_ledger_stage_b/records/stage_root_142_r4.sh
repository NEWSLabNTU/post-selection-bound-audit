#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
mkdir -p -m 700 '/tmp3/thsxw_wf/cl788'
mkdir -m 700 '/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4'
mkdir -m 700 '/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4/rehearsal'
printf 'CL788_STAGE_ROOT %s\n' '/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4'
