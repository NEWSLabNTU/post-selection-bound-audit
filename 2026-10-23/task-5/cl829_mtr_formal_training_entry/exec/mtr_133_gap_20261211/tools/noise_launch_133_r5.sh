set -eu
# CL1017-07 step 2 launcher on 133, r5 (r4 0475cbc6 never sent). Changes from r4, per supplement CL1017-14 and reply
# CL1017-15: starts driver r5 (one plan shared with 139, this host runs the allotment tools/ALLOT_133_r1.txt, from the
# back; host receipt per segment; a STOP_NOW file stops a running segment at a window boundary), writes the named
# reserves noise/RESERVE.json for space gate r2 if absent (the DenseTNT 07 ledger directory 29,016,860,839 B and the 08
# certificate B part 55,027,705,840 B, the same two terms as r4), and copies to the shared NAS folder
# s07_noise_0p1m_20261212/segments with NAS copy r2. r4 header follows. Changes from r3, per supplement CL1017-13: starts driver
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
NASP=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212/segments
cd "$D"
date -Iseconds
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "NOISE_REFUSED tool digest differs: $f"; exit 3; }
done <<'LIST'
noise_driver_r5.sh c27dca0eb68d1e2d4e6e87dd366ce69d3d2a00698f8f4c4e7954b88518e2bfe6
noise_s07_133.py b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
space_gate_r2.py b4acb186c048196c15e6c9afd1d7de393b29006bef1f594959f5b03fa16b107b
verify_seg_133.py 20bce9723def9b020cb6e16401b4f6fc529c0c0244fc1b499c91316de82522f4
nas_copy_r2.sh f609a5d43fb550484a7df7232b4ed083fe555de28efca9dd2c047931191e3185
PLAN_S07_0P1M.txt 7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
ALLOT_133_r1.txt 7aafac940861e44504f7c526ab8b3115930b7018ffff4063d961ee1af8a3fe8f
LIST
c=$(grep '^ZERO_N2_COMPLETE' zero_n2_01.log)
echo "$c" | grep -q '"all_windows_bitwise_equal": true' || { echo "NOISE_REFUSED step 1 did not pass"; exit 3; }
echo "$c" | grep -q '"controls_failed_as_required": true' || { echo "NOISE_REFUSED step 1 controls did not fail"; exit 3; }
echo "$c" | grep -q '"mode": "real"' || { echo "NOISE_REFUSED step 1 was not the real run"; exit 3; }
if pgrep -u thsxw -f "certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py|tools/[n]oise_driver_" > /dev/null; then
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
[ -e noise/RESERVE.json ] || echo '{"components": {"densetnt_07_ledger": 29016860839, "mtr08_certificate_b": 55027705840}}' > noise/RESERVE.json
echo "RESERVE $(cat noise/RESERVE.json)"
mkdir -p "$NASP"
df -B1 --output=target,avail "$D" | tail -n 1 | sed 's/^/ROOT_AVAIL /'
NOISE_D="$D" NOISE_HOST=133 NOISE_ALLOT=tools/ALLOT_133_r1.txt PLAN_SHA=7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf \
  NAS_PARENT="$NASP" DENSE_CHECK=1 NOISE_ROOT=noise NOISE_MODE=real nohup setsid bash tools/noise_driver_r5.sh > noise/driver.log 2>&1 < /dev/null &
echo "NOISE_DRIVER_SUBMITTED $! allot ALLOT_133_r1"
sleep 45
grep -vE 'UserWarning|IntTensor' noise/driver.log | tail -n 8 | cut -c1-400
echo CL1017_07_NOISE_LAUNCH_END
