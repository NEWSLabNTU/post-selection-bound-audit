# Read-only: what the new programs need to find on this host.
B=/mnt/wd/thsxw; H=139; R8=/var/tmp/thsxw_mtr_womd08_139_20261212; [ -d $B/thsxw_mtr_womd06_139_noise_20261212 ] || { B=/var/tmp; H=133; R8=/var/tmp/thsxw_mtr_womd08_133_20261212; }
echo "NOW $(date -Iseconds) $H"; ls -la $R8/production $R8/production/formal 2>/dev/null | head -n 30
ls $B/thsxw_mtr_womd08_${H}_curves_20261212 $B/thsxw_mtr_womd08_${H}_noise_20261212
grep -m1 'model name' /proc/cpuinfo; df -B1 --output=avail,target $B / | tail -n 2; tail -n 1 $B/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log $B/thsxw_mtr_womd_curves_pkg_20261212/queue.log
if [ $H = 133 ]; then N=/var/tmp/thsxw_mtr_womd07_133_20261211/noise; ls -la $N; du -sb $N/seg_* ; cat $N/seg_*/NAS_COPY_VERIFIED.json; ls /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205 /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212; fi
pgrep -u thsxw -af 'pull_139|_queue_r1' | cut -c1-150; echo LOOK_END
