# Read-only: the CPU check job of the curve package on this host.
P=/mnt/wd/thsxw/thsxw_mtr_womd_curves_pkg_20261212; [ -d $P ] || P=/var/tmp/thsxw_mtr_womd_curves_pkg_20261212
echo "NOW $(date -Iseconds) $(hostname)"; cut -c1-330 $P/check_job.log; echo READ_CHECKS_END
