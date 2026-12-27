# Read-only, for the report due 12-13 12:00 (CL1037 section 3): program digests in the START receipts of the segments, the largest
# memory of our own process on the card over 50 s, DenseTNT ledger processes on 133 (count only). After read_shareq_r1.sh and read_cert_r1.sh.
P=/mnt/wd/thsxw; H=139; [ -d $P/thsxw_mtr_womd_share_pkg_20261212 ] || { P=/var/tmp; H=133; }
echo "RUN_READ $(date -Iseconds) $H"
for f in $P/thsxw_mtr_womd0[678]_${H}_curves_20261212/*/seg_*/START_*.json; do [ -e "$f" ] || continue
  echo "START_CODE ${f#$P/} $(grep -oE '"noise_(reg|curve|share)\.py": "[0-9a-f]{64}"' "$f" | tr -d ' "' | tr '\n' ' ')"; done
for f in $P/thsxw_mtr_womd0[678]_${H}_curves_20261212/zero_reg_01.log; do [ -e "$f" ] && echo "ZERO_LOG $f $(grep -m1 '^ZERO_REG_CODE' "$f" | cut -c1-600)"; done
grep -hE 'SQ_(TURN|ZERO_START|ZERO_EXIT|ITEM_COMPUTED|OWN_COMPUTED|STOP|REPORT|GAVE_UP|NAS_SLOW|COMPUTED)' $P/thsxw_mtr_womd_share_pkg_20261212/queue.log | cut -c1-260 | sed 's/^/EVENT /'
echo "FLAGS $(ls -d /var/tmp/thsxw_mtr_womd0[68]_133_noise_20261212/noise/HOLD_NEW_SEGMENTS /mnt/wd/thsxw/thsxw_mtr_womd0[68]_139_noise_20261212/noise/HOLD_NEW_SEGMENTS 2>/dev/null | tr '\n' ' ')"
echo "OLD_QUEUE_SEGMENTS $(ls -d /var/tmp/thsxw_mtr_womd0[68]_133_noise_20261212/noise/seg_* /mnt/wd/thsxw/thsxw_mtr_womd0[68]_139_noise_20261212/noise/seg_* 2>/dev/null | wc -l)"
[ $H = 133 ] && echo "DENSE_LEDGER_PROCESSES $(pgrep -u thsxw -f '[r]un_ledger_133|[p]redict_ledger_133' | wc -l)"
m=0; n=0; for i in 1 2 3 4 5 6 7 8 9 10; do v=$(nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits | while IFS=, read -r p u; do [ "$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' ')" = thsxw ] && ps -o args= -p "${p// /}" | grep -qE 'noise_(reg|curve|share)\.py' && echo "${u// /}"; done | sort -n | tail -n 1)
  [ -n "$v" ] && { n=$((n+1)); [ "$v" -gt $m ] && m=$v; }; sleep 5; done; echo "NOISE_PROCESS_MEMORY readings $n largest_mib $m"
echo RUN_READ_END
