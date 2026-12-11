#!/usr/bin/env bash
# CL1008 side B: stand-in rehearsal on 142 (rows A01-A15 and the 14 mutants), then X2: the real seed-06 P1 script
# once, read-only, through the interpreter and PATH the waiter will use; it must print WAIT_FINAL_RECEIPT while 06 runs.
set -u
B=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter
date -Is
cd "$B" && sha256sum -c ARMED_FILES.sha256
/usr/bin/python3 --version
/usr/bin/python3 -I -S -B "$B/rehearse_s08_waiter.py" "$B/s08_waiter.py" "$B/rehearsal/main_r1"
echo "DRIVER_RC $?"
/usr/bin/python3 -I -S -B "$B/mutants_s08_waiter.py" "$B/s08_waiter.py" "$B/rehearse_s08_waiter.py" "$B/rehearsal/mutants_r1"
echo "MUTANTS_RC $?"
date -Is
echo "== X2 real P1, read-only"
command -v python3; python3 --version
bash "$B/scripts/DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh"
echo "X2_P1_RC $?"
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader,nounits
date -Is
