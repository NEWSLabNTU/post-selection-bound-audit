bash /mnt/wd/thsxw/thsxw_mtr_womd_curves_pkg_20261212/start_curves_r1.sh 139 || echo START_REFUSED
# Read-only: space and the seed-08 certificate part on this host, for the space projection of the curves.
echo "NOW $(date -Iseconds) $(hostname)"; R=/var/tmp/thsxw_mtr_womd08_139_20261212; P=A; [ -d "$R" ] || { R=/var/tmp/thsxw_mtr_womd08_133_20261212; P=B; }
df -B1 --output=avail,target / /mnt/wd 2>/dev/null; echo "PART $P bytes $(du -sb $R/production/certificate_$P | cut -f1)"; tail -n 1 $R/production/certificate_$P/PART_PROGRESS.jsonl | cut -c1-420
[ $P = B ] && { D=/var/tmp/thsxw_mtr_womd07_133_20261211/noise; for g in $D/seg_*; do echo "SEG07 $(basename $g) $(du -sb $g | cut -f1) nas $(cat $g/NAS_COPY_VERIFIED.json 2>/dev/null | cut -c1-230)"; done; }
echo READ_BUDGET_END
