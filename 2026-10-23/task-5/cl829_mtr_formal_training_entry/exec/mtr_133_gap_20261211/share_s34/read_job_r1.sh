P=/mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212; [ -d $P ] || P=/var/tmp/thsxw_mtr_womd_share_pkg_20261212
echo "NOW $(date -Iseconds)"; grep -v '^T139' $P/check_job.log | cut -c1-560; grep '^T139' $P/check_job.log | tail -n 2; [ -d $P/nas_test ] && cat $P/nas_test/job.log | tail -n 3; echo READ_JOB_END
