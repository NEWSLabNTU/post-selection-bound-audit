#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/s06_nas_input_prep'
test -d "$root"
for name in run_cl807_production_nas_r3.py cl807_nas_input_r1.py cl807_mtr_control_r1.py NAS_INPUT_BINDING_S06_r1.json PRODUCTION_RELEASE_TEMPLATE_CL807_S06_NAS_r3.json; do
    test ! -e "$root/$name"
done
printf 'CL807_NAS_NEW_CANDIDATE_PATHS_AVAILABLE\n'
