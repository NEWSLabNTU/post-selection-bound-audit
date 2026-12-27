# Research 11, 2026-12-25: progress of research 11's section-3 run on 241, read-only.  For each per-chunk output file
# of section 3 it prints the number of lines written so far (one line per window after the header: a window counter,
# not a value) and the byte count; plus the load.
set -u
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
for F in /home/thsxw/cl1329_deep_1225/sec2/s3/out/*/s3_*_of_*.tsv; do
  [ -f "$F" ] && echo "S3F $(basename "$(dirname "$F")") $(basename "$F") lines $(wc -l < "$F") bytes $(stat -c %s "$F")"
done
date '+DATE %F %T %z'
