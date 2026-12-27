set -u
# CL1017-17 read-only on 139 after the 00:39-00:51 network drop: trigger 3 r2 log, zero check result, noise driver, the
# seed-08 runtime folder must not exist yet (the 00:39 staging send timed out at connect), tmux, card. No writes.
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
date -Iseconds
cut -c1-300 "$N/trig/noise_r2.log" | tail -n 12
[ -e "$N/zero_n2_02.log" ] && grep -E '^ZERO_N2_(START|WINDOW_FAIL|COMPLETE)|Traceback|Error' "$N/zero_n2_02.log" | cut -c1-700 | tail -n 5
[ -e "$N/noise/driver.log" ] && grep -vE 'UserWarning|IntTensor|warnings.warn' "$N/noise/driver.log" | cut -c1-300 | tail -n 8
ls -d /var/tmp/thsxw_mtr_womd08_139_20261212 2>&1
tmux ls 2>&1
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "APP $p,$m,$o"; done
df -B1 --output=avail /var/tmp | tail -n 1 | sed 's/^/VARTMP_AVAIL /'
echo CL1017_17_READ139_T3R2_END
