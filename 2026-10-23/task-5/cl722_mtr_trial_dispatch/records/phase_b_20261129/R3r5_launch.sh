set -euo pipefail
nvidia-smi -L
cd /tmp3/thsxw_cl722_mtr_trial_20261128
date -Ins
umask 077
printf '%s  %s\n' 'a103251e91aec76c2b311ee566882cdd8b127dd799e2d9f464a4279d2a1a9b0d' 'TRIAL_PHASE_B_RELEASE_ADDENDUM_R5_20261129.md' 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc' trial_input_plan.json \
  'ee8da9b369aa438dafa4a82b5940ef506eb34ae8289ec5c091bf9201fa53300e' trial_segment_r5.sh '9c8354e3d7264f1d240ab40ed11f123167b49b8190f9d558d6a594c0ec2e5bc8' trial_run_r5.py | sha256sum -c -
for path in trial_R3r5_terminal.txt trial_R3r5_stdout.log trial_R3r5_stderr.log trial_R3r5_session.log trial_r3r5; do
    if [[ -e "$path" || -L "$path" ]]; then
        printf 'Label path already exists: %s\n' "$path" >&2
        exit 2
    fi
done
set -C
setsid -f bash /tmp3/thsxw_cl722_mtr_trial_20261128/trial_segment_r5.sh R3r5 b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc \
  --phase-b-release /tmp3/thsxw_cl722_mtr_trial_20261128/TRIAL_PHASE_B_RELEASE_ADDENDUM_R5_20261129.md --phase-b-release-sha256 a103251e91aec76c2b311ee566882cdd8b127dd799e2d9f464a4279d2a1a9b0d \
  </dev/null > trial_R3r5_session.log 2>&1
printf 'CL722_PHASE_B_SUBMITTED R3r5\n'
date -Ins
