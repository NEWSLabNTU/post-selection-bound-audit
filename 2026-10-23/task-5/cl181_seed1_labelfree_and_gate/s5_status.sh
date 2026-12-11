nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261006
cat $C/out/s5_ledger.rc 2>/dev/null; wc -l < $C/ledger/LEDGER.jsonl; for r in 1 2; do test -e $C/out/s5_ledger_run$r.log && { grep -c "actions=" $C/out/s5_ledger_run$r.log; grep '^{' $C/out/s5_ledger_run$r.log | cut -c1-300; }; done
echo === end
