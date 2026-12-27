# Read-only: the queue of this host, zero checks, claims, checks and places, the certificate receipt, free space.
P=/mnt/wd/thsxw; H=139; [ -d $P/thsxw_mtr_womd_share_pkg_20261212 ] || { P=/var/tmp; H=133; }; K=$P/thsxw_mtr_womd_share_pkg_20261212
echo "NOW $(date -Iseconds) $H"; tail -n ${LINES_Q:-16} $K/queue.log | cut -c1-420
for s in 06 08 07; do D=$P/thsxw_mtr_womd${s}_${H}_curves_20261212; for o in zero_reg_01 zero_curve_01; do [ -e $D/$o.log ] && echo "$s $o $(grep -hE '^ZERO_N2_(COMPLETE|REFUSED)|Error' $D/$o.log | cut -c1-420) code_line $(grep -c '^ZERO_REG_CODE' $D/$o.log)"; done; done
echo "COMPUTED $(ls $K/state 2>/dev/null | grep -c '\.computed$') CLAIMED $(ls $K/state 2>/dev/null | grep -c '^claim_') VERIFIED_LOCAL $(ls $P/thsxw_mtr_womd0[678]_${H}_curves_20261212/*/seg_*/SEG_VERIFIED.json 2>/dev/null | wc -l) NAS_COPIES $(ls $P/thsxw_mtr_womd0[678]_${H}_curves_20261212/*/seg_*/NAS_COPY_VERIFIED.json 2>/dev/null | wc -l)"
[ $H = 139 ] && { echo "CLAIM_TABLE $(ls $K/claims 2>/dev/null | wc -l) of 80, by 139 $(cat $K/claims/* 2>/dev/null | grep -c '^139-'), by 133 $(cat $K/claims/* 2>/dev/null | grep -c '^133-')"; ls -la /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/READBACK.json 2>&1 | tail -n 1; }
[ $H = 133 ] && { tail -n 2 $P/thsxw_mtr_womd_reg_pkg_20261212/regpull.log; tail -n 1 $P/thsxw_mtr_womd_curves_pkg_20261212/curvepull.log; }
for q in thsxw_mtr_womd0608_noise_pkg_20261212 thsxw_mtr_womd_reg_pkg_20261212 thsxw_mtr_womd_curves_pkg_20261212; do tail -n 1 $P/$q/queue.log | cut -c1-200; done
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=avail,target $P | tail -n 1; echo READ_SHAREQ_END
