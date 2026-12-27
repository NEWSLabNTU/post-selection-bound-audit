nvidia-smi --query-gpu=uuid,memory.used --format=csv,noheader
set -eu
date -Is
S=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
echo "expected exit after readback: EXIT 0 and NDP08_FORMAL_READBACK_COMPLETE"
if test -f "$S/exit.txt"; then cat "$S/exit.txt"; tail -12 "$S/production.log"; else echo PENDING; fi
grep '^NDP_LEDGER_PROGRESS ' "$S/production.log" | tail -3
wc -l "$S/native_v1/windows.jsonl"
ps -u "$(id -u)" -o pid,etime,args | awk -v base="$S" 'index($0,base) && !/awk/ && /run_exact.sh|predict_ledger_243|readback_ledger.py/ {print $1,$2,$3}'
