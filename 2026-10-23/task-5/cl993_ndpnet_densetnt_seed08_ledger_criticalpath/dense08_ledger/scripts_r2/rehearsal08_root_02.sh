nvidia-smi --query-gpu=index,name,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-09 dry run on 133, CPU only (CUDA hidden, nice 19, one thread): the unchanged entry_s08/predict_ledger_133.py
# in its own --rehearsal mode (one window, all its actions) with the 07 weight, with the wrapper's environment and an
# output folder under /var/tmp/thsxw_dense08_root_20261211. Exercises the root-partition writes (TMPDIR, caches, output,
# SQLite) without the card. Supersedes rehearsal08_root_01.sh (never run): adds a marker so that any file under $W
# changed during the run is listed, and the digests of the entry_s08 files the run imports.
set -u
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
N=/var/tmp/thsxw_dense08_root_20261211
O="$N/dryrun/rehearsal07_cpu"
echo "START $(date -Is)"
test -d "$N/runtime" || { echo "REFUSED: $N/runtime absent"; exit 1; }
test ! -e "$O" || { echo "REFUSED: $O exists"; exit 1; }
mkdir -p "$N/dryrun"
M="$N/dryrun/marker_rehearsal07_cpu"
: > "$M"
sha256sum "$W/entry_s08/predict_ledger_133.py" "$W/entry_s08/shared_actions.py" "$W/checkpoints/densetnt/20261007/last.pt"
echo "--- runtime before"; ls -la "$N/runtime"
export TMPDIR="$N/runtime" XDG_CACHE_HOME="$N/runtime" XDG_CONFIG_HOME="$N/runtime" MPLCONFIGDIR="$N/runtime" TORCH_HOME="$N/runtime" CUDA_CACHE_PATH="$N/runtime"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES=
cd "$W/entry_s08"
t0=$(date +%s)
timeout --signal=TERM 900 nice -n 19 "$W/venv/bin/python" -B predict_ledger_133.py --model densetnt --seed 20261007 --checkpoint "$W/checkpoints/densetnt/20261007/last.pt" --inputs "$W/native_v1" --output "$O" --device cpu --rehearsal
echo "REHEARSAL_EXIT $? SECONDS $(( $(date +%s) - t0 ))"
echo "--- output"; ls -la "$O"
echo "--- runtime after"; ls -la "$N/runtime"
echo "--- receipt"; head -c 4000 "$O/receipt.json" 2>/dev/null; echo
echo "--- files under W newer than the marker"
find "$W" -xdev -newer "$M" -print 2>/dev/null | head -20
echo "W_CHANGED_COUNT $(find "$W" -xdev -newer "$M" 2>/dev/null | wc -l)"
du -sb "$N"; df -B1 /var/tmp /mnt/p5plus
echo "END $(date -Is)"
