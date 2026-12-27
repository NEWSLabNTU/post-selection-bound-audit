nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
# CL1017-16 rehearsal, read-only collection on 133: the C1-C4 logs, launch counts, locks, RATE_1H of C1. Writes nothing.
N=/var/tmp/thsxw_dense08_root_20261211; RR=$N/dryrun/chain_rehearsal_01
echo "NOW $(date -Is)"
for t in C1 C2 C3 C4; do echo "=== LOG $t"; cat "$RR/$t.log" 2>&1 | cut -c1-900; done
for t in C1 C2 C4; do
  if test -e "$RR/$t/LAUNCH_COUNT.txt"; then echo "COUNT_$t $(wc -l < "$RR/$t/LAUNCH_COUNT.txt")"; else echo "COUNT_$t ABSENT"; fi
  if test -d "$RR/$t/launch08.lock"; then echo "LOCK_$t PRESENT"; else echo "LOCK_$t ABSENT"; fi
done
echo "=== RATE_1H C1"; cat "$N/dryrun/rate1h_rehearsal_C1/RATE_1H.json" 2>&1 | tr -d '\n' | cut -c1-2000; echo
echo "=== real paths untouched"; for p in "$N/launch08.lock" "$N/runtime/full_densetnt_20261008" "$N/ledger_densetnt_20261008" "$N/RATE_1H.json" "$N/checkpoints/densetnt/20261008"; do if test -e "$p"; then echo "REAL_PRESENT $p"; else echo "REAL_ABSENT $p"; fi; done
echo "=== own tmux"; tmux ls 2>&1
