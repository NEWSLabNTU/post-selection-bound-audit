LINES_Q=14
# Read-only: the queue of this host, zero checks, claims, checks and places, the certificate receipt, free space.
P=/mnt/wd/thsxw; H=139; [ -d $P/thsxw_mtr_womd_share_pkg_20261212 ] || { P=/var/tmp; H=133; }; K=$P/thsxw_mtr_womd_share_pkg_20261212
echo "NOW $(date -Iseconds) $H"; tail -n ${LINES_Q:-16} $K/queue.log | cut -c1-420
for s in 06 08 07; do D=$P/thsxw_mtr_womd${s}_${H}_curves_20261212; for o in zero_reg_01 zero_curve_01; do [ -e $D/$o.log ] && echo "$s $o $(grep -hE '^ZERO_N2_(COMPLETE|REFUSED)|Error' $D/$o.log | cut -c1-420) code_line $(grep -c '^ZERO_REG_CODE' $D/$o.log)"; done; done
echo "COMPUTED $(ls $K/state 2>/dev/null | grep -c '\.computed$') CLAIMED $(ls $K/state 2>/dev/null | grep -c '^claim_') VERIFIED_LOCAL $(ls $P/thsxw_mtr_womd0[678]_${H}_curves_20261212/*/seg_*/SEG_VERIFIED.json 2>/dev/null | wc -l) NAS_COPIES $(ls $P/thsxw_mtr_womd0[678]_${H}_curves_20261212/*/seg_*/NAS_COPY_VERIFIED.json 2>/dev/null | wc -l)"
[ $H = 139 ] && { echo "CLAIM_TABLE $(ls $K/claims 2>/dev/null | wc -l) of 80, by 139 $(cat $K/claims/* 2>/dev/null | grep -c '^139-'), by 133 $(cat $K/claims/* 2>/dev/null | grep -c '^133-')"; ls -la /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/READBACK.json 2>&1 | tail -n 1; }
[ $H = 133 ] && { tail -n 2 $P/thsxw_mtr_womd_reg_pkg_20261212/regpull.log; tail -n 1 $P/thsxw_mtr_womd_curves_pkg_20261212/curvepull.log; }
for q in thsxw_mtr_womd0608_noise_pkg_20261212 thsxw_mtr_womd_reg_pkg_20261212 thsxw_mtr_womd_curves_pkg_20261212; do tail -n 1 $P/$q/queue.log | cut -c1-200; done
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=avail,target $P | tail -n 1; echo READ_SHAREQ_END
# Read-only: last line of the running certificate part, memory per process on the card (own or other), tmux windows.
R=/var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A; [ -d /mnt/wd/thsxw ] || R=/var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B
echo "NOW $(date -Iseconds) $(hostname)"; tail -n 1 $R/PART_PROGRESS.jsonl | cut -c1-300
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o="own $(ps -o args= -p "$p" | grep -oE 'production_s08.py [a-z_]*|noise_[a-z0-9_]*.py' | head -n 1)" || o=other; echo "APP $m $o"; done
nvidia-smi --query-gpu=memory.used,memory.free --format=csv,noheader; echo READ_CERT_END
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
