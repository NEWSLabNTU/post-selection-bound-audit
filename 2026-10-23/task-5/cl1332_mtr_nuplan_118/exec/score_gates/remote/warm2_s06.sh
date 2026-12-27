nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: my eight B10 workers wait on one slow stream of the seed-06 checkpoint; read the rest of the same file in 20 parallel pieces so that it sits in the page cache
F=/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/epoch=040-bbb2dada56e554676.ckpt.replica
S=$(stat -c %s "$F"); M=$(( (S + 1048575) / 1048576 ))
P=$(pgrep -u "$(id -u)" -f "gate_evidence_mtr.py b10-worker" | head -1)
R=$(( $(awk '/rchar/{print $2}' /proc/$P/io) / 1048576 )); while [ "$R" -ge "$M" ]; do R=$(( R - M )); done
echo "$(date -Is) size $S, worker has read about $R of $M MiB"
N=20; C=$(( (M - R + N - 1) / N ))
for i in $(seq 0 $((N - 1))); do ( timeout 60 dd if="$F" bs=1M skip=$(( R + i * C )) count=$C status=none | wc -c ) & done | awk '{s+=$1} END {print "warmed", s/1e6, "MB"}'
date -Is
for p in $(pgrep -u "$(id -u)" -f "gate_evidence_mtr.py b10-worker"); do echo "$p rchar $(awk '/rchar/{print $2}' /proc/$p/io)"; done
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
echo WARM_DONE
