# Read-only, 133: how the seed-08 part B run ends, the NAS mount, earlier NAS copy times, rights of the key to 139.
echo "NOW $(date -Iseconds)"; R=/var/tmp/thsxw_mtr_womd08_133_20261212; ls -la $R $R/trig; tail -n 12 $R/trig/s08.log | cut -c1-300
N=/home/thsxw/labdrive_home; mount | grep -E "labdrive|$(df --output=source $N | tail -n 1)" | cut -c1-400; df -B1 $N | tail -n 1; cat /var/tmp/thsxw_mtr_womd07_133_20261211/noise/seg_*.nascopy.log | grep -E 'NAS_COPY_(START|COPIED|DONE)' | cut -c1-160
pgrep -u thsxw -af 'production_s08|run_s08|part|trig' | cut -c1-200; grep -c '' /var/tmp/thsxw_mtr_womd_reg_pkg_20261212/queue.log; nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo LOOK_END
