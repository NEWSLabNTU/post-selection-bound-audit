#!/usr/bin/env bash
# CL1008 side B r2: stand-in rehearsal of s08_waiter_r2.py on 142 (A01-A17) and the 17 single-point violations.
# Nothing real is called; arming is a separate call, made only if both print PASS 17/17.
set -u
B=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter
date -Is
cd "$B" && sha256sum -c ARMED_FILES_r2.sha256
/usr/bin/python3 --version
/usr/bin/python3 -I -S -B "$B/rehearse_s08_waiter_r2.py" "$B/s08_waiter_r2.py" "$B/rehearsal/main_r2"
echo "DRIVER_RC $?"
/usr/bin/python3 -I -S -B "$B/mutants_s08_waiter_r2.py" "$B/s08_waiter_r2.py" "$B/rehearse_s08_waiter_r2.py" "$B/rehearsal/mutants_r2"
echo "MUTANTS_RC $?"
test ! -e "$B/run_r1" && echo "RUN_R1_ABSENT"
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
date -Is
