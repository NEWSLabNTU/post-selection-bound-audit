set -eu
# CL1149 section 1 item 1: the CPU preflight of the approved package, in its own tmux session on 241 (the PC only reads). No card: preflight_241.sh empties CUDA_VISIBLE_DEVICES.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; echo "DO_PREFLIGHT $(date -Iseconds)"
[ "$(sha256sum < "$R/pkg/PACKAGE_SHA256.txt" | cut -d' ' -f1)" = 18d3688d77e924d3abe215ecb510ce9fcacf4c9a5af24b386dbe3d288dd2cf82 ]; (cd "$R/pkg" && sha256sum -c --quiet --strict PACKAGE_SHA256.txt); echo PACKAGE_IS_THE_APPROVED_ONE
grep -q '^JOB_DONE' "$R/prepare_job.log"; [ ! -e "$R/preflight.log" ]; [ ! -e "$R/preflight_01" ]; [ ! -e "$R/run_s06" ]; [ ! -e "$R/out" ]; [ ! -e "$R/wait.log" ]
! tmux has-session -t "=mtr06_preflight" 2>/dev/null
tmux new-session -d -s mtr06_preflight "bash $R/pkg/preflight_241.sh"
for i in $(seq 1 80); do grep -q '^PREFLIGHT_END' "$R/preflight.log" 2>/dev/null && break; sleep 1; done
cut -c1-420 "$R/preflight.log"; echo "READ_END $(date -Iseconds)"
