nvidia-smi -L
set -euo pipefail
umask 077
cd /tmp3/thsxw_cl722_mtr_trial_20261128
sha=b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc
printf '%s  trial_input_plan.json\n' "$sha" | sha256sum -c -
printf '%s  trial_segment_r3.sh\n' 5dcb7191f016658a6b0d0e92c0a2ec223dddfc6d6ab75882fe6873f681c0dabd | sha256sum -c -
printf '%s  trial_run_r3.py\n' cd6d32c0453b471f7c002ab1d2f62c204cc8628cbab2d6bf89bfcf0c75619741 | sha256sum -c -
for artifact in trial_smoke trial_smoke_stdout.log trial_smoke_stderr.log trial_smoke_terminal.txt trial_smoke_launch.log trial_smoke_launcher_pid.txt; do
    test ! -e "$artifact"
    test ! -L "$artifact"
done
set -C
nohup setsid bash ./trial_segment_r3.sh smoke "$sha" </dev/null >trial_smoke_launch.log 2>&1 &
pid=$!
printf '%s\n' "$pid" >trial_smoke_launcher_pid.txt
printf 'CL722_SMOKE_REQUESTED pid=%s at=%s\n' "$pid" "$(date -Ins)"
