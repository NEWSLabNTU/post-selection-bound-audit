set -u
# CL1017-14: read-only look at the 139 waiter (zero check, noise driver) and the seed-07 certificate end. No writes.
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
date -Iseconds
cut -c1-400 "$N/waiter.log" | tail -n 25
[ -e "$N/zero_n2_01.log" ] && grep -E '^ZERO_N2_(START|WINDOW_FAIL|COMPLETE)|Traceback|Error' "$N/zero_n2_01.log" | cut -c1-500 | tail -n 6
[ -e "$N/noise/driver.log" ] && grep -vE 'UserWarning|IntTensor|warnings.warn' "$N/noise/driver.log" | cut -c1-300 | tail -n 12
grep -E '^(LEDGER_PROGRESS certificate|READBACK|LEDGER_STAGE)' /var/tmp/thsxw_mtr_womd07_139_20261210/production.log | tail -3
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "APP $p,$m,$o"; done
df -B1 --output=avail "$N" | tail -n 1 | sed 's/^/VARTMP_AVAIL /'
echo CL1017_14_READ_WAITER_END
