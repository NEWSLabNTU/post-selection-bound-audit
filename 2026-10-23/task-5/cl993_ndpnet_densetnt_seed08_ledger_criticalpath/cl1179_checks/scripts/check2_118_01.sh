nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1179 check 2 on 118, tmux cl1179_check2: waits for the card rows of the last root (three seeds), then compares their first 66 records with the CPU reference made before (trial_06), and two cases that must fail. CPU, no labels, writes only its log.
set -eu
Q=/home/thsxw/cl1148_ctrain/cl1179; test -e $Q/check2.sh && { echo REFUSED_exists; exit 1; }; (cd $Q; sha256sum -c --quiet SUMS && echo SUMS_OK)
cat > $Q/check2.sh <<'SH'
set -u
J=/home/thsxw/cl1148_ctrain; Q=$J/cl1179; N=/home/thsxw/ndpnet_womd_prep_20261202; PY=/home/thsxw/cl820/cl823/venv/bin/python; T=$Q/tmp; cd $T; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1/pred/ndpnet; END=$(( $(date +%s) + 21600 ))
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T
log() { echo "$(date -Is) $*"; }; log "CHECK2_WAIT"
until [ -e $O/20261006/training-00994.npz ] && [ -e $O/20261007/training-00994.npz ] && [ -e $O/20261008/training-00994.npz ]; do [ "$(date +%s)" -ge $END ] && { log "CHECK2_END no card rows in 6 h"; exit 4; }; sleep 20; done; sleep 20
c() { env CL1148_SET=full_v1 PYTHONPATH=$N/deps:$J/code nice -n 10 $PY -B $Q/check_last_root.py training-00994 trial_06 "$@"; log "CHECK2 [$*] rc=$?"; }
sha256sum $O/*/training-00994.npz; c; c --other-seed; c --other-root training-00218; log "CHECK2_END (the first must be 0, the two others 1)"
SH
tmux new-session -d -s cl1179_check2 "bash $Q/check2.sh >> $Q/check2.log 2>&1"; sleep 2; cat $Q/check2.log; tmux ls
