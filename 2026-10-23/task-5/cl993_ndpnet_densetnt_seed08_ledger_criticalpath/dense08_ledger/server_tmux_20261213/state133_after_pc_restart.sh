nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# Read-only: state of the 08 ledger and of dense08_follow133; no label or prediction is read.
N=/var/tmp/thsxw_dense08_root_20261211; T=$N/follow_tmux_20261213; R=$N/runtime/full_densetnt_20261008
date -Is; uptime -s; tmux ls | grep dense08
echo "--- processes"; ps -o pid,ppid,lstart,etimes,stat,cmd -p 3964292,3964293,1176665 | cut -c1-220
echo "--- runtime folder"; ls -l --time-style=full-iso $R; ls -l --time-style=full-iso $N/ledger_densetnt_20261008
echo "--- logs"; for f in $R/*.log $R/*.txt; do test -f "$f" && { echo "== $f"; grep -ciE 'error|traceback|exception|killed|no space' "$f"; tail -n 4 "$f" | cut -c1-300; }; done
echo "--- follow log"; cut -c1-420 $T/follow133_real.log; ls -l --time-style=full-iso $T/readings
df -B1 --output=avail /var/tmp | tail -1
echo "--- MTR queue tail"; tail -n 3 /var/tmp/thsxw_mtr_womd_share_pkg_20261212/queue.log | cut -c1-200
