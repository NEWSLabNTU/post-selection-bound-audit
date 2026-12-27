nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1185 section 1 step 1 on 243, tmux cl1180_card: ends my own waiting trial (no forward started), then waits (60 s steps, until 22:00) until 16,000 MiB of card memory are free, then runs entry r5 once on two windows (589 forwards, seed 06, zero amplitude, no labels) and checks it. Writes only under J. Stops nothing but my own waiting trial.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; (cd $J; sha256sum -c --quiet SUMS && echo SUMS_OK); if grep -q TRIAL_START $J/trial/trial.log; then echo REFUSED_a_forward_was_started; exit 1; fi; p=""; for q in $(pgrep -u "$(id -u)" -f 'trial/trial\.sh'); do [ "$(tr '\0' ' ' < /proc/$q/cmdline)" = "bash $J/trial/trial.sh " ] && p="$p$q"; done
case "$p" in ''|*[!0-9]*) echo "REFUSED_pid [$p]"; exit 1 ;; esac; ps -o pid,ppid,user,lstart,cmd -p "$p"; kill -TERM "$p"; sleep 3; if tmux has-session -t "=cl1180_card" 2>/dev/null; then echo REFUSED_session_still_there; exit 1; fi; echo "STOPPED my waiting trial $p"; mv -n $J/trial $J/trial_not_started_01; test -e $J/trial && exit 1
mkdir $J/trial
cat > $J/trial/trial.sh <<'SH'
set -u
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; R=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; PY=$A/venv/bin/python; GPU=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb; CAP=$(date -d '22:00' +%s); n=0
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp" PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$A/entry" N0_SOURCES="$A/sources"
log() { echo "$(date -Is) $*"; }
until [ -e $J/s0/formal_s0_20261006.json ] && [ "$(nvidia-smi -i $GPU --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 16000 ]; do
  [ "$(date +%s)" -ge "$CAP" ] && { log "TRIAL_END rc=20 wait cap"; exit 20; }; [ $((n % 30)) = 0 ] && log "TRIAL_WAIT free $(nvidia-smi -i $GPU --query-gpu=memory.free --format=csv,noheader)"; n=$((n + 1)); sleep 60; done
log "TRIAL_START apps [$(nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | tr '\n' ';')]"
CUDA_VISIBLE_DEVICES=$GPU timeout --signal=TERM 3600 $PY -B $J/code/run_audited243_n1.py $J/trial/opened.json $J/code/n0_ledger_r5.py --model ndpnet --seed 20261006 --checkpoint $R/weights/20261006/epoch32.ckpt --inputs $A/native_v1 --device cuda:0 --output $J/trial/card_two --arms N1:0 --keep-tail --windows $J/lists/card_two.txt > $J/trial/card_two.log 2>&1; rc=$?
tail -3 $J/trial/card_two.log | cut -c1-700; log "TRIAL_FORWARD rc=$rc"; [ $rc = 0 ] || { log "TRIAL_END rc=$rc"; exit $rc; }
CUDA_VISIBLE_DEVICES= $PY -B $J/code/check_zero.py $J/code/config_N1.json 20261006 $J/lists/card_two.txt $J/trial/card_two $J/trial/card_two.json $J/trial/card_two.npz; rc=$?; cat $J/trial/card_two/timing.jsonl; log "TRIAL_END rc=$rc"
SH
tmux new-session -d -s cl1180_card "bash $J/trial/trial.sh >> $J/trial/trial.log 2>&1"; sleep 3; tmux ls; cat $J/trial/trial.log
