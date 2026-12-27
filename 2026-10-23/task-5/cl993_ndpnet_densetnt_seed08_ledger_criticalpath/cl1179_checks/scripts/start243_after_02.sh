nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# The waiter only: start243_after_01.sh was cut off by its connection's time limit while reading the formal ledger on the hard disk, before it started the waiter. Same two files, digests checked again. Deletes nothing.
set -eu
J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; Q=$J/after; echo "START $(date -Is)"; if test -e $Q/after.log || tmux has-session -t "=cl1179_after" 2>/dev/null; then echo "REFUSED: waiter there already"; exit 1; fi
(cd $Q && sha256sum -c SUMS); tmux new-session -d -s cl1179_after "bash $Q/after243.sh >> $Q/after.log 2>&1"; sleep 3; cat $Q/after.log; tmux ls; echo "END $(date -Is)"
