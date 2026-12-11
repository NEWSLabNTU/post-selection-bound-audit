#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/r4_s04_a02/shared_gpu_resume_01'
test "$(df -B1 --output=avail /tmp3 | tail -n 1)" -ge 1000000000000
mkdir "$root"
printf 'CL788_SHARED_DIRECTORY %s\n' "$root"
