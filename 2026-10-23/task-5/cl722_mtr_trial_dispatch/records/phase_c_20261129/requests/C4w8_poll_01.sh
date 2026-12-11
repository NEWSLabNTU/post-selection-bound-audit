set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
for ((index=0; index<20; index++)); do
    if [[ -s trial_C4w8_terminal.txt ]]; then
        printf 'PHASE_C_POLL_TERMINAL C4w8 '
        cat trial_C4w8_terminal.txt
        exit 0
    fi
    sleep 2
done
printf 'PHASE_C_POLL_PENDING C4w8\n'
