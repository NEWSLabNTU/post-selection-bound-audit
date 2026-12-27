# Supplement CL1017-35 section 0: places HOLD_NEW_SEGMENTS in the 0.1 m noise folders of seeds 06 and 08 on this host, so that the
# waiting queue starts no segment with the float32 displacement. Creates small files only; the seed-08 certificate is not touched.
B=/mnt/wd/thsxw; H=139; [ -d $B/thsxw_mtr_womd06_139_noise_20261212 ] || { B=/var/tmp; H=133; }
for s in 06 08; do D=$B/thsxw_mtr_womd${s}_${H}_noise_20261212/noise; ls "$D" | tr '\n' ' '
  [ -e "$D/HOLD_NEW_SEGMENTS" ] || echo "CL1017-35 section 0: no new 0.1 m segment until the registered arithmetic is ready. placed $(date -Iseconds)" > "$D/HOLD_NEW_SEGMENTS"
  echo "HOLD_READBACK $D/HOLD_NEW_SEGMENTS: $(cat "$D/HOLD_NEW_SEGMENTS")"; done
tail -n 2 $B/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log; tail -n 2 $B/thsxw_mtr_womd_curves_pkg_20261212/queue.log
pgrep -u thsxw -af 'noise_s0|zero_n2|noise_driver' | cut -c1-160; pgrep -u thsxw -af 'production_s08.py' | cut -c1-140; nproc; uptime; free -g | sed -n 2p; echo HOLD_END
