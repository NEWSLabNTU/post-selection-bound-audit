set -eu
# CL1017-35 section 1 item 3, on 133: the four seed-07 0.1 m segments made with the float32 displacement are renamed (same disk)
# into noise_void_float32_20261212/ with an index that says what replaces them; a notice with the same text is added beside the
# NAS copies, which stay where they are. Checks first that each NAS copy has the recorded checksum list and file count and
# that no process of mine has the folder open. Deletes nothing, copies nothing.
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211; N=$D/noise; V=$D/noise_void_float32_20261212; NAS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212
echo "BEGIN $(date -Iseconds) $(hostname)"; [ ! -e "$V" ]; [ ! -e "$NAS/SUPERSEDED_float32_20261212.json" ]
for p in $(pgrep -u thsxw); do ls -l /proc/$p/fd /proc/$p/cwd 2>/dev/null | grep -q "$N/seg_" && { echo "OPEN_BY $p: stop"; exit 3; }; done; echo NOT_OPEN
rows=
for g in seg_3000_3750 seg_3750_4500 seg_4500_5250 seg_5250_5858; do
  a=$(sha256sum < "$N/$g/SHA256SUMS.txt" | cut -d' ' -f1); b=$(sha256sum < "$NAS/segments/$g/SHA256SUMS.txt" | cut -d' ' -f1); r=$(grep -o '"sha256sums_sha256": "[0-9a-f]*"' "$N/$g/NAS_COPY_VERIFIED.json" | cut -d'"' -f4)
  l=$(wc -l < "$N/$g/SHA256SUMS.txt"); x=$(find "$NAS/segments/$g" -type f ! -name SHA256SUMS.txt ! -name SEG_VERIFIED.json ! -name NAS_COPY_VERIFIED.json | wc -l); y=$(find "$N/$g" -type f ! -name SHA256SUMS.txt ! -name SEG_VERIFIED.json ! -name NAS_COPY_VERIFIED.json | wc -l)
  echo "SEG $g local $a nas $b recorded $r listed $l nas_files $x local_files $y"; [ "$a" = "$b" ] && [ "$a" = "$r" ] && [ "$l" = "$x" ] && [ "$l" = "$y" ]
  rows="$rows${rows:+, }{\"segment\": \"$g\", \"sha256sums_sha256\": \"$a\", \"files\": $l, \"was\": \"$N/$g\", \"now\": \"$V/$g\", \"nas_copy_unchanged\": \"$NAS/segments/$g\"}"
done
mkdir "$V"
text="{\"status\": \"superseded by the registered-arithmetic version (CL1017-35)\", \"seed\": 20261007, \"amplitude_m\": 0.1, \"kinds\": [\"n1\", \"n1b\", \"n2\"], \"reason\": \"the displacement was rounded to float32 before it was added; noise registration addendum 01 section 3 requires one float64 sum and one cast\", \"replaced_by\": \"reg_0p1m of seed 07: thsxw_mtr_womd07_{139,133}_curves_20261212/reg_0p1m on 139 and 133, NAS s07_noise_reg_20261212/reg_0p1m\", \"written\": \"$(date -Iseconds)\", \"do_not_score\": true, \"segments\": [$rows]}"
echo "$text" > "$V/INDEX.json"; /usr/bin/env python3 -I -B -m json.tool "$V/INDEX.json" > /dev/null; echo INDEX_IS_JSON
for g in seg_3000_3750 seg_3750_4500 seg_4500_5250 seg_5250_5858; do mv -n "$N/$g" "$V/$g"; [ -d "$V/$g" ] && [ ! -e "$N/$g" ]; done
echo "$text" > "$NAS/SUPERSEDED_float32_20261212.json"
[ "$(sha256sum < "$NAS/SUPERSEDED_float32_20261212.json" | cut -d' ' -f1)" = "$(sha256sum < "$V/INDEX.json" | cut -d' ' -f1)" ]
ls -la "$N" "$V"; ls "$NAS" "$NAS/segments"; sha256sum "$V/INDEX.json"; df -B1 --output=avail / | tail -n 1; echo VOID_END
