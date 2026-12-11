set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
umask 077
printf '%s  %s\n' 'c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1' 'RELEASE_CL722_PHASE_B_20261129_r3.md' 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc' trial_input_plan.json \
  'efdf4bda1900909cde80ce0012d6c37f09f21223c6239ec4c49384741fcf566c' trial_segment_r4.sh '28bde701e1a3ad18490ad27cbf9be63d72da97e0e1a26b608a26847d2d5de42d' trial_run_r4.py | sha256sum -c -
for path in trial_R1_terminal.txt trial_R1_stdout.log trial_R1_stderr.log trial_R1_session.log trial_r1; do
    if [[ -e "$path" || -L "$path" ]]; then
        printf 'Label path already exists: %s\n' "$path" >&2
        exit 2
    fi
done
set -C
setsid -f bash /tmp3/thsxw_cl722_mtr_trial_20261128/trial_segment_r4.sh R1 b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc \
  --phase-b-release /tmp3/thsxw_cl722_mtr_trial_20261128/RELEASE_CL722_PHASE_B_20261129_r3.md --phase-b-release-sha256 c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1 \
  </dev/null > trial_R1_session.log 2>&1
printf 'CL722_PHASE_B_SUBMITTED R1\n'
date -Ins
