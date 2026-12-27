# Read-only: the CPU check job of the package on this host, T parts done, and the running certificate part.
P=/mnt/wd/thsxw/thsxw_mtr_womd_reg_pkg_20261212; R=/var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A; [ -d "$P" ] || { P=/var/tmp/thsxw_mtr_womd_reg_pkg_20261212; R=/var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B; }
echo "NOW $(date -Iseconds) $(hostname) load $(cut -d' ' -f1-3 /proc/loadavg)"; grep -v '^{' $P/check_job.log | cut -c1-420
echo "T parts $(ls $P/t/part_*.json 2>/dev/null | wc -l) of 118"; cat $P/t/part_*.log 2>/dev/null | grep '^T_PART' | awk '{r+=$5; d+=$7; s+=$9} END {print "rows", r, "differing", d, "process seconds", s}'
grep -L '^T_PART' $P/t/part_*.log 2>/dev/null | head -n 12 | tr '\n' ' '; tail -n 1 $R/PART_PROGRESS.jsonl | cut -c1-300; echo READ_JOBS_END
