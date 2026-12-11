#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/s06_production_r4'
test ! -e "$root"
mkdir "$root"
printf 'CL807_S06_R4_NEW_STAGING_CREATED\n'
