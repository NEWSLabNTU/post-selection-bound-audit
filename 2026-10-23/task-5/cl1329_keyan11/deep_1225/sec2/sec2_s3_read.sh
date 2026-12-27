# Research 11, 2026-12-25: status of research 11's section-3 run (sec2/s3), read-only.  Prints file names, bytes,
# digests and exit codes of admin/ and out/densetnt/, and the stdout files of the NDPNet, AutoBot and Wayformer steps
# (part and sum).  The DenseTNT step's stdout files (part_DenseTNT_*, sum_DenseTNT) carry only program lines and
# DT_FILE name/bytes/digest lines by design; they are printed with every line that is not one of those replaced by its
# byte count.  No 0600 output file is opened.
set -u
T=/home/thsxw/cl1329_deep_1225/sec2/s3
echo "STEP host $(date '+%F %T %z')"
echo "RUNNING $(pgrep -fc /home/thsxw/cl1329_deep_1225/sec2/deep_sec3_01.py)"
for F in "$T"/admin/* "$T"/out/densetnt/*; do
  [ -f "$F" ] && echo "F $(basename "$F") $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"
done
for F in "$T"/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
for M in NDPNet AutoBot Wayformer; do
  for F in "$T"/admin/sum_$M.txt; do [ -f "$F" ] && { echo "== $(basename "$F")"; cat "$F"; }; done
  for F in "$T"/admin/part_${M}_*.txt; do [ -f "$F" ] && grep -v '^PROBE refused$' "$F" | sed "s|^|$(basename "$F") |" | grep -v ' SELFTEST \| PROGRAM '; done
done
for F in "$T"/admin/part_DenseTNT_*.txt "$T"/admin/sum_DenseTNT.txt; do
  [ -f "$F" ] || continue
  echo "== $(basename "$F")"
  while IFS= read -r L; do
    case "$L" in
      PROGRAM\ *|SELFTEST\ *|PROBE\ refused|DT_FILE\ *|OPEN_CHECK\ *|PART\ done\ *|SUM\ DenseTNT\ checks\ *|STOP\ *|ERROR\ *) echo "$L" ;;
      *) echo "OTHER_LINE bytes ${#L}" ;;
    esac
  done < "$F"
done
date '+DATE %F %T %z'
