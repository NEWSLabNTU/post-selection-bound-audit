# Research 11, 2026-12-25: the time stamps of research 11's section-3 run, read-only.  Prints each *_ns admin file of
# sec2/s3 as "ADMIN <name> <value>" (nanosecond clock values written by run.sh; no output file is opened).
set -u
T=/home/thsxw/cl1329_deep_1225/sec2/s3/admin
echo "STEP host $(date '+%F %T %z')"
for F in "$T"/*_ns; do
  [ -f "$F" ] && echo "ADMIN $(basename "$F") $(cat "$F")"
done
date '+DATE %F %T %z'
