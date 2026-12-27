# Research 11, 2026-12-25: print the stdout files of research 11's section-2 B-ledger pass (sec2/dtb02/admin: led_0-7,
# propsum, merge).  These hold the program stdout only (program and library versions, self-test, probe refusals, open
# check, check counters, DT_FILE name/bytes/digest lines); the DenseTNT values are in the 0600 files under out/densetnt,
# which this script does not open.  Read-only.
set -u
T=/home/thsxw/cl1329_deep_1225/sec2/dtb02/admin
echo "STEP host $(date '+%F %T %z')"
for F in led_0 led_1 led_2 led_3 led_4 led_5 led_6 led_7 propsum merge; do
  echo "== $F.txt rc $(cat "$T/$F.rc")"
  cat "$T/$F.txt"
done
date '+DATE %F %T %z'
