P=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212; [ -d $P ] || P=/var/tmp/thsxw_mtr_womd_share_pkg_20261212
echo "NOW $(date -Iseconds)"; grep -E '^NAS_|^WRITE2|^JOB_DONE|Error' $P/check_job.log | cut -c1-400; cut -c1-260 $P/check_job_2.log | tail -n 30; tail -n 2 $P/../thsxw_mtr_womd_reg_pkg_20261212/regpull.log 2>/dev/null; echo READ_JOB_END
