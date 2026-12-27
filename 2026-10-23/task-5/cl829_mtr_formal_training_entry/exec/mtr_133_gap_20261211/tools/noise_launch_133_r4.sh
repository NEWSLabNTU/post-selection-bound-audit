set -eu
# CL1017-07 step 2 launcher on 133, r4 (r3 600bbd4c never sent). Changes from r3, per supplement CL1017-13: starts driver
# r3 (no new segment once a DenseTNT ledger process has been seen) and refuses while a DenseTNT ledger process is alive
# or noise/DENSE08_SEEN exists (process table only). r3 header follows. Changes from r2, per supplement CL1017-10: starts driver
# r2 (root space gate before each segment, NAS copy after each), checks the digests of the new tools, and writes the
# 08 certificate B reserve noise/B_RESERVE_BYTES if absent: 55,027,705,840 B, the seed-07 formal ledger directory on 139
# (the 08 certificate covers the same 5858 windows and 3,150,786 actions; B is a part of it). Otherwise as r2: refuses
# unless step 1 passed, no seed-06 certificate process or noise driver is alive, and the seed-06 middle markers are
# present (presence only; no seed-06 file content printed).
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
M=/mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210
Q=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_133_middle_stage_20261210/computed
S0=${1:-0}; SG=${2:-750}
cd "$D"
date -Iseconds
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "NOISE_REFUSED tool digest differs: $f"; exit 3; }
done <<'LIST'
noise_driver_133_r3.sh 5101a8b3fa4db1710763382513153b4d90eb47a2eb331f6ae8348f3e3441d4f5
noise_s07_133.py b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
space_gate_133.py 4d8c2cc3ec14cd5cb4710448ce5d0c7baea244b9495f9ae1231783352fdad103
verify_seg_133.py 20bce9723def9b020cb6e16401b4f6fc529c0c0244fc1b499c91316de82522f4
nas_copy_133.sh edd6d2e1c40712ed57a640c58a6dd676b49faa97d061135c0662324d6dac3c66
LIST
c=$(grep '^ZERO_N2_COMPLETE' zero_n2_01.log)
echo "$c" | grep -q '"all_windows_bitwise_equal": true' || { echo "NOISE_REFUSED step 1 did not pass"; exit 3; }
echo "$c" | grep -q '"controls_failed_as_required": true' || { echo "NOISE_REFUSED step 1 controls did not fail"; exit 3; }
echo "$c" | grep -q '"mode": "real"' || { echo "NOISE_REFUSED step 1 was not the real run"; exit 3; }
if pgrep -u thsxw -f "certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py|tools/[n]oise_driver_133" > /dev/null; then
  echo "NOISE_REFUSED a seed-06 certificate process or a noise driver is alive"; exit 3; fi
if pgrep -u thsxw -f "[r]un_ledger_133|[p]redict_ledger_133" > /dev/null || [ -e noise/DENSE08_SEEN ]; then
  echo "NOISE_REFUSED a DenseTNT ledger process is alive or was seen"; exit 3; fi
done_lines=$(grep -c '^S06_MIDDLE_DONE' "$M/run.log" || true)
mv_present=0; [ -e "$Q/MIDDLE_VERIFIED.json" ] && mv_present=1
segs=0; segs_av=0
for s in "$Q"/w[0-9][0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]; do [ -d "$s" ] || continue; segs=$((segs+1)); [ -e "$s/ARCHIVE_VERIFIED.json" ] && segs_av=$((segs_av+1)); done
inprog=$(find "$Q" -maxdepth 1 -name '*.inprogress' | wc -l)
echo "S06_MARKERS done_lines $done_lines middle_verified_present $mv_present segments $segs with_archive_verified $segs_av inprogress $inprog"
[ "$done_lines" -ge 1 ] && [ "$mv_present" -eq 1 ] && [ "$segs" -ge 1 ] && [ "$segs_av" -eq "$segs" ] && [ "$inprog" -eq 0 ] || { echo "NOISE_REFUSED seed-06 middle markers incomplete"; exit 3; }
test ! -e noise/driver.log
mkdir -p noise
[ -e noise/B_RESERVE_BYTES ] || echo 55027705840 > noise/B_RESERVE_BYTES
echo "B_RESERVE_BYTES $(cat noise/B_RESERVE_BYTES)"
df -B1 --output=target,avail "$D" | tail -n 1 | sed 's/^/ROOT_AVAIL /'
nohup setsid bash tools/noise_driver_133_r3.sh "$S0" "$SG" > noise/driver.log 2>&1 < /dev/null &
echo "NOISE_DRIVER_SUBMITTED $! from $S0 seg $SG"
sleep 45
grep -vE 'UserWarning|IntTensor' noise/driver.log | tail -n 8 | cut -c1-400
echo CL1017_07_NOISE_LAUNCH_END
