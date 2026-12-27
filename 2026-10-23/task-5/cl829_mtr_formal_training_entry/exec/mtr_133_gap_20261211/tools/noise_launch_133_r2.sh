set -eu
# CL1017-07 step 2 launcher on 133, r2 (r1 dd13edb1 never sent). Added per supplement CL1017-08 sections 1 and 3:
# besides step 1 passed and no seed-06 certificate process alive, the two seed-06 middle markers must be present,
# checked for presence only (a line count of S06_MIDDLE_DONE in its run.log; existence of MIDDLE_VERIFIED.json and of
# ARCHIVE_VERIFIED.json in every finished segment directory, none left .inprogress). No seed-06 file content is printed.
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
M=/mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210
Q=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_133_middle_stage_20261210/computed
cd "$D"
date -Iseconds
test "$(sha256sum tools/noise_driver_133.sh | cut -d' ' -f1)" = ead51cdc5c89b443d850b6c1f91e26127883019fffdcd1e74bee6f8018aefc17
test "$(sha256sum tools/noise_s07_133.py | cut -d' ' -f1)" = b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
c=$(grep '^ZERO_N2_COMPLETE' zero_n2_01.log)
echo "$c" | grep -q '"all_windows_bitwise_equal": true' || { echo "NOISE_REFUSED step 1 did not pass"; exit 3; }
echo "$c" | grep -q '"controls_failed_as_required": true' || { echo "NOISE_REFUSED step 1 controls did not fail"; exit 3; }
echo "$c" | grep -q '"mode": "real"' || { echo "NOISE_REFUSED step 1 was not the real run"; exit 3; }
if pgrep -u thsxw -f "certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py|tools/[n]oise_driver_133.sh" > /dev/null; then
  echo "NOISE_REFUSED a seed-06 certificate process or the driver is alive"; exit 3; fi
done_lines=$(grep -c '^S06_MIDDLE_DONE' "$M/run.log" || true)
mv_present=0; [ -e "$Q/MIDDLE_VERIFIED.json" ] && mv_present=1
segs=0; segs_av=0
for s in "$Q"/w[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]; do [ -d "$s" ] || continue; segs=$((segs+1)); [ -e "$s/ARCHIVE_VERIFIED.json" ] && segs_av=$((segs_av+1)); done
inprog=$(find "$Q" -maxdepth 1 -name '*.inprogress' | wc -l)
echo "S06_MARKERS done_lines $done_lines middle_verified_present $mv_present segments $segs with_archive_verified $segs_av inprogress $inprog"
[ "$done_lines" -ge 1 ] && [ "$mv_present" -eq 1 ] && [ "$segs" -ge 1 ] && [ "$segs_av" -eq "$segs" ] && [ "$inprog" -eq 0 ] || { echo "NOISE_REFUSED seed-06 middle markers incomplete"; exit 3; }
test ! -e noise/driver.log
mkdir -p noise
nohup setsid bash tools/noise_driver_133.sh "${1:-0}" "${2:-750}" > noise/driver.log 2>&1 < /dev/null &
echo "NOISE_DRIVER_SUBMITTED $! from ${1:-0} seg ${2:-750}"
sleep 45
grep -vE 'UserWarning|IntTensor' noise/driver.log | tail -n 8 | cut -c1-300
echo CL1017_07_NOISE_LAUNCH_END
