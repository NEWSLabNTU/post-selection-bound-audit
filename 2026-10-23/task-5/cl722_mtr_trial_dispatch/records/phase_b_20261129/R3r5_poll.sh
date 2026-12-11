set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
for ((i=0; i<22; i++)); do
    if [[ -s trial_R3r5_terminal.txt ]]; then
        printf 'CL722_PHASE_B_TERMINAL R3r5 '
        cat trial_R3r5_terminal.txt
        exit 0
    fi
    sleep 2
done
printf 'CL722_PHASE_B_PENDING R3r5\n'
date -Ins
