# Read-only wait on 139 (one connection, one look a minute, up to 110 min): the seed-08 formal ledger's read-back and the start
# of certificate part A, or any failure before that.
R=/var/tmp/thsxw_mtr_womd08_139_20261212; L=$R/trig/s08.log; cd "$R"; date -Iseconds
for i in $(seq 1 110); do
  grep -qE 'PART_A_START|Traceback|_EXIT [A-Za-z_]* ?[1-9]|PART_END A|GATE_A_(GAVE_UP|REPORT)' "$L" gate_a/gate.log 2>/dev/null && break
  pgrep -f 'run_s08_139_r2\.sh' > /dev/null || { echo NO_RUN_PROCESS; break; }
  sleep 60
done
date -Iseconds; grep -vE 'TRIG_S08_WAIT|Warning|IntTensor|LEDGER_PROGRESS' "$L" | tail -n 16 | cut -c1-260; echo "== gate"; tail -n 4 gate_a/gate.log | cut -c1-220
ls production production/formal | head -n 14; ls production/certificate_A/w 2>/dev/null | wc -l; df -B1 --output=avail,target /var/tmp | tail -n 1
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo WAIT_A_END
