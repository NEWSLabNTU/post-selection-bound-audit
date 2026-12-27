# Read-only, one connection: waits on the server (up to 40 min) until the seed-08 trigger's log shows the run script has
# started its first stage, or the trigger stopped/refused; prints the non-wait lines. $1 = 133 or 139.
h=$1; L=/var/tmp/thsxw_mtr_womd08_${h}_20261212/trig/s08.log
for i in $(seq 1 160); do grep -qE 'LEDGER_STAGE_START|REFUSED|TRIG_S08_(RUN_RETURNED|GAVE_UP|STOP|FAIL)' "$L" && break; sleep 15; done
date -Iseconds; grep -v TRIG_S08_WAIT "$L" | tail -n 30 | cut -c1-300
pgrep -af 'trig_s08_r3|run_s08_1' | cut -c1-160; nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
