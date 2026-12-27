# Read-only (research 11, 2026-12-25): the deepen diagnostic's status and its count lines, plus the deepen chain status.
set -u
W=/home/thsxw/cl1329_deep_1225
A=$W/admin
echo "STEP host $(date '+%F %T %z')"
for F in diag_01.start_ns diag_01.end_ns diag_01.rc; do if [ -f "$A/$F" ]; then echo "ADMIN $F $(cat "$A/$F")"; fi; done
ps -eo pid,psr,ni,etime,rss,args | grep -F "$W/deep_" | grep -v grep | cut -c1-160
echo "== diag"
grep -E '^(DIAG|PROBE|STOP|ERROR|OPEN_CHECK)' "$A/diag_01.txt"
echo "== chain"
for F in $(cd "$A" && ls | grep -E '^(led_|merge_).*\.rc$|_end_ns$|_start_ns$' | sort); do echo "ADMIN $F $(cat "$A/$F")"; done
date '+DATE %F %T %z'
